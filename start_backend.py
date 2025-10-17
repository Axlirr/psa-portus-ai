#!/usr/bin/env python3
"""
PORTUS AI Backend Startup Script
Simple script to start the FastAPI backend server
"""

import os
import sys
import subprocess

def main():
    """Start the PORTUS AI backend server"""
    
    # Set environment variables for offline mode if no API key
    if not os.getenv('OPENAI_API_KEY'):
        os.environ['OFFLINE_MODE'] = 'true'
        print("⚠️  No OpenAI API key found. Running in offline mode.")
    
    # Change to backend directory
    backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
    os.chdir(backend_dir)
    
    print("🚀 Starting PORTUS AI Backend Server...")
    print("📍 Backend will be available at: http://localhost:8000")
    print("📚 API Documentation: http://localhost:8000/docs")
    print("🔍 Health Check: http://localhost:8000/health")
    print("\nPress Ctrl+C to stop the server\n")
    
    try:
        # Start the server
        subprocess.run([
            sys.executable, "main.py"
        ], check=True)
    except KeyboardInterrupt:
        print("\n👋 PORTUS AI Backend Server stopped.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
