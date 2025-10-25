"""
Configuration Manager - Loads and manages application configuration.
Reads from environment variables with fallback to default values.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

# Database Configuration
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = int(os.getenv('DB_PORT', '3306'))
DB_NAME = os.getenv('DB_NAME', 'request_system')
DB_USER = os.getenv('DB_USER', 'root')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')

# Upload Configuration
UPLOAD_DIRECTORY = os.getenv('UPLOAD_DIRECTORY', './uploads')
MAX_FILE_SIZE_MB = int(os.getenv('MAX_FILE_SIZE_MB', '5'))

# Authentication Tokens (DO NOT use in production!)
# These are hardcoded tokens for demo purposes only
COORDINATOR_TOKEN = os.getenv('COORDINATOR_TOKEN', 'COORD_TOKEN_2025')
HOD_TOKEN = os.getenv('HOD_TOKEN', 'HOD_TOKEN_2025')

# Server Configuration
SERVER_PORT = int(os.getenv('SERVER_PORT', '5000'))
DEBUG_MODE = os.getenv('DEBUG_MODE', 'True').lower() in ('true', '1', 'yes')

# Logging
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')


def is_valid_coordinator_token(token):
    """
    Validate coordinator token.
    
    Args:
        token (str): Token to validate
        
    Returns:
        bool: True if token is valid, False otherwise
    """
    if not token or not token.strip():
        return False
    return token == COORDINATOR_TOKEN


def is_valid_hod_token(token):
    """
    Validate HOD token.
    
    Args:
        token (str): Token to validate
        
    Returns:
        bool: True if token is valid, False otherwise
    """
    if not token or not token.strip():
        return False
    return token == HOD_TOKEN


def get_database_config():
    """
    Get database configuration as a dictionary.
    
    Returns:
        dict: Database configuration parameters
    """
    return {
        'host': DB_HOST,
        'port': DB_PORT,
        'database': DB_NAME,
        'user': DB_USER,
        'password': DB_PASSWORD
    }
