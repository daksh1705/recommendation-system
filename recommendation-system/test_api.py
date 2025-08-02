#!/usr/bin/env python3
"""
Test script to verify the movie recommendation API is working
"""

import requests
import time
import sys

def test_api():
    """Test the recommendation API"""
    
    # Wait for the server to start
    print("Waiting for server to start...")
    time.sleep(3)
    
    # Test the home page
    try:
        response = requests.get('http://localhost:5000/')
        print(f"Home page status: {response.status_code}")
        if response.status_code == 200:
            print("✅ Home page is working")
        else:
            print("❌ Home page failed")
    except Exception as e:
        print(f"❌ Error accessing home page: {e}")
        return False
    
    # Test the recommendation API
    try:
        response = requests.post('http://localhost:5000/recommend', data={'user_id': '1'})
        print(f"Recommendation API status: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ Recommendation API is working")
            
            # Check if the response contains recommendations
            if 'Movie ID:' in response.text:
                print("✅ Recommendations are being displayed")
                return True
            else:
                print("❌ No recommendations found in response")
                return False
        else:
            print("❌ Recommendation API failed")
            return False
            
    except Exception as e:
        print(f"❌ Error accessing recommendation API: {e}")
        return False

if __name__ == "__main__":
    print("🎬 Testing Movie Recommendation System API")
    print("=" * 50)
    
    success = test_api()
    
    if success:
        print("\n🎉 All tests passed! The system is working correctly.")
        print("📱 Open your browser and go to: http://localhost:5000")
    else:
        print("\n❌ Some tests failed. Please check the Flask app.")
        sys.exit(1) 