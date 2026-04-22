# run_api.py - Updated version without reload
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from backend.mock_api import app
import uvicorn

if __name__ == "__main__":
    print("=" * 50)
    print("🚀 Return Management API Server")
    print("=" * 50)
    print("Server running at: http://localhost:8000")
    print("Press CTRL+C to stop the server\n")
    
    # Remove reload=True to fix the warning
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        reload=False,  # Changed to False
        log_level="info"
    )