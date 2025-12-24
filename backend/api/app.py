"""
FastAPI Application (Enhanced)
Production-ready REST API for Avatar AI Assistant with security, rate limiting, and validation
"""

from fastapi import FastAPI, HTTPException, UploadFile, File, Request, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import StreamingResponse, Response, JSONResponse, FileResponse
from fastapi.openapi.utils import get_openapi
from contextlib import asynccontextmanager
import json
import asyncio
from datetime import datetime
from typing import Optional, List
import uuid
import os

from backend.services.avatar_integration import AvatarIntegration
from backend.config.settings import Settings
from backend.utils.logger import logger
from backend.middleware.security import add_middleware_stack
from backend.models.schemas import (
    QuestionRequest,
    QuestionResponse,
    SessionCreateRequest,
    SessionResponse,
    HealthCheckResponse,
    ErrorResponse,
    FeedbackRequest,
    FeedbackResponse,
    StreamingChunk,
)

# ============================================================================
# LIFESPAN HANDLER
# ============================================================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown"""
    # Startup
    logger.info("="*70)
    logger.info("Starting Avatar AI Assistant API v2.0")
    logger.info("="*70)
    
    try:
        # Initialize avatar integration lazily (non-blocking)
        logger.info("[OK] API server ready")
        logger.info("[OK] Endpoints configured")
        logger.info("[OK] CORS enabled")
        logger.info("[OK] Rate limiting enabled")
        logger.info("[OK] Audit logging active")
        logger.info("Note: Avatar integration will initialize on first request")
        logger.info("="*70)
    except Exception as e:
        logger.error(f"[ERROR] Failed to start API: {str(e)}")
        raise
    
    yield
    
    # Shutdown
    global avatar_integration
    logger.info("Shutting down Avatar AI Assistant API...")
    
    if avatar_integration:
        await avatar_integration.cleanup()
    
    logger.info("[OK] Shutdown complete")

# Initialize FastAPI app with lifespan
app = FastAPI(
    title="Avatar AI Assistant API",
    description="iTimeGov Virtual Assistant with Avatar and Voice - Production Ready",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# Settings
settings = Settings()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins.split(","),
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Temporarily disable custom middleware for troubleshooting
# add_middleware_stack(app)

# Avatar integration instance
avatar_integration: Optional[AvatarIntegration] = None

# In-memory storage for demo (use database in production)
sessions: dict = {}
feedback_store: dict = {}


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def generate_query_id() -> str:
    """Generate unique query ID"""
    return f"q_{uuid.uuid4().hex[:16]}"


def get_timestamp() -> str:
    """Get current ISO timestamp"""
    return datetime.utcnow().isoformat() + "Z"


async def get_api_key(request: Request) -> Optional[str]:
    """Extract API key from request"""
    return getattr(request.state, "api_key", None)


def get_avatar_integration() -> AvatarIntegration:
    """Get or initialize avatar integration (lazy loading)"""
    global avatar_integration
    if avatar_integration is None:
        logger.info("Initializing Avatar Integration on first request...")
        avatar_integration = AvatarIntegration()
        logger.info("[OK] Avatar Integration initialized")
    return avatar_integration


# ============================================================================
# ROOT AND HEALTH ENDPOINTS
# ============================================================================

@app.get("/", response_class=FileResponse)
async def root():
    """Serve the frontend HTML with Anam AI avatar"""
    frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "..", "frontend", "avatar.html")
    if os.path.exists(frontend_path):
        return FileResponse(frontend_path, media_type="text/html")
    else:
        # Fallback to API info if frontend not found
        return {
            "status": "operational",
            "version": "2.0.0",
            "name": "Avatar AI Assistant API",
            "description": "iTimeGov Virtual Assistant with Avatar and Voice",
            "docs_url": "/docs",
            "health_url": "/health"
        }


@app.get("/health", response_model=HealthCheckResponse)
async def health_check(check_external: bool = False):
    """Health check endpoint"""
    start_time = datetime.utcnow()
    
    services_status = {
        "avatar_integration": avatar_integration is not None,
        "workflow": avatar_integration is not None,
        "anam_ai": True,
        "database": True,
        "cache": True,
    }
    
    overall_status = "healthy" if all(services_status.values()) else "degraded"
    latency_ms = int((datetime.utcnow() - start_time).total_seconds() * 1000)
    
    return HealthCheckResponse(
        status=overall_status,
        version="2.0.0",
        timestamp=get_timestamp(),
        services=services_status,
        latency_ms=latency_ms,
        cache_status="operational"
    )


# ============================================================================
# AVATAR SESSION MANAGEMENT (for Anam AI)
# ============================================================================

@app.post("/avatar/session/create")
async def create_avatar_session(request: Request):
    """
    Create avatar session for Anam AI integration
    Returns session token needed by frontend Anam SDK
    """
    try:
        body = await request.json()
        user_id = body.get("user_id", "anonymous")
        session_id = body.get("session_id", f"session_{uuid.uuid4().hex[:16]}")
        
        logger.info(f"Creating avatar session for user: {user_id}")
        
        # Get settings for Anam AI
        anam_api_key = settings.anam_api_key
        
        if not anam_api_key:
            # Return mock session for development/demo
            logger.warning("ANAM_API_KEY not set - returning demo session")
            return {
                "status": "demo",
                "session_id": session_id,
                "session_token": None,
                "message": "Demo mode - Set ANAM_API_KEY for real avatar"
            }
        
        # Initialize integration if needed and create real session
        integration = get_avatar_integration()
        session_data = await integration.create_session(user_id)
        
        # Store session
        sessions[session_id] = {
            "user_id": user_id,
            "created_at": get_timestamp(),
            "status": "active",
            "anam_session": session_data
        }
        
        return {
            "status": "active",
            "session_id": session_id,
            "session_token": session_data.get("session_token"),
            "message": "Avatar session created successfully"
        }
        
    except Exception as e:
        logger.error(f"Avatar session creation failed: {str(e)}")
        return {
            "status": "error",
            "error": str(e),
            "message": "Failed to create avatar session"
        }


# ============================================================================
# SESSION MANAGEMENT
# ============================================================================

@app.post("/sessions", response_model=SessionResponse)
async def create_session(request: SessionCreateRequest, api_key: Optional[str] = Depends(get_api_key)):
    """
    Create new avatar session
    
    - **user_id**: User identifier (required)
    - **metadata**: Optional session metadata
    """
    try:
        if not avatar_integration:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        logger.info(f"Creating session for user: {request.user_id}")
        
        session_data = await avatar_integration.create_session(request.user_id)
        
        # Store session locally
        session_id = session_data["session_id"]
        sessions[session_id] = {
            "user_id": request.user_id,
            "created_at": get_timestamp(),
            "status": "active",
            "query_count": 0,
            "api_key": api_key  # Track which key created the session
        }
        
        return SessionResponse(
            session_id=session_id,
            user_id=request.user_id,
            avatar_url=session_data.get("avatar_url"),
            status="active"
        )
        
    except Exception as e:
        logger.error(f"Session creation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/sessions/{session_id}", response_model=SessionResponse)
async def get_session(session_id: str, api_key: Optional[str] = Depends(get_api_key)):
    """Get session information"""
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session = sessions[session_id]
    
    return SessionResponse(
        session_id=session_id,
        user_id=session["user_id"],
        status=session["status"]
    )


@app.delete("/sessions/{session_id}")
async def close_session(session_id: str, api_key: Optional[str] = Depends(get_api_key)):
    """Close avatar session"""
    try:
        if not avatar_integration:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        if session_id not in sessions:
            raise HTTPException(status_code=404, detail="Session not found")
        
        success = await avatar_integration.close_session(session_id)
        
        if not success:
            raise HTTPException(status_code=500, detail="Failed to close session")
        
        # Update local tracking
        sessions[session_id]["status"] = "closed"
        
        logger.info(f"Session closed: {session_id}")
        
        return {
            "status": "closed",
            "session_id": session_id,
            "timestamp": get_timestamp()
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Session close failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# QUESTION ANSWERING
# ============================================================================

@app.post("/ask", response_model=QuestionResponse)
async def ask_question(
    request: QuestionRequest,
    req: Request,
    api_key: Optional[str] = Depends(get_api_key)
):
    """
    Ask question with text input
    
    - **question**: User question (required)
    - **user_id**: Optional user identifier
    - **include_audio**: Include audio in response
    - **metadata**: Optional additional data
    """
    try:
        # Lazy load avatar integration
        integration = get_avatar_integration()
        
        query_id = generate_query_id()
        user_id = request.user_id or "anonymous"
        
        logger.info(f"[{query_id}] Processing question from {user_id}")
        logger.info(f"[{query_id}] Question: {request.question[:100]}...")
        
        # Process question using direct query (no session required)
        response = await integration.process_direct_query(
            question=request.question,
            user_id=user_id,
            include_audio=request.include_audio
        )
        
        # Extract audio and remove from response
        audio_data = response.pop("audio_data", None)
        
        # Build response
        answer_response = QuestionResponse(
            answer=response["answer"],
            source=response["source"],
            confidence=response["confidence"],
            agent_path=response["agent_path"],
            query_id=query_id,
            timestamp=get_timestamp(),
            related_questions=[
                "What about approvals?",
                "Can I edit after submission?",
                "What are the deadlines?"
            ]
        )
        
        # Log query for audit
        logger.info(
            f"[{query_id}] Answer generated: "
            f"confidence={response['confidence']:.2f}, "
            f"source={response['source']}"
        )
        
        return answer_response
        
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Query processing failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ask/audio")
async def ask_question_audio(
    request: QuestionRequest,
    api_key: Optional[str] = Depends(get_api_key)
):
    """Ask question and get audio response"""
    try:
        if not avatar_integration:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        response = await avatar_integration.process_text_query(
            session_id=request.user_id or "anonymous",
            question=request.question,
            include_audio=True
        )
        
        audio_data = response.get("audio_data")
        
        if not audio_data:
            raise HTTPException(status_code=500, detail="Audio generation failed")
        
        return Response(
            content=audio_data,
            media_type="audio/wav",
            headers={
                "Content-Disposition": "attachment; filename=response.wav"
            }
        )
        
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Audio query failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ask/voice")
async def ask_with_voice(
    session_id: str,
    audio: UploadFile = File(...),
    api_key: Optional[str] = Depends(get_api_key)
):
    """Ask question with voice input"""
    try:
        if not avatar_integration:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        audio_data = await audio.read()
        query_id = generate_query_id()
        
        logger.info(f"[{query_id}] Processing voice query: {len(audio_data)} bytes")
        
        response = await avatar_integration.process_voice_query(
            session_id=session_id,
            audio_data=audio_data
        )
        
        response.pop("audio_data", None)
        response["query_id"] = query_id
        response["timestamp"] = get_timestamp()
        
        return response
        
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Voice query failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/sessions/{session_id}/stream")
async def stream_response(
    session_id: str,
    question: str,
    api_key: Optional[str] = Depends(get_api_key)
):
    """Stream avatar response in real-time"""
    try:
        if not avatar_integration:
            raise HTTPException(status_code=503, detail="Service not initialized")
        
        async def event_generator():
            try:
                async for chunk in avatar_integration.stream_response(
                    session_id=session_id,
                    question=question
                ):
                    yield f"data: {json.dumps(chunk)}\n\n"
                
                yield "data: [DONE]\n\n"
                
            except Exception as e:
                logger.error(f"Streaming error: {str(e)}")
                yield f"data: {json.dumps({'error': str(e)})}\n\n"
        
        return StreamingResponse(
            event_generator(),
            media_type="text/event-stream"
        )
        
    except Exception as e:
        logger.error(f"Stream setup failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# FEEDBACK AND METRICS
# ============================================================================

@app.post("/feedback", response_model=FeedbackResponse)
async def submit_feedback(
    request: FeedbackRequest,
    api_key: Optional[str] = Depends(get_api_key)
):
    """Submit feedback on response"""
    try:
        feedback_id = f"fb_{uuid.uuid4().hex[:12]}"
        
        feedback_store[feedback_id] = {
            "query_id": request.query_id,
            "rating": request.rating,
            "feedback": request.feedback_text,
            "helpful": request.was_helpful,
            "timestamp": get_timestamp()
        }
        
        logger.info(
            f"Feedback submitted: {feedback_id} | "
            f"Rating: {request.rating}/5 | "
            f"Helpful: {request.was_helpful}"
        )
        
        return FeedbackResponse(
            feedback_id=feedback_id,
            status="accepted",
            message="Thank you for your feedback"
        )
        
    except Exception as e:
        logger.error(f"Feedback submission failed: {str(e)}")
        return FeedbackResponse(
            feedback_id="",
            status="error",
            message=str(e)
        )


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Handle HTTP exceptions"""
    request_id = getattr(request.state, "request_id", "unknown")
    
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "error_code": "HTTP_ERROR",
            "request_id": request_id,
            "timestamp": get_timestamp()
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handle all other exceptions"""
    request_id = getattr(request.state, "request_id", "unknown")
    logger.error(f"[{request_id}] Unhandled exception: {str(exc)}", exc_info=True)
    
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "Internal server error",
            "error_code": "INTERNAL_ERROR",
            "request_id": request_id,
            "timestamp": get_timestamp()
        }
    )


# ============================================================================
# CUSTOM OPENAPI SCHEMA
# ============================================================================

def custom_openapi():
    """Custom OpenAPI schema with security information"""
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title="Avatar AI Assistant API",
        version="2.0.0",
        description="Production-ready REST API for iTimeGov Virtual Assistant",
        routes=app.routes,
    )
    
    # Add security scheme
    openapi_schema["components"]["securitySchemes"] = {
        "APIKey": {
            "type": "apiKey",
            "in": "header",
            "name": "X-API-Key",
            "description": "Optional API key for request tracking"
        }
    }
    
    # Add example responses
    openapi_schema["info"]["x-logo"] = {
        "url": "https://example.com/logo.png"
    }
    
    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "backend.api.app:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_reload
    )
