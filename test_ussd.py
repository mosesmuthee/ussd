"""
Test script for HaliCred USSD Service (FastAPI)
Run this to test the USSD service locally
"""

import requests
import json

def test_ussd_endpoint():
    """Test the USSD endpoint with sample data"""
    
    # USSD test data (form-encoded for FastAPI)
    test_data = {
        'sessionId': 'ATUid_test123',
        'serviceCode': '*384*1#',
        'phoneNumber': '+254712345678',
        'text': ''
    }
    
    # Test main menu
    print("Testing USSD Main Menu...")
    try:
        response = requests.post(
            'http://localhost:5000/ussd', 
            data=test_data,
            headers={'Content-Type': 'application/x-www-form-urlencoded'}
        )
        print(f"Response: {response.text}")
        print("-" * 50)
    except requests.exceptions.ConnectionError:
        print("Error: USSD service not running. Start it with 'python run.py' or 'uvicorn ussd_service:app --reload'")
        return False
    
    # Test menu selection
    test_data['text'] = '1'
    print("Testing Account Info Menu...")
    try:
        response = requests.post(
            'http://localhost:5000/ussd', 
            data=test_data,
            headers={'Content-Type': 'application/x-www-form-urlencoded'}
        )
        print(f"Response: {response.text}")
        print("-" * 50)
    except requests.exceptions.ConnectionError:
        print("Error: USSD service not running.")
        return False
    
    return True

def test_health_endpoint():
    """Test the health check endpoint"""
    print("Testing Health Endpoint...")
    try:
        response = requests.get('http://localhost:5000/health')
        print(f"Health Check: {response.json()}")
        print("-" * 50)
        return True
    except requests.exceptions.ConnectionError:
        print("Error: USSD service not running.")
        return False

if __name__ == '__main__':
    print("HaliCred USSD Service Test")
    print("=" * 50)
    
    if test_health_endpoint():
        test_ussd_endpoint()
    
    print("Test completed!")
    print("\nTo start the USSD service:")
    print("1. Set up your .env file with AT_API_KEY")
    print("2. Run: python run.py")
    print("3. Test with: python test_ussd.py")
