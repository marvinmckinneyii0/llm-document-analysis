import os
from dotenv import load_dotenv

def initialize_env():
    """Initializes environment variables and returns the API key."""
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ ERROR: OPENAI_API_KEY not found in .env file.")
    return api_key

def print_separator():
    print("\n" + "-"*30 + "\n")