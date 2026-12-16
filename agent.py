import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import (
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers,
    get_current_datetime,
    greet_user,
)


# Load variables from the .env file.
load_dotenv()

# Read the API key.
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY is missing. Check your .env file."
    )

# Create the Gemini client.
client = genai.Client(api_key=api_key)

# Select a Gemini model available to your API account.
MODEL = "gemini-3.8-flash"

# Register Python functions as Gemini tools.
agent_tools = [
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers,
    get_current_datetime,
    greet_user,
]


def ask_agent(user_question: str) -> str:
    """Send a question to Gemini with Python tools enabled."""

    response = client.models.generate_content(
        model=MODEL,
        contents=user_question,
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a helpful beginner-friendly Python AI Agent. "
                "Use the registered calculator tools for arithmetic. "
                "Use the date-time tool for the computer's current "
                "date or time. Use the greeting tool for personalized "
                "greetings. Answer general knowledge questions directly. "
                "Explain answers in simple language."
            ),
            tools=agent_tools,
            temperature=0.2,
            max_output_tokens=1000,
        ),
    )

    return response.text or "The model returned no text response."
