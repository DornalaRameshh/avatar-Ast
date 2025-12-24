#!/usr/bin/env python
"""
Avatar AI - FastAPI Application Launcher
Wrapper script to start the backend server
"""

import subprocess
import sys
import os
from pathlib import Path

def main():
    """Launch the backend server"""
    
    # Get project root
    project_root = Path(__file__).parent
    os.chdir(project_root)
    
    # Ensure venv is activated (for direct execution)
    print("""
    ╔════════════════════════════════════════════════════════════════╗
    ║        🚀 Avatar AI - Backend Server Launcher                  ║
    ║                                                                ║
    ║        Starting FastAPI Backend...                            ║
    ╚════════════════════════════════════════════════════════════════╝
    """)
    
    # Launch uvicorn
    cmd = [
        sys.executable, "-m", "uvicorn",
        "backend.api.app:app",
        "--host", "0.0.0.0",
        "--port", "8000",
        "--reload",
        "--log-level", "info",
        "--access-log"
    ]
    
    print(f"Command: {' '.join(cmd)}\n")
    
    try:
        subprocess.run(cmd)
    except KeyboardInterrupt:
        print("\n\n✋ Server stopped by user")
        sys.exit(0)

if __name__ == "__main__":
    main()
