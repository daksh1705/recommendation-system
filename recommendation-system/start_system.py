#!/usr/bin/env python3
"""
Start script for the Movie Recommendation System
"""

import os
import sys
import subprocess
import time
import requests

def check_model_files():
    """Check if model files exist"""
    model_path = 'svd_model.pkl'
    trainset_path = 'trainset.pkl'
    
    if not os.path.exists(model_path) or not os.path.exists(trainset_path):
        print("🔄 Model files not found. Training model...")
        try:
            subprocess.run([sys.executable, 'src/model_train.py'], check=True)
            print("✅ Model training completed!")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error training model: {e}")
            return False
    else:
        print("✅ Model files already exist")
    
    return True

def start_flask_app():
    """Start the Flask application"""
    print("🚀 Starting Flask web application...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop the server")
    
    try:
        # Change to app directory
        os.chdir('app')
        
        # Start Flask app
        subprocess.run([sys.executable, 'app.py'], check=True)
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running Flask app: {e}")
        return False
    
    return True

def test_system():
    """Test if the system is working"""
    print("🧪 Testing system...")
    time.sleep(5)  # Wait for Flask to start
    
    try:
        # Test home page
        response = requests.get('http://localhost:5000/', timeout=10)
        if response.status_code == 200:
            print("✅ Home page is accessible")
        else:
            print(f"❌ Home page returned status {response.status_code}")
            return False
        
        # Test recommendation API
        response = requests.post('http://localhost:5000/recommend', 
                               data={'user_id': '1'}, timeout=10)
        if response.status_code == 200:
            print("✅ Recommendation API is working")
            if 'Movie ID:' in response.text:
                print("✅ Recommendations are being generated")
                return True
            else:
                print("❌ No recommendations found in response")
                return False
        else:
            print(f"❌ Recommendation API returned status {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to Flask app")
        return False
    except Exception as e:
        print(f"❌ Error testing system: {e}")
        return False

def main():
    """Main function"""
    print("🎬 Movie Recommendation System")
    print("=" * 40)
    
    # Check and train model if needed
    if not check_model_files():
        return
    
    # Start Flask app in background
    print("🔄 Starting Flask app...")
    flask_process = subprocess.Popen([sys.executable, 'app/app.py'], 
                                   stdout=subprocess.PIPE, 
                                   stderr=subprocess.PIPE)
    
    # Test the system
    if test_system():
        print("\n🎉 System is working correctly!")
        print("📱 Open your browser and go to: http://localhost:5000")
        print("💡 Try entering user ID 1-943 to get recommendations")
        
        # Keep the Flask app running
        try:
            flask_process.wait()
        except KeyboardInterrupt:
            print("\n👋 Stopping server...")
            flask_process.terminate()
    else:
        print("\n❌ System test failed")
        flask_process.terminate()
        return

if __name__ == "__main__":
    main() 