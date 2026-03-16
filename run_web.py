#!/usr/bin/env python3
"""
Simple startup script for the AI Resume Analyzer Web Interface.
This script starts the Flask web application with proper configuration.
"""

import os
import sys
from web_app import app

def main():
    """Start the web application."""
    print("=" * 60)
    print("🚀 AI RESUME ANALYZER - WEB INTERFACE")
    print("=" * 60)
    print()
    print("Starting the web server...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🔄 Press Ctrl+C to stop the server")
    print()
    print("Features:")
    print("  • Upload PDF or DOCX resumes")
    print("  • Paste job descriptions")
    print("  • Get instant match scores")
    print("  • View detected and missing skills")
    print("  • Receive improvement suggestions")
    print()
    print("=" * 60)
    
    try:
        # Create uploads directory if it doesn't exist
        os.makedirs('uploads', exist_ok=True)
        
        # Start the Flask application
        app.run(
            debug=False,  # Set to False for production
            host='0.0.0.0',  # Allow external connections
            port=5000,
            threaded=True
        )
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped. Thank you for using AI Resume Analyzer!")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        print("Please check your installation and try again.")
        sys.exit(1)

if __name__ == '__main__':
    main()