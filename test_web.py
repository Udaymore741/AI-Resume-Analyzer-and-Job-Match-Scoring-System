#!/usr/bin/env python3
"""
Simple test script to check if the web interface is working properly.
"""

import os
import sys
from web_app import app

def test_basic_functionality():
    """Test basic Flask app functionality."""
    print("Testing Flask app...")
    
    # Test app creation
    try:
        with app.test_client() as client:
            # Test main page
            response = client.get('/')
            print(f"Main page status: {response.status_code}")
            
            if response.status_code == 200:
                print("✅ Main page loads successfully")
            else:
                print("❌ Main page failed to load")
                return False
                
        return True
    except Exception as e:
        print(f"❌ Error testing Flask app: {e}")
        return False

def check_dependencies():
    """Check if all required dependencies are installed."""
    print("Checking dependencies...")
    
    required_modules = [
        'flask',
        'werkzeug',
        'resume_parser',
        'job_matcher',
        'skill_extractor',
        'app'
    ]
    
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module}")
        except ImportError as e:
            print(f"❌ {module}: {e}")
            missing_modules.append(module)
    
    return len(missing_modules) == 0

def main():
    """Run all tests."""
    print("=" * 50)
    print("🧪 AI RESUME ANALYZER - WEB INTERFACE TEST")
    print("=" * 50)
    print()
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Some dependencies are missing. Please install them first.")
        print("Run: pip install -r requirements.txt")
        return False
    
    print()
    
    # Test basic functionality
    if not test_basic_functionality():
        print("\n❌ Basic functionality test failed.")
        return False
    
    print()
    print("🎉 All tests passed! The web interface should work correctly.")
    print("Run 'python run_web.py' to start the server.")
    
    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)