#!/usr/bin/env python3
"""
Final verification script for the Feedback Analysis Application
"""

import os
import sys
import pandas as pd
from app import app, analyze_sentiment, process_feedback_data

def verify_environment():
    """Check if all environment requirements are met"""
    print("🔍 ENVIRONMENT VERIFICATION")
    print("=" * 50)
    
    # Check Python version
    python_version = sys.version.split()[0]
    print(f"✅ Python Version: {python_version}")
    
    # Check API key
    api_key = os.environ.get('GEMINI_API_KEY')
    if api_key:
        print("✅ GEMINI_API_KEY: Set correctly")
    else:
        print("❌ GEMINI_API_KEY: Not set")
        return False
    
    # Check directories
    dirs_to_check = ['templates', 'uploads']
    for directory in dirs_to_check:
        if os.path.exists(directory):
            print(f"✅ Directory '{directory}': Exists")
        else:
            print(f"❌ Directory '{directory}': Missing")
            return False
    
    # Check template files
    templates = ['templates/upload.html', 'templates/dashboard.html']
    for template in templates:
        if os.path.exists(template):
            print(f"✅ Template '{template}': Exists")
        else:
            print(f"❌ Template '{template}': Missing")
            return False
    
    return True

def test_functionality():
    """Test core functionality"""
    print("\n🧪 FUNCTIONALITY TESTING")
    print("=" * 50)
    
    # Test sentiment analysis
    try:
        test_text = "This is a great event with excellent organization!"
        result = analyze_sentiment(test_text)
        if isinstance(result, dict) and 'label' in result and 'score' in result:
            print(f"✅ Sentiment Analysis: Working (Label: {result['label']}, Score: {result['score']})")
        else:
            print("❌ Sentiment Analysis: Failed - Invalid response format")
            return False
    except Exception as e:
        print(f"❌ Sentiment Analysis: Failed - {str(e)}")
        return False
    
    # Test CSV processing
    try:
        if os.path.exists('sample_feedback.csv'):
            df = pd.read_csv('sample_feedback.csv')
            results = process_feedback_data(df)
            
            required_keys = ['sentimentCounts', 'averageSentimentScore', 'totalComments']
            if all(key in results for key in required_keys):
                print(f"✅ CSV Processing: Working ({results['totalComments']} comments processed)")
            else:
                print("❌ CSV Processing: Failed - Missing result keys")
                return False
        else:
            print("❌ CSV Processing: Cannot test - sample_feedback.csv missing")
            return False
    except Exception as e:
        print(f"❌ CSV Processing: Failed - {str(e)}")
        return False
    
    # Test Flask app initialization
    try:
        with app.test_client() as client:
            response = client.get('/')
            if response.status_code == 200:
                print("✅ Flask Application: Working")
            else:
                print(f"❌ Flask Application: Failed - Status code {response.status_code}")
                return False
    except Exception as e:
        print(f"❌ Flask Application: Failed - {str(e)}")
        return False
    
    return True

def main():
    """Run complete verification"""
    print("🚀 FEEDBACK ANALYSIS APPLICATION VERIFICATION")
    print("=" * 60)
    
    env_ok = verify_environment()
    if not env_ok:
        print("\n❌ VERIFICATION FAILED: Environment issues detected")
        return False
    
    func_ok = test_functionality()
    if not func_ok:
        print("\n❌ VERIFICATION FAILED: Functionality issues detected")
        return False
    
    print("\n🎉 VERIFICATION SUCCESSFUL!")
    print("=" * 50)
    print("✅ All checks passed!")
    print("✅ Application is ready to use!")
    print("\n📝 To start the application:")
    print("   python app.py")
    print("\n🌐 Then visit: http://localhost:5000")
    
    return True

if __name__ == "__main__":
    main()
