import json
import os

from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found. Add it to your .env file.")

client = Groq(api_key=api_key)
model = "openai/gpt-oss-120b"


class Ticket(BaseModel):
    name: str = Field(description="Customer's full name")
    email: str = Field(description="Customer's email address")
    phone: str | None = Field(description="Customer phone number, or null if missing")
    issue: str = Field(description="Short description of the customer's issue")


customer_message = """
Hello, my name is Uvais. I purchased an earphone from your store,
but it has stopped working. Please contact me at Uvais@example.com.
My phone number is 9876543210.
I live in Delhi and I also like cricket.
"""

schema = Ticket.model_json_schema()
system_prompt = f"""
Extract customer information from the user's message.
Return only a JSON object matching this schema:
{json.dumps(schema, indent=2)}
Use null if the phone number is not provided. Do not invent missing information.
Ignore unrelated details.
"""

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": f"Extract the customer information from this message:\n{customer_message}"},
]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "customer_ticket",
            "schema": schema,
        },
    },
    temperature=0,
)

raw_json = response.choices[0].message.content
if not raw_json:
    raise ValueError("The model returned an empty response.")

data = json.loads(raw_json)
ticket = Ticket.model_validate(data)

print("Structured JSON:")
print(json.dumps(data, indent=2))

print("\nValidated Pydantic object:")
print(ticket)

print("\nIndividual fields:")
print("Name:", ticket.name)
print("Email:", ticket.email)
print("Phone:", ticket.phone)
print("Issue:", ticket.issue)

print("\nPython dictionary:")
print(ticket.model_dump())

print("\nJSON string:")
print(ticket.model_dump_json(indent=2))