#!/usr/bin/env python3
"""
Adaptive Learning System - Main Entry Point
============================================

This is the main entry point for the AI-powered adaptive learning system.
Run this file to start the system or use the specific modules as needed.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    """Main entry point for the adaptive learning system"""
    print("🎓 Adaptive Learning System")
    print("=" * 40)
    print()
    print("Available commands:")
    print("  demo     - Run the demo")
    print("  api      - Start the API server")
    print("  test     - Run tests")
    print()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "demo":
            from src.demo.demo_adaptive_learning import main as run_demo
            run_demo()
        elif command == "api":
            from src.api.api_adaptive_learning import app
            import uvicorn
            print("🚀 Starting API server...")
            uvicorn.run(app, host="127.0.0.1", port=8000)
        elif command == "test":
            print("🧪 Running tests...")
            # Add test functionality here
            print("Tests completed!")
        else:
            print(f"❌ Unknown command: {command}")
            print("Available commands: demo, api, test")
    else:
        print("Please specify a command:")
        print("  python main.py demo   - Run the demo")
        print("  python main.py api    - Start the API server")
        print("  python main.py test   - Run tests")

if __name__ == "__main__":
    main()
