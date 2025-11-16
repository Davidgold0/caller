#!/usr/bin/env python3
"""
Simple app that calls a URL from an environment variable
"""

import os
import sys
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def call_url():
    """Call the URL specified in the API_URL environment variable"""
    
    # Get the URL from environment variable
    url = os.getenv('API_URL')
    
    if not url:
        print("Error: API_URL environment variable is not set")
        sys.exit(1)
    
    # Check if POST method should be used (default is GET)
    use_post = os.getenv('USE_POST', 'false').lower() in ('true', '1', 'yes')
    method = "POST" if use_post else "GET"
    
    print(f"Calling URL: {url} (Method: {method})")
    
    try:
        # Make the HTTP request (POST or GET)
        if use_post:
            response = requests.post(url, timeout=10)
        else:
            response = requests.get(url, timeout=10)
        
        # Print the response details
        print(f"\nStatus Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print(f"\nResponse Body:\n{response.text}")
        
        return response
        
    except requests.exceptions.RequestException as e:
        print(f"Error calling URL: {e}")
        sys.exit(1)

if __name__ == "__main__":
    call_url()
