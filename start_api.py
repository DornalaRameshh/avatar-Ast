"""
Start Avatar AI API Server
Launches the FastAPI server with uvicorn
"""

import subprocess
import sys
import os

# Add project root to path
project_root = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, project_root)

print("="*70)
print("AVATAR AI ASSISTANT - API SERVER")
print("="*70)
print("\nStarting FastAPI server with uvicorn...")
print(f"Project Root: {project_root}")
print("\nServer will be available at:")
print("  - API: http://localhost:8000")
print("  - Docs: http://localhost:8000/docs")
print("  - ReDoc: http://localhost:8000/redoc")
print("\nPress Ctrl+C to stop the server\n")
print("="*70)

try:
    # Start uvicorn server
    subprocess.run([
        sys.executable,
        "-m",
        "uvicorn",
        "backend.api.app:app",
        "--host", "0.0.0.0",
        "--port", "8000",
        "--reload"
    ], cwd=project_root)
except KeyboardInterrupt:
    print("\n\nServer stopped by user")
except Exception as e:
    print(f"\n✗ Error starting server: {str(e)}")
    sys.exit(1)
