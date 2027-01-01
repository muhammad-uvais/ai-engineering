import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Add it to your .env file.")

client = Groq(api_key=api_key)

model = "openai/gpt-oss-120b"

# Three prompts to compare input and output token usage.
prompts = [
    "Hi",
    "Explain time travel in detail.",
    "Write a 1000-word essay on machine learning.",
]

# Set a response-token limit. Increase it to allow longer responses.
max_tokens = 50

for index, prompt in enumerate(prompts, start=1):
    messages = [
        {"role": "user", "content": prompt}
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
    )

    usage = response.usage
    choice = response.choices[0]

    print(f"\\n{'=' * 55}")
    print(f"Prompt {index}: {prompt}")
    print(f"Response: {choice.message.content}")
    print(f"Prompt tokens: {usage.prompt_tokens}")
    print(f"Completion tokens: {usage.completion_tokens}")
    print(f"Total tokens: {usage.total_tokens}")
    print(f"Finish reason: {choice.finish_reason}")
