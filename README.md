# 🎭 Avatar AI - Virtual Visual Timesheet Assistant

![Status](https://img.shields.io/badge/status-in%20development-yellow)
![Python](https://img.shields.io/badge/python-3.11+-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A virtual visual assistant powered by **Anam AI**, **LangGraph**, and **Cerebras** that answers timesheet application queries using internal documentation.

## 🎯 Key Features

- 🤖 **Realistic Avatar Interface** - Powered by Anam AI with lip-sync and facial expressions
- 🧠 **Supervisor Agent Architecture** - LangGraph orchestration with specialized agents
- 📚 **RAG-Based Knowledge Retrieval** - ChromaDB vector database with Groq acceleration
- 💭 **Contextual Memory** - Mem0 integration for conversation context
- 🔒 **Read-Only & Secure** - No data modification, compliant with policies
- ⚡ **Fast Response Times** - Optimized with Cerebras and Groq

## 📋 Table of Contents

- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Development](#development)
- [Testing](#testing)
- [Deployment](#deployment)
- [Contributing](#contributing)

## 🏗️ Architecture

```
User (Voice/Text)
       ↓
   Anam AI Avatar
       ↓
  Supervisor Agent (LangGraph)
       ↓
┌──────┴──────┬──────────┬─────────┐
│ Knowledge   │ Policy   │  FAQ    │
│   Agent     │  Agent   │  Agent  │
└──────┬──────┴──────────┴─────────┘
       ↓
  Cerebras GPT-OSS-120B
       ↓
   Avatar Response
```

## 🔧 Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Avatar UI** | Anam AI | Visual avatar with lip-sync |
| **Orchestration** | LangGraph | Supervisor agent pattern |
| **LLM** | Cerebras GPT-OSS-120B | Reasoning & response generation |
| **Memory** | Mem0 | Conversation context |
| **Vector DB** | ChromaDB | Document embeddings |
| **Acceleration** | Groq | Fast retrieval |
| **Backend** | FastAPI | REST API |
| **Language** | Python 3.11+ | Core implementation |

## 📁 Project Structure

```
avatar-ai/
├── backend/
│   ├── agents/           # LangGraph agent implementations
│   ├── api/              # FastAPI endpoints
│   ├── config/           # Configuration management
│   ├── models/           # Pydantic models & schemas
│   ├── services/         # Core services (LLM, Vector DB, etc.)
│   └── utils/            # Helper utilities
├── knowledge/
│   ├── pdfs/             # Source PDF documents
│   ├── markdown/         # Markdown documentation
│   └── processed/        # Processed chunks & embeddings
├── tests/                # Unit and integration tests
├── docker/               # Docker configuration files
├── data/
│   ├── chromadb/         # Vector database storage
│   └── memory/           # Mem0 storage
├── logs/                 # Application logs
├── .env.example          # Environment template
├── requirements.txt      # Python dependencies
├── docker-compose.yml    # Docker Compose configuration
└── README.md            # This file
```

## 🚀 Installation

### Prerequisites

- Python 3.11 or higher
- Docker & Docker Compose (for ChromaDB)
- Git

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd avatar-ai
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your API keys
# Required keys:
# - CEREBRAS_API_KEY
# - GROQ_API_KEY
# - ANAM_API_KEY
# - MEM0_API_KEY
```

### Step 5: Start ChromaDB

```bash
docker-compose up -d chromadb
```

## ⚙️ Configuration

### Environment Variables

Edit the `.env` file with your configuration:

```env
# LLM & AI Services
CEREBRAS_API_KEY=your_key
GROQ_API_KEY=your_key
ANAM_API_KEY=your_key
MEM0_API_KEY=your_key

# Database
CHROMA_DB_PATH=./data/chromadb
CHROMA_DB_PORT=8001

# Application
ENVIRONMENT=development
LOG_LEVEL=INFO
API_PORT=8000

# RAG Configuration
CHUNK_SIZE=800
CHUNK_OVERLAP=100
TOP_K_RESULTS=4
```

### Adding Knowledge Base Documents

Place your timesheet documentation in the `knowledge/` directory:

```
knowledge/
├── pdfs/
│   ├── timesheet_user_guide.pdf
│   ├── hr_policy.pdf
│   └── workflow.pdf
└── markdown/
    ├── faq.md
    └── errors.md
```

## 🎮 Usage

### 1. Ingest Knowledge Base

```bash
python -m backend.services.document_processor
```

### 2. Start the API Server

```bash
uvicorn backend.api.main:app --reload --port 8000
```

### 3. Test the API

```bash
# Using curl
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "How do I submit a timesheet?"}'

# Expected response:
{
  "answer": "To submit a timesheet, go to the Timesheet page...",
  "source": "User Guide - Section 2.3",
  "confidence": 0.95
}
```

### 4. Access API Documentation

Open your browser and navigate to:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🛠️ Development

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=backend tests/

# Run specific test file
pytest tests/test_agents.py -v
```

### Code Formatting

```bash
# Format code with black
black backend/ tests/

# Sort imports
isort backend/ tests/

# Lint with flake8
flake8 backend/ tests/
```

### Type Checking

```bash
mypy backend/
```

### Pre-commit Hooks

```bash
pre-commit install
pre-commit run --all-files
```

## 🐳 Deployment

### Using Docker

```bash
# Build and run all services
docker-compose up -d

# View logs
docker-compose logs -f backend

# Stop services
docker-compose down
```

### Production Deployment

```bash
# Set environment to production
export ENVIRONMENT=production

# Run with gunicorn
gunicorn backend.api.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

## 📊 API Endpoints

### POST /ask
Ask a question to the virtual assistant.

```json
Request:
{
  "question": "Can I edit an approved timesheet?",
  "user_id": "optional_user_id",
  "voice_mode": false
}

Response:
{
  "answer": "No. Approved timesheets are locked and cannot be edited.",
  "source": "Workflow - Section 3.2",
  "confidence": 0.95,
  "avatar_response": {
    "audio_url": "https://...",
    "video_url": "https://..."
  }
}
```

### POST /voice
Process voice input from the user.

### GET /health
Check system health status.

## 🧪 Testing

### Test Categories

- **Unit Tests**: Test individual components
- **Integration Tests**: Test agent workflows
- **E2E Tests**: Test complete request-response cycle
- **Performance Tests**: Measure response times

### Running Specific Tests

```bash
# Test supervisor agent
pytest tests/test_agents.py::test_supervisor_routing -v

# Test RAG retrieval
pytest tests/test_services.py::test_knowledge_retrieval -v

# Test API endpoints
pytest tests/test_api.py -v
```

## 📈 Monitoring

### Health Check

```bash
curl http://localhost:8000/health
```

### Metrics (Prometheus)

Available at: http://localhost:9090/metrics

### Logs

```bash
# View application logs
tail -f logs/app.log

# View audit logs
tail -f logs/audit.log
```

## 🔒 Security

- ✅ Read-only operations only
- ✅ No PII storage
- ✅ API key authentication
- ✅ Rate limiting enabled
- ✅ Audit logging active
- ✅ Input sanitization
- ✅ CORS configuration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Troubleshooting

### Common Issues

**Issue**: ChromaDB connection failed
```bash
# Solution: Ensure ChromaDB is running
docker-compose up -d chromadb
```

**Issue**: API keys not found
```bash
# Solution: Check your .env file
cat .env | grep API_KEY
```

**Issue**: Import errors
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## 📞 Support

For questions or issues:
- Open an issue on GitHub
- Check the [implementation_plan.md](implementation_plan.md) for detailed architecture
- Review the [plan.md](plan.md) for original specifications

## 🗺️ Roadmap

- [x] Phase 1: Project Setup ✅
- [ ] Phase 2: Knowledge Base Preparation
- [ ] Phase 3: Agent Development
- [ ] Phase 4: LLM Integration
- [ ] Phase 5: Anam AI Integration
- [ ] Phase 6: API Development
- [ ] Phase 7: Security & Compliance
- [ ] Phase 8: Testing
- [ ] Phase 9: Deployment
- [ ] Phase 10: Monitoring & Optimization

## 🎉 Acknowledgments

- **Anam AI** for avatar technology
- **LangGraph** for agent orchestration
- **Cerebras** for fast LLM inference
- **Groq** for retrieval acceleration
- **ChromaDB** for vector storage

---

**Built with ❤️ for efficient timesheet assistance**

**Last Updated:** December 24, 2025  
**Version:** 0.1.0 (Development)
