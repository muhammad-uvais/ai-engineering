
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("API key not found!")

client = Groq(api_key=api_key)

model = "openai/gpt-oss-120b"

prompt = """
Explain debugging in programming using an unusual
real-world analogy.

Make it interesting and memorable in 3-4 sentences.
"""

temperatures = [0, 1, 2]

for temp in temperatures:

    print(f"\n{'=' * 20} TEMPERATURE: {temp} {'=' * 20}")

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=temp,
        max_tokens=200
    )

    answer = response.choices[0].message.content

    print(answer)
