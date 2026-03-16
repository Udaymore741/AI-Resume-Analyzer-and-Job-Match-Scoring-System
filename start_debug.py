#!/usr/bin/env python3
"""
Start the debug version of the web interface.
"""

import os
import sys
import webbrowser
import time
from threading import Timer

def open_browser():
    """Open browser after a short delay."""
    time.sleep(2)
    try:
        webbrowser.open('http://localhost:5000')
        print("🌐 Browser opened automatically")
    except:
        print("⚠️  Could not open browser automatically")
        print("   Please open http://localhost:5000 manually")

def main():
    """Start the debug web server."""
    print("=" * 60)
    print("🐛 AI RESUME ANALYZER - DEBUG MODE")
    print("=" * 60)
    print()
    print("This debug version will help identify any issues:")
    print("  • Detailed logging of all requests")
    print("  • File upload debugging")
    print("  • Error stack traces")
    print("  • Step-by-step analysis tracking")
    print()
    print("Available endpoints:")
    print("  • http://localhost:5000 - Main interface")
    print("  • http://localhost:5000/test - API test")
    print("  • http://localhost:5000/test-upload - Simple upload test")
    print()
    print("Starting server...")
    print("🔄 Press Ctrl+C to stop")
    print("=" * 60)
    
    # Create uploads directory
    os.makedirs('uploads', exist_ok=True)
    
    # Open browser after delay
    Timer(2.0, open_browser).start()
    
    # Start the debug server
    try:
        from debug_web import app
        app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
    except KeyboardInterrupt:
        print("\n\n👋 Debug server stopped.")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        print("Please check your installation and try again.")
        sys.exit(1)

if __name__ == '__main__':
    main()