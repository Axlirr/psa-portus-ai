#!/usr/bin/env python3
"""
PORTUS AI Frontend Startup Script
Simple script to start the Streamlit frontend
"""

import os
import sys
import subprocess

def main():
    """Start the PORTUS AI frontend"""
    
    print("🚀 Starting PORTUS AI Frontend...")
    print("📍 Frontend will be available at: http://localhost:8501")
    print("\nMake sure the backend is running on port 8000!")
    print("Press Ctrl+C to stop the frontend\n")
    
    try:
        # Change to frontend directory
        frontend_dir = os.path.join(os.path.dirname(__file__), 'frontend')
        os.chdir(frontend_dir)
        
        # Start Streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py"
        ], check=True)
    except KeyboardInterrupt:
        print("\n👋 PORTUS AI Frontend stopped.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting frontend: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
