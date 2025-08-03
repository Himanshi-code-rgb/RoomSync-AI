#!/usr/bin/env python3
"""
Startup script for the Streamlit Frontend
"""

import subprocess
import sys
import os
from pathlib import Path

def main():
    """Start the Streamlit frontend"""
    print("🎨 Starting AI-Powered Roommate Matching System - Frontend")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not Path("app.py").exists():
        print("❌ Error: Please run this script from the frontend directory")
        sys.exit(1)
    
    # Check if backend is running
    print("🔍 Checking backend connectivity...")
    try:
        import requests
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Backend is running and healthy")
        else:
            print("⚠️ Backend responded but may have issues")
    except Exception as e:
        print(f"❌ Backend not available: {e}")
        print("💡 Please start the backend first:")
        print("   cd ../backend && uvicorn main:app --reload --host 0.0.0.0 --port 8000")
        print("   Then run this script again.")
        sys.exit(1)
    
    # Configuration
    port = os.getenv("STREAMLIT_PORT", "8501")
    host = os.getenv("STREAMLIT_HOST", "localhost")
    
    print(f"📍 Frontend URL: http://{host}:{port}")
    print(f"🔌 Backend URL: http://localhost:8000")
    print("=" * 60)
    
    try:
        # Start Streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port", port,
            "--server.address", host,
            "--server.headless", "true"
        ])
    except KeyboardInterrupt:
        print("\n👋 Shutting down gracefully...")
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 