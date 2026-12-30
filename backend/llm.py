import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

# Locate the project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Get API key
api_key = os.getenv("GROQ_API_KEY")

# Initialize Groq client
if not api_key:
    raise RuntimeError("GROQ_API_KEY not found in .env file")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

def get_llm_response(messages):
    """
    Send conversation messages to Groq
    and return the generated response.
    """

    conversation = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant. "
                       "Explain things clearly and accurately."
        }
    ]

    conversation.extend(messages)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=conversation,
        temperature=0.7
    )

    return response.choices[0].message.content