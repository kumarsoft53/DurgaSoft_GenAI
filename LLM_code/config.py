import os
from dotenv import load_dotenv

# Load variables from the .env file
load_dotenv()

# Read the OpenAI API Key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Validate that the key exists
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY not found. Please check your .env file.")