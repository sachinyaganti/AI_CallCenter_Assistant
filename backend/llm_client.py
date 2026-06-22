"""
==================================================
LLM Client
AI Call Center Assistant
==================================================
"""

import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Read API Key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("Groq API Key not found in .env file.")

# Read model name
MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "llama-3.3-70b-versatile"
)

# Debug prints
print(f"API Key Loaded: {GROQ_API_KEY[:10]}...")
print(f"Model Loaded: {MODEL_NAME}")

# Create client
client = Groq(api_key=GROQ_API_KEY)


def get_client():
    return client


def get_model():
    return MODEL_NAME