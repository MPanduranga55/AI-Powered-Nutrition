import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI API Key - Get from environment variable
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# MySQL Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Pandu@1005',
    'database': 'nutrition',
    'port': 3306
}

# Session configuration
SESSION_CONFIG = {
    'cookie_name': 'nutrition_app_session',
    'cookie_key': 'your-secret-key-change-this-in-production',
    'cookie_expiry_days': 30
}

