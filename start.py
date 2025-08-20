#!/usr/bin/env python3
"""
HemoQueen Startup Script
This script helps you start the HemoQueen application easily.
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import flask
        import flask_cors
        import flask_sqlalchemy
        import flask_login
        import werkzeug
        import pillow
        import cv2
        import numpy
        import tensorflow
        import transformers
        import torch
        import dotenv
        import bcrypt
        import jwt
        import requests
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    env_file = Path(".env")
    if not env_file.exists():
        print("📝 Creating .env file...")
        with open(env_file, "w") as f:
            f.write("SECRET_KEY=hemoqueen-secret-key-2024\n")
            f.write("FLASK_ENV=development\n")
        print("✅ .env file created")
    else:
        print("✅ .env file exists")

def start_backend():
    """Start the Flask backend server"""
    print("🚀 Starting HemoQueen backend server...")
    
    # Set environment variables
    os.environ['FLASK_ENV'] = 'development'
    
    try:
        # Import and run the Flask app
        from app import app
        print("✅ Backend server started successfully!")
        print("🌐 Server running at: http://localhost:5000")
        print("📚 API documentation available at: http://localhost:5000/api")
        
        # Start the server
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except Exception as e:
        print(f"❌ Error starting backend: {e}")
        return False

def open_frontend():
    """Open the frontend in the default browser"""
    print("🌐 Opening HemoQueen frontend...")
    
    # Wait a moment for the backend to start
    time.sleep(2)
    
    # Try to open the login page
    try:
        login_path = Path("login.html")
        if login_path.exists():
            webbrowser.open(f"file://{login_path.absolute()}")
            print("✅ Frontend opened in browser")
        else:
            print("⚠️  login.html not found, opening main page...")
            main_path = Path("hq1.html")
            if main_path.exists():
                webbrowser.open(f"file://{main_path.absolute()}")
            else:
                print("❌ No HTML files found")
    except Exception as e:
        print(f"⚠️  Could not open browser automatically: {e}")
        print("Please manually open login.html in your browser")

def main():
    """Main startup function"""
    print("🏥 Welcome to HemoQueen - Advanced Hemoglobin Testing Platform")
    print("=" * 60)
    
    # Check prerequisites
    if not check_python_version():
        return
    
    if not check_dependencies():
        return
    
    # Create environment file
    create_env_file()
    
    print("\n🎯 Starting HemoQueen...")
    print("=" * 60)
    
    # Start backend server
    try:
        start_backend()
    except KeyboardInterrupt:
        print("\n👋 HemoQueen stopped by user")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
