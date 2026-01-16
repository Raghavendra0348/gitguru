#!/usr/bin/env python3
"""
GitGuru - Test and Run Script
Checks dependencies and runs the application
"""

import sys
import os
import json

def check_dependencies():
    """Check if all required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    # Check PyQt6
    try:
        from PyQt6.QtWidgets import QApplication
        print("  ✓ PyQt6 is installed")
    except ImportError:
        print("  ✗ PyQt6 is NOT installed")
        print("    Install with: pip install PyQt6")
        return False
    
    return True

def check_files():
    """Check if all required files exist"""
    print("\n📁 Checking required files...")
    
    required_files = [
        'main.py',
        'assets/style.qss',
        'data/lessons.json',
        'data/quizzes.json',
        'ui/quiz_page.py'
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} NOT FOUND")
            all_exist = False
    
    # Check images
    image_dir = 'assets/images'
    if os.path.exists(image_dir):
        images = [f for f in os.listdir(image_dir) if f.endswith('.svg')]
        print(f"  ✓ Found {len(images)} SVG images")
    else:
        print(f"  ✗ Image directory not found")
        all_exist = False
    
    return all_exist

def test_json_files():
    """Test if JSON files are valid"""
    print("\n📊 Testing JSON files...")
    
    try:
        with open('data/lessons.json') as f:
            lessons = json.load(f)
        print(f"  ✓ lessons.json: {len(lessons)} lessons loaded")
    except Exception as e:
        print(f"  ✗ Error in lessons.json: {e}")
        return False
    
    try:
        with open('data/quizzes.json') as f:
            quizzes = json.load(f)
        print(f"  ✓ quizzes.json: Loaded successfully")
    except Exception as e:
        print(f"  ✗ Error in quizzes.json: {e}")
        return False
    
    return True

def main():
    print("=" * 60)
    print("GitGuru - Learn Git & GitHub")
    print("Application Test & Launch")
    print("=" * 60)
    
    # Run checks
    if not check_dependencies():
        print("\n❌ Missing dependencies. Please install them first.")
        sys.exit(1)
    
    if not check_files():
        print("\n❌ Missing required files. Please check installation.")
        sys.exit(1)
    
    if not test_json_files():
        print("\n❌ Invalid JSON files. Please check data files.")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("✅ All checks passed!")
    print("=" * 60)
    print("\n🚀 Launching GitGuru...\n")
    
    # Import and run the application
    try:
        import main
    except Exception as e:
        print(f"\n❌ Error launching application: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
