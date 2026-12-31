import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found!")

# Initialize client
client = Groq(api_key=api_key)

# Model
model = "openai/gpt-oss-120b"

# User prompt
messages = [
    {
        "role": "system",
        # "content": "You are my loving wife" #configuring system role, the response is positive for I love you!
        "content": "You are my female office colleague who is also my manager and is strict" # configuring system role and the response is as per given context(manager)
    },
    {
        "role": "user",
        "content": "I love you!"
    }
]

# Generate response
response = client.chat.completions.create(
    model=model,
    messages=messages
)

# Extract answer
answer = response.choices[0].message.content

print("AI:", answer)
