import os
from dotenv import load_dotenv
from pathlib import Path
from openai import OpenAI

# Load .env
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Simple test function
def test_agent():
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": "Say hello like a friendly AI agent"}
        ]
    )

    return response.choices[0].message.content


# Run test
output = test_agent()
print("Agent Response:\n", output)