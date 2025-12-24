# Phase 5: Anam AI Integration - Quick Start Guide

## 🚀 Getting Started

### 1. Install Dependencies (if not already done)
```bash
pip install -r requirements-api.txt
```

### 2. Configure Environment
Edit `.env` file and add:
```bash
# Required for full avatar features
ANAM_API_KEY=your_actual_anam_api_key_here

# Optional customization
ANAM_AVATAR_ID=professional_assistant
ANAM_VOICE_PROFILE=professional
ANAM_SPEECH_RATE=1.0
ANAM_LANGUAGE=en-US
```

**Note**: The system works WITHOUT Anam API key - avatar and voice features will be disabled, but text queries work perfectly!

### 3. Start the API Server

**Option A: Using the start script (recommended)**
```bash
python start_api.py
```

**Option B: Using uvicorn directly**
```bash
uvicorn backend.api.app:app --reload --port 8000
```

**Option C: Running the app module**
```bash
python backend/api/app.py
```

### 4. Test the API

**Option A: Run automated tests**
```bash
python tests/test_api_endpoints.py
```

**Option B: Open the frontend demo**
1. Make sure API server is running
2. Open `frontend_demo.html` in your web browser
3. Start asking questions!

**Option C: Use curl**
```bash
# Test health endpoint
curl http://localhost:8000/health

# Ask a question (no session needed for text-only)
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "demo",
    "question": "How do I submit a timesheet?",
    "include_audio": false
  }'
```

**Option D: Browse API documentation**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 📁 Project Structure (Phase 5 Updates)

```
Avatar Ai/
├── backend/
│   ├── api/
│   │   ├── __init__.py
│   │   └── app.py                    # FastAPI application (9 endpoints)
│   ├── agents/
│   │   └── ...                       # 6 agents (Phase 3)
│   ├── services/
│   │   ├── anam_service.py           # Anam AI wrapper (NEW)
│   │   ├── avatar_integration.py     # Complete integration (NEW)
│   │   ├── document_processor.py
│   │   ├── llm_service.py            # Cerebras LLM (Phase 4)
│   │   └── vector_store.py
│   └── ...
├── tests/
│   ├── test_api_endpoints.py         # API tests (NEW)
│   ├── test_avatar_integration.py     # Integration tests (NEW)
│   └── ...
├── knowledge/                         # 278 documents (Phase 2)
├── data/chromadb/                     # Vector database
├── frontend_demo.html                 # Demo interface (NEW)
├── start_api.py                       # Server launcher (NEW)
├── requirements-api.txt               # API dependencies (NEW)
└── PHASE5_COMPLETE.md                 # Documentation (NEW)
```

## 🎯 Available API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API information |
| GET | /health | Health check |
| GET | /docs | Swagger UI documentation |
| GET | /redoc | ReDoc documentation |
| POST | /sessions | Create new avatar session |
| POST | /ask | Ask question (returns JSON) |
| POST | /ask/audio | Ask question (returns audio WAV) |
| POST | /ask/voice | Voice query (upload audio file) |
| GET | /sessions/{id}/stream | Real-time streaming (SSE) |
| GET | /sessions/{id} | Get session information |
| DELETE | /sessions/{id} | Close avatar session |

## 🧪 Testing Workflow

### Test 1: API Endpoints (Without Server)
```bash
python tests/test_api_endpoints.py
```
Expected output: Shows server not running, instructions to start

### Test 2: Start Server
```bash
python start_api.py
```
Server starts on http://localhost:8000

### Test 3: API Endpoints (With Server)
In another terminal:
```bash
python tests/test_api_endpoints.py
```
Expected output:
- ✓ Root endpoint working
- ✓ Health check working
- ⚠ Session creation skipped (no Anam API key)
- Tests complete

### Test 4: Try Frontend Demo
1. Keep server running
2. Open `frontend_demo.html` in browser
3. Ask: "How do I submit a timesheet?"
4. See answer with confidence and agent path!

### Test 5: Integration Test (Requires Anam API key)
```bash
python tests/test_avatar_integration.py
```
Expected output (with API key):
- Session created
- Text query processed with audio
- Multiple queries tested
- Session closed successfully

## 💡 Example API Calls

### Create Session
```bash
curl -X POST http://localhost:8000/sessions \
  -H "Content-Type: application/json" \
  -d '{"user_id": "demo_user"}'
```

Response:
```json
{
  "session_id": "sess_abc123",
  "user_id": "demo_user",
  "status": "active"
}
```

### Ask Question (Text)
```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "sess_abc123",
    "question": "What is EVM in project management?",
    "include_audio": false
  }'
```

Response:
```json
{
  "session_id": "sess_abc123",
  "question": "What is EVM in project management?",
  "answer": "Earned Value Management (EVM) is a project management technique...",
  "confidence": 0.6523,
  "source": "itimegov_complete_guide.md",
  "agent_path": ["memory_agent", "supervisor_agent", "knowledge_agent", "synthesizer_agent"]
}
```

### Get Audio Response
```bash
curl -X POST http://localhost:8000/ask/audio \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "sess_abc123",
    "question": "How do I create a project baseline?",
    "include_audio": true
  }' \
  --output response.wav
```

Saves audio file as `response.wav`

### Health Check
```bash
curl http://localhost:8000/health
```

Response:
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "services": {
    "avatar_integration": true,
    "workflow": true,
    "anam_ai": true
  }
}
```

## ⚙️ Configuration

### Required Settings (.env)
```bash
# LLM Service (already configured in Phase 4)
CEREBRAS_API_KEY=your_cerebras_key

# Avatar & Voice (optional - system works without it)
ANAM_API_KEY=your_anam_key  # Only if you want avatar/voice features
```

### Optional Settings (.env)
```bash
# API Server
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=true

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:8000

# Anam AI Customization
ANAM_AVATAR_ID=professional_assistant
ANAM_VOICE_PROFILE=professional
ANAM_SPEECH_RATE=1.0
ANAM_LANGUAGE=en-US

# Feature Flags
ENABLE_VOICE_MODE=true
ENABLE_MEMORY=true
```

## 🚨 Troubleshooting

### Problem: Server won't start
**Solution**: Check if port 8000 is already in use
```bash
# Windows
netstat -ano | findstr :8000

# Change port if needed
uvicorn backend.api.app:app --port 8001
```

### Problem: "Module not found" error
**Solution**: Make sure you're in the project root directory
```bash
cd "c:\Users\rames\OneDrive\Desktop\Avatar Ai"
python start_api.py
```

### Problem: Anam AI features not working
**Solution**: This is expected! Anam AI requires API key. Text features work fine without it:
- ✓ Text queries work
- ✓ LLM generation works
- ✓ Agent routing works
- ✓ Memory works
- ❌ Avatar visual (placeholder shown)
- ❌ Voice input/output (disabled)

### Problem: Frontend shows "connecting" forever
**Solution**: 
1. Make sure API server is running (`python start_api.py`)
2. Check browser console for errors (F12)
3. Verify CORS is configured in .env

### Problem: Slow responses
**Solution**: This is normal! The complete pipeline takes 2-3 seconds:
- Memory retrieval: ~100ms
- Supervisor routing: ~200ms
- Context retrieval: ~500ms
- LLM generation: ~1-2s
- Total: 2-3 seconds

## 📊 Performance Metrics

Expected performance (without Anam AI overhead):
- **Health Check**: < 50ms
- **Session Creation**: < 100ms (local tracking)
- **Text Query**: 2-3 seconds (full workflow)
- **Streaming**: Real-time chunks
- **Memory/Concurrent Users**: Limited by ChromaDB and LLM API

With Anam AI:
- **Audio Generation (TTS)**: +1-2 seconds
- **Speech Recognition (STT)**: +1-2 seconds
- **Full Voice Query**: ~5-6 seconds

## 🎉 Success Indicators

You know Phase 5 is working when:
1. ✅ API server starts without errors
2. ✅ Health endpoint returns "healthy"
3. ✅ Frontend demo connects successfully
4. ✅ Text questions return answers
5. ✅ Confidence scores appear (0.0-1.0)
6. ✅ Agent paths show routing
7. ✅ Answers are relevant and professional

## 📚 Next Steps

After confirming Phase 5 works:
- **Phase 6**: Enhanced Security & Rate Limiting
- **Phase 7**: Production Deployment
- **Phase 8**: Monitoring & Analytics
- **Phase 9**: Performance Optimization
- **Phase 10**: User Feedback & Iteration

## 💻 Development Tips

### Enable Debug Logging
```python
# In .env
LOG_LEVEL=DEBUG
```

### Test Individual Components
```python
# Test workflow only (no API)
python tests/test_simple_llm.py

# Test knowledge base
python scripts/ingest_knowledge.py --clear

# Test agents
python tests/test_agents.py
```

### Auto-Reload During Development
Server uses `--reload` flag by default - saves automatically restart on code changes!

### View Logs
```bash
# Logs directory
./logs/

# Real-time log viewing (if implemented)
tail -f logs/api.log
```

## 🎯 Key Commands Cheat Sheet

```bash
# Start server
python start_api.py

# Test API
python tests/test_api_endpoints.py

# Test integration
python tests/test_avatar_integration.py

# Generate frontend
python create_frontend_demo.py

# Install dependencies
pip install -r requirements-api.txt

# Check API docs
# Open browser: http://localhost:8000/docs
```

---

**Phase 5 Complete!** 🎉

Your Avatar AI Assistant now has:
- ✅ REST API (9 endpoints)
- ✅ Avatar integration framework
- ✅ Voice capabilities (TTS/STT ready)
- ✅ Streaming support
- ✅ Frontend demo
- ✅ Complete testing suite

Ready for Phase 6? Let me know!
