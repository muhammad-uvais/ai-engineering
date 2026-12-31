# import os
# from pathlib import Path
# from dotenv import load_dotenv
# from groq import Groq

# load_dotenv()
# my_api_key=os.getenv("GROQ_API_KEY")

# if not my_api_key:
#     raise ValueError("API key not found !")

# client = Groq(api_key = my_api_key)

# model = "openai/gpt-oss-120b"
# role = "user"
# prompt = "Do you know Virat Kohli ?"
# message = {
#     "role" : role,
#     "content" : prompt
# }

# messages = [message]

# response = client.chat.completions.create(
#     model = model,
#     messages = messages
# )
# print(response)
# print("-------------------------")

# answer = response.choices[0].message.content
# print(answer)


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
        "content": "You are a helpful cricket expert. Keep answers concise."
    },
    {
        "role": "user",
        "content": "Do you know his age?"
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
