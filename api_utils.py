"""
API Utilities for EcoEats Project
This module provides utilities for handling API keys and configurations
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_ors_api_key():
    """
    Get OpenRouteService API key from environment variables
    
    Returns:
        str: The API key for OpenRouteService
        
    Raises:
        ValueError: If API key is not found in environment variables
    """
    api_key = os.getenv('ORS_API_KEY')
    if not api_key:
        raise ValueError(
            "ORS_API_KEY not found in environment variables. "
            "Please create a .env file with your API key: ORS_API_KEY=your_key_here"
        )
    return api_key

def get_google_maps_api_key():
    """
    Get Google Maps API key from environment variables
    
    Returns:
        str: The API key for Google Maps, or None if not set
    """
    return os.getenv('GOOGLE_MAPS_API_KEY')

def get_weather_api_key():
    """
    Get Weather API key from environment variables
    
    Returns:
        str: The API key for Weather API, or None if not set
    """
    return os.getenv('WEATHER_API_KEY')

def validate_api_keys():
    """
    Validate that all required API keys are present
    
    Returns:
        bool: True if all required keys are present
        
    Raises:
        ValueError: If any required API key is missing
    """
    missing_keys = []
    
    try:
        get_ors_api_key()
    except ValueError:
        missing_keys.append('ORS_API_KEY')
    
    if missing_keys:
        raise ValueError(f"Missing required API keys: {', '.join(missing_keys)}")
    
    return True

# Example usage for Jupyter notebooks:
# from api_utils import get_ors_api_key
# API_KEY = get_ors_api_key()
# client = openrouteservice.Client(key=API_KEY)
