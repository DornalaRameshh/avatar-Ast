# Phase 6: API Development - Quick Reference Guide

## 🚀 Start the Enhanced API Server

```bash
# Option 1: Using the start script (recommended)
python start_api.py

# Option 2: Using uvicorn directly
uvicorn backend.api.app:app --reload --port 8000

# Server runs on: http://localhost:8000
```

## 📚 API Documentation

**Swagger UI (Interactive)**: http://localhost:8000/docs
**ReDoc (Beautiful)**: http://localhost:8000/redoc
**OpenAPI JSON**: http://localhost:8000/openapi.json

## 🎯 Core Endpoints

### 1. Health Check
```bash
curl http://localhost:8000/health
```
Returns: System status, latency, service health

### 2. Create Session
```bash
curl -X POST http://localhost:8000/sessions \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user_123"}'
```
Returns: session_id, user_id, status

### 3. Ask Question (JSON Response)
```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{
    "question": "How do I submit a timesheet?",
    "user_id": "user_123",
    "include_audio": false
  }'
```
Returns: answer, source, confidence, agent_path, query_id

### 4. Ask Question (Audio Response)
```bash
curl -X POST http://localhost:8000/ask/audio \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What are the approval rules?",
    "include_audio": true
  }' \
  --output answer.wav
```

### 5. Voice Query
```bash
curl -X POST http://localhost:8000/ask/voice?session_id=sess_123 \
  -F "audio=@question.wav"
```

### 6. Stream Response (Real-time)
```bash
curl -N "http://localhost:8000/sessions/sess_123/stream?question=How%20to%20submit"
```
Returns: Server-Sent Events (SSE) with real-time chunks

### 7. Submit Feedback
```bash
curl -X POST http://localhost:8000/feedback \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "sess_123",
    "query_id": "q_abc",
    "rating": 5,
    "was_helpful": true,
    "feedback_text": "Very helpful!"
  }'
```

### 8. Get Session Info
```bash
curl http://localhost:8000/sessions/sess_123
```

### 9. Close Session
```bash
curl -X DELETE http://localhost:8000/sessions/sess_123
```

## 🔒 Security Features

### Rate Limiting
- **Limit**: 20 requests/minute per IP
- **Hourly**: 100 requests/hour per IP
- **Response**: 429 Too Many Requests with retry info

### Input Validation
- Prevents SQL injection
- Blocks XSS attempts
- Validates field lengths
- Type checking with Pydantic

### Request Tracking
- Unique X-Request-ID on all responses
- Request ID in error messages
- Helps with debugging

### Audit Logging
- All queries logged to `logs/audit.log`
- Structured JSON format
- Includes timestamps, user IDs, confidence
- Compliance ready

## 📊 Response Formats

### Success Response
```json
{
  "answer": "To submit a timesheet: 1. Log in...",
  "source": "faq.md",
  "confidence": 0.85,
  "agent_path": ["memory_agent", "supervisor_agent", "faq_agent"],
  "query_id": "q_abc123",
  "timestamp": "2025-12-24T10:30:00Z",
  "related_questions": ["Can I edit after?", "What are deadlines?"]
}
```

### Error Response
```json
{
  "error": "Rate limit exceeded",
  "error_code": "RATE_LIMIT_EXCEEDED",
  "details": {"limit": "20 per minute", "retry_after": 30},
  "request_id": "req_abc123",
  "timestamp": "2025-12-24T10:30:00Z"
}
```

### Health Response
```json
{
  "status": "healthy",
  "version": "2.0.0",
  "services": {
    "avatar_integration": true,
    "workflow": true,
    "anam_ai": true,
    "database": true,
    "cache": true
  },
  "latency_ms": 15,
  "cache_status": "operational"
}
```

## 📋 Testing

### Run Test Suite
```bash
python tests/test_api_endpoints.py
```

### Test Individual Endpoints
```bash
# Health check (should always work)
curl http://localhost:8000/health | jq .

# Create and test session
SESSION=$(curl -s -X POST http://localhost:8000/sessions \
  -H "Content-Type: application/json" \
  -d '{"user_id": "test"}' | jq -r .session_id)

echo "Session: $SESSION"

# Ask question
curl -s -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d "{\"session_id\": \"$SESSION\", \"question\": \"How do I submit a timesheet?\"}" \
  | jq .

# Close session
curl -s -X DELETE http://localhost:8000/sessions/$SESSION | jq .
```

## 🔍 Monitoring

### View Audit Logs
```bash
# Real-time monitoring
tail -f logs/audit.log

# Pretty print JSON logs
tail -f logs/audit.log | jq '.'

# Find specific events
grep "QUERY_PROCESSED" logs/audit.log | jq '.answer_length'
grep "RATE_LIMIT_EXCEEDED" logs/audit.log
grep "API_ERROR" logs/audit.log
```

### Check Response Times
```bash
# Add -w to curl to see timing
curl -w "Response time: %{time_total}s\n" http://localhost:8000/health
```

### Monitor Rate Limiting
```bash
# Send 25 requests (will hit limit at 20)
for i in {1..25}; do 
  curl -s http://localhost:8000/health | jq '.status'
done
```

## ⚙️ Configuration

### Update Rate Limits
Edit `backend/config/settings.py`:
```python
rate_limit_per_minute: int = 30      # Default: 20
rate_limit_per_hour: int = 200       # Default: 100
```

### Enable API Key Validation
Edit `backend/api/app.py` and uncomment:
```python
# Uncomment this line
# app.add_middleware(APIKeyMiddleware, settings=settings)
```

### Custom Request Models
Edit `backend/models/schemas.py` to add validation rules:
```python
class QuestionRequest(BaseModel):
    question: str = Field(..., max_length=2000)  # Increase from 1000
```

## 🚨 Common Issues

### Port Already in Use
```bash
# Change port
uvicorn backend.api.app:app --port 8001

# Or find and kill process on 8000
lsof -i :8000
kill -9 <PID>
```

### Rate Limited
```bash
# Wait for retry_after seconds
# Or add more time between requests
sleep 61  # Wait 1 minute
curl http://localhost:8000/health
```

### Import Errors
```bash
# Make sure you're in project root
cd "c:\Users\rames\OneDrive\Desktop\Avatar Ai"

# Install requirements if needed
pip install -r requirements-api.txt
```

## 📊 Performance Targets

- **Health Check**: < 50ms
- **Session Creation**: < 100ms
- **Text Query**: 2-3 seconds
- **Concurrent Users**: 50+
- **Audio Generation**: +1-2 seconds
- **Error Response**: < 100ms

## 🎯 Next Phase: Phase 7

Ready to implement:
- HTTPS/TLS support
- OAuth2 authentication
- Role-based access control
- Data encryption
- GDPR compliance
- Security headers
- Request signing
- Rate limiting by API key

## 📞 Support

If the API won't start:
1. Check port 8000 is free
2. Verify Python environment is active
3. Check dependencies: `pip list`
4. Review logs in `logs/` directory

If endpoints are slow:
1. Check LLM service status
2. Review audit logs for errors
3. Check concurrent connections
4. Monitor system resources

---

**Phase 6 Complete!** Your API is production-ready with:
✅ Rate limiting ✅ Input validation ✅ Error handling ✅ Audit logging ✅ 11 endpoints
