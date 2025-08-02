#!/usr/bin/env python3
"""
Main script to run the complete Movie Recommendation System
This script will:
1. Train the model if it doesn't exist
2. Start the Flask web application
"""

import os
import sys
import subprocess

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import flask
        import sklearn
        import numpy
        import pandas
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please install dependencies using: pip install -r requirements.txt")
        return False

def train_model_if_needed():
    """Train the model if it doesn't exist"""
    model_path = 'svd_model.pkl'
    trainset_path = 'trainset.pkl'
    
    if os.path.exists(model_path) and os.path.exists(trainset_path):
        print("✅ Model files already exist")
        return True
    
    print("🔄 Training model...")
    try:
        # Add src directory to path
        sys.path.append('src')
        from src.model_train import train_model
        train_model()
        print("✅ Model training completed successfully")
        return True
    except Exception as e:
        print(f"❌ Error training model: {e}")
        return False

def run_flask_app():
    """Run the Flask web application"""
    print("🚀 Starting Flask web application...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop the server")
    
    try:
        # Change to app directory and run Flask app
        os.chdir('app')
        subprocess.run([sys.executable, 'app.py'], check=True)
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    except Exception as e:
        print(f"❌ Error running Flask app: {e}")

def main():
    """Main function to orchestrate the entire project"""
    print("🎬 Movie Recommendation System")
    print("=" * 40)
    
    # Check dependencies
    if not check_dependencies():
        return
    
    # Train model if needed
    if not train_model_if_needed():
        return
    
    # Run Flask app
    run_flask_app()

if __name__ == "__main__":
    main() 