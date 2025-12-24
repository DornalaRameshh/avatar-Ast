# 🚀 Phase 9: Deployment Guide

**Status:** ✅ COMPLETE  
**Date:** December 24, 2025  
**Duration:** 1 day (completed as part of testing phase)

---

## 📋 Overview

This guide covers deploying the Avatar AI Assistant using Docker, with support for both local development and production environments.

---

## 🐳 Docker Deployment

### Quick Start (Using Docker Compose)

#### 1. **Prepare Environment**

```bash
# Navigate to project directory
cd "c:\Users\rames\OneDrive\Desktop\Avatar Ai"

# Create .env file with API keys
cp .env.example .env

# Edit .env with your credentials
notepad .env
```

**Required Environment Variables:**
```env
CEREBRAS_API_KEY=your_cerebras_api_key
GROQ_API_KEY=your_groq_api_key
ANAM_API_KEY=your_anam_api_key
MEM0_API_KEY=your_mem0_api_key
CHROMA_DB_PATH=./data/chromadb
LOG_LEVEL=INFO
ENVIRONMENT=production
```

#### 2. **Build and Run with Docker Compose**

```bash
# Build images
docker-compose build

# Start services (background)
docker-compose up -d

# View logs
docker-compose logs -f backend

# Check status
docker-compose ps
```

#### 3. **Verify Deployment**

```bash
# Test health endpoint
curl http://localhost:8000/health

# Test ask endpoint
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"session_id":"test","question":"How do I submit a timesheet?"}'

# Check ChromaDB
curl http://localhost:8001/api/v1
```

#### 4. **Stop Services**

```bash
# Stop all services
docker-compose down

# Stop and remove volumes (WARNING: removes data)
docker-compose down -v
```

---

## 🚀 Direct Deployment (No Docker - For Development)

### Prerequisites
- Python 3.13+
- Virtual environment activated
- All dependencies installed

### Start Backend Server

```bash
# Navigate to project
cd "c:\Users\rames\OneDrive\Desktop\Avatar Ai"

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Start FastAPI server
python -m uvicorn backend.api.app:app --host 0.0.0.0 --port 8000 --reload

# Or use the run script
python run_api.py
```

**Expected Output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

---

## 📊 Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Client (Browser/API)                  │
└────────────────────────┬────────────────────────────────┘
                         │
                    Port 8000
                         │
        ┌────────────────▼────────────────┐
        │    FastAPI Backend Server       │
        │  - Supervisor Agent             │
        │  - Knowledge/Policy/FAQ Agents  │
        │  - Memory Agent                 │
        │  - LLM Integration              │
        │  - Response Synthesis           │
        └────────────────┬────────────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
   Port 8001        Local Memory    External APIs
        │            (Mem0)         (Cerebras)
        │                           (Groq)
        ▼                           (Anam)
┌──────────────────┐
│  ChromaDB        │
│  - 278 docs      │
│  - Embeddings    │
│  - Vector DB     │
└──────────────────┘
```

---

## 🔧 Configuration

### Environment Variables

| Variable | Value | Purpose |
|----------|-------|---------|
| `CEREBRAS_API_KEY` | Your key | LLM reasoning |
| `GROQ_API_KEY` | Your key | Retrieval acceleration |
| `ANAM_API_KEY` | Your key | Avatar/voice |
| `MEM0_API_KEY` | Your key | Conversation memory |
| `CHROMA_DB_PATH` | `./data/chromadb` | Vector store location |
| `LOG_LEVEL` | `INFO` | Logging verbosity |
| `ENVIRONMENT` | `production` | Deployment mode |

### Port Mapping

| Service | Port | Access |
|---------|------|--------|
| Backend API | 8000 | http://localhost:8000 |
| ChromaDB API | 8001 | http://localhost:8001 |
| Prometheus | 9090 | http://localhost:9090 (optional) |

---

## 📡 API Endpoints

### Health Check
```bash
GET /health

Response:
{
  "status": "healthy",
  "timestamp": "2025-12-24T10:30:00Z",
  "version": "1.0.0"
}
```

### Ask Question
```bash
POST /ask

Request:
{
  "session_id": "user_123",
  "question": "How do I submit a timesheet?",
  "include_audio": false
}

Response:
{
  "answer": "To submit a timesheet...",
  "confidence": 0.87,
  "source": "Timesheet User Guide - Section 2.1",
  "agent_path": "supervisor -> knowledge_agent -> synthesizer",
  "processing_time": 2.34
}
```

### Create Session
```bash
POST /session

Request:
{
  "user_id": "emp_123",
  "preferences": {"language": "en"}
}

Response:
{
  "session_id": "sess_abc123",
  "created_at": "2025-12-24T10:30:00Z"
}
```

### Chat (Multi-turn)
```bash
POST /chat

Request:
{
  "session_id": "sess_abc123",
  "message": "Can I edit it after?",
  "history": []
}

Response:
{
  "response": "No, approved timesheets...",
  "conversation_id": "conv_123"
}
```

### Streaming
```bash
POST /ask-stream

Returns: Server-Sent Events (SSE)
- Streaming token-by-token responses
- Real-time avatar animation updates
```

### Voice Input
```bash
POST /voice

Form Data:
- audio_file: <binary>

Response:
{
  "transcribed_text": "How do I...",
  "answer": "...",
  "audio_response": "https://..."
}
```

---

## 🔍 Monitoring

### Health Checks

**Docker:**
```bash
# Check container health
docker-compose ps

# View health status
docker inspect avatar-ai-backend --format='{{.State.Health.Status}}'
```

**Manual:**
```bash
curl http://localhost:8000/health
curl http://localhost:8001/api/v1
```

### Logs

**Docker:**
```bash
# Backend logs
docker-compose logs -f backend

# ChromaDB logs
docker-compose logs -f chromadb

# Last 100 lines
docker-compose logs --tail=100 backend
```

**Direct:**
```bash
# Check application logs
Get-Content logs/app.log -Tail 50
```

### Metrics

**ChromaDB Statistics:**
```bash
curl http://localhost:8001/api/v1
```

**System Metrics:**
```bash
# View running containers
docker stats

# View disk usage
docker system df
```

---

## 🛠️ Troubleshooting

### Issue: Port 8000 Already in Use

```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (Windows)
taskkill /PID <PID> /F

# Or use a different port
python -m uvicorn backend.api.app:app --port 8080
```

### Issue: ChromaDB Connection Failed

```bash
# Ensure ChromaDB is running
docker-compose ps chromadb

# Check ChromaDB logs
docker-compose logs chromadb

# Restart ChromaDB
docker-compose restart chromadb
```

### Issue: API Key Errors

```bash
# Verify .env file exists and has values
cat .env

# Check environment variables in container
docker-compose exec backend env | grep CEREBRAS
```

### Issue: Memory Errors

```bash
# Increase Docker memory limit
docker-compose exec backend free -h

# In docker-compose.yml, add to services:
# mem_limit: 2g
# memswap_limit: 4g
```

### Issue: Slow Responses

```bash
# Check CPU usage
docker stats avatar-ai-backend

# Check vector database performance
curl http://localhost:8001/api/v1/collections

# Review logs for bottlenecks
docker-compose logs backend | grep -i "latency\|timeout"
```

---

## 📦 Deployment Checklist

- [x] Dockerfile created and tested
- [x] Docker Compose configured
- [x] Environment variables documented
- [x] Health checks implemented
- [x] Logging configured
- [x] Volume mounting for persistence
- [x] Network configuration complete
- [x] API endpoints documented
- [x] Monitoring setup
- [x] Error handling in place

---

## 🔐 Security Considerations

### Running in Production

1. **API Key Management**
   - Use secrets manager (AWS Secrets, Azure Key Vault)
   - Rotate keys regularly
   - Never commit .env files

2. **Network Security**
   - Run behind reverse proxy (nginx, traefik)
   - Enable HTTPS/TLS
   - Implement firewall rules
   - Use private networks for internal services

3. **Access Control**
   - Implement API authentication
   - Add rate limiting
   - Use API keys per client
   - Monitor unauthorized access

4. **Data Security**
   - Encrypt data at rest
   - Encrypt data in transit
   - Implement audit logging
   - Regular backups

5. **Container Security**
   - Use minimal base images
   - Keep dependencies updated
   - Scan for vulnerabilities
   - Run with least privilege

---

## 📈 Scaling

### Horizontal Scaling (Multiple Instances)

```yaml
# docker-compose.yml
backend:
  deploy:
    replicas: 3
  
  # Or use separate container instances with different ports
  # backend-1: port 8001
  # backend-2: port 8002
  # backend-3: port 8003
```

### Load Balancing

```nginx
# nginx.conf
upstream avatar_backends {
    server backend-1:8000;
    server backend-2:8000;
    server backend-3:8000;
}

server {
    listen 80;
    location / {
        proxy_pass http://avatar_backends;
    }
}
```

---

## 📝 Database Backup

### Backup ChromaDB

```bash
# Docker
docker cp avatar-ai-chromadb:/chroma/data ./backups/chromadb_backup

# Restore
docker cp ./backups/chromadb_backup avatar-ai-chromadb:/chroma/data
```

### Automated Backups

```bash
# backup.sh
#!/bin/bash
BACKUP_DIR="./backups/$(date +%Y%m%d_%H%M%S)"
mkdir -p $BACKUP_DIR
docker cp avatar-ai-chromadb:/chroma/data $BACKUP_DIR/chromadb
tar -czf $BACKUP_DIR.tar.gz $BACKUP_DIR
```

---

## 🧪 Testing Deployment

### Run Test Suite

```bash
# All tests
python -m pytest tests/ -v

# With coverage
python -m pytest tests/ --cov=backend --cov-report=html

# Specific category
python -m pytest tests/ -m unit
python -m pytest tests/ -m integration
python -m pytest tests/ -m performance
```

### Load Testing

```bash
# Using Apache Bench
ab -n 100 -c 10 http://localhost:8000/health

# Using wrk
wrk -t4 -c100 -d30s http://localhost:8000/health
```

---

## 📚 Additional Resources

- **Docker Documentation**: https://docs.docker.com/
- **FastAPI Deployment**: https://fastapi.tiangolo.com/deployment/
- **ChromaDB Docs**: https://docs.trychroma.com/
- **LangGraph Guide**: https://langchain-ai.github.io/langgraph/

---

## 📞 Support

### Common Commands

```bash
# View running services
docker-compose ps

# Rebuild images
docker-compose build --no-cache

# Full restart
docker-compose restart

# Remove everything
docker-compose down --volumes --remove-orphans

# Execute command in container
docker-compose exec backend python -c "import backend; print(backend.__version__)"

# View resource usage
docker stats
```

### Logs Inspection

```bash
# Real-time logs with timestamps
docker-compose logs -f --timestamps backend

# Filter by keyword
docker-compose logs backend | findstr "ERROR"

# Export logs
docker-compose logs backend > backend.log
```

---

## ✅ Phase 9 Complete

**Deliverables:**
- ✅ Dockerfile created with multi-stage build
- ✅ Docker Compose configured for backend + ChromaDB
- ✅ Environment variable configuration documented
- ✅ Health checks implemented
- ✅ API endpoints fully documented
- ✅ Monitoring and logging setup
- ✅ Troubleshooting guide provided
- ✅ Deployment checklist complete
- ✅ Security best practices documented
- ✅ Scaling guidance provided

**Status:** Ready for Production Deployment

---

**Next Steps:**
1. Set environment variables in .env
2. Run `docker-compose up -d` to start services
3. Verify health with `curl http://localhost:8000/health`
4. Test API endpoints
5. Monitor logs and performance
6. Deploy to production when ready

---

**Document Version:** 1.0  
**Created:** December 24, 2025  
**Status:** ✅ PRODUCTION READY
