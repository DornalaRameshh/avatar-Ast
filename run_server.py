#!/usr/bin/env python
"""
Avatar AI - FastAPI Application Launcher
Starts the backend server with proper configuration
"""

import os
import sys
import uvicorn
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent))

def main():
    """Start the FastAPI application"""
    
    # Configuration
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    debug = os.getenv("DEBUG", "false").lower() == "true"
    log_level = os.getenv("LOG_LEVEL", "info").lower()
    
    print(f"""
    ╔════════════════════════════════════════╗
    ║    🤖 Avatar AI Backend Server         ║
    ║                                        ║
    ║    Starting FastAPI Application        ║
    ╚════════════════════════════════════════╝
    
    Configuration:
    - Host: {host}
    - Port: {port}
    - Debug: {debug}
    - Log Level: {log_level}
    
    Starting...
    """)
    
    # Run server
    uvicorn.run(
        "backend.api.app:app",
        host=host,
        port=port,
        reload=debug,
        log_level=log_level,
        access_log=True
    )

if __name__ == "__main__":
    main()
