Week 1 – Day 4: JSON and Pydantic
Objective
Understand how to work with structured data in Python using JSON and Pydantic, and learn how to get an LLM to return data in a predictable format instead of an ordinary text response.

In this exercise, I use the Groq API and the GPT-OSS 120B model to extract customer information from a message, return it as structured JSON, and validate that data using Pydantic.
1. Technologies Used
- Python: Programming language used to write the application.
- Groq API: Provides access to hosted Large Language Models.
- Groq Python SDK: Allows interaction with Groq models through Python.
- python-dotenv: Loads environment variables from a .env file.
- JSON: A lightweight text format used to represent structured data.
- Pydantic: A Python library used to define data models and validate data.
- GPT-OSS 120B: The language model used to extract information from the customer message.
2. Project Setup
Install Dependencies
Using UV:
uv add groq python-dotenv pydantic
Configure API Key
Create a .env file in the project directory and add your Groq API key:
GROQ_API_KEY=your_groq_api_key
Load the environment variable in Python:
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Add it to your .env file.")
Keep the .env file private. Do not commit API keys to GitHub.
3. Implementation
Step 1: Import Required Libraries
import json
import os

from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field
- json handles conversion between JSON strings and Python data.
- os reads environment variables.
- load_dotenv loads values from the .env file.
- Groq initializes the API client.
- BaseModel and Field are used to define a Pydantic model.
Step 2: Initialize the Groq Client
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Add it to your .env file.")

client = Groq(api_key=api_key)
model = "openai/gpt-oss-120b"
The API key is read from the environment rather than being written directly in the source code.
Step 3: Define a Pydantic Model
class Ticket(BaseModel):
    name: str = Field(description="Customer's full name")
    email: str = Field(description="Customer's email address")
    phone: str | None = Field(
        description="Customer phone number, or null if missing"
    )
    issue: str = Field(description="Short description of the customer's issue")
The Ticket class defines the structure expected from the extracted customer information.
- name: str means the name must be a string.
- email: str means the email must be a string.
- phone: str | None means the phone value can be a string or None.
- issue: str means the issue description must be a string.
- Field() adds descriptions that help document the fields and generate a schema.
Note: In Pydantic v2, phone: str | None is still a required field, but its value may be null. To make it optional as well, use phone: str | None = None.
Step 4: Generate a JSON Schema
schema = Ticket.model_json_schema()
Pydantic can generate a JSON Schema from the model. This schema describes the expected fields, their types, and other validation rules.

We can include this schema in the model instructions so the LLM knows the required output structure.
Step 5: Prepare the Customer Message
customer_message = """
Hello, my name is Uvais. I purchased an earphone from your store,
but it has stopped working. Please contact me at Uvais@example.com.
My phone number is 9876543210. I live in Delhi and I play cricket.
"""
The goal is to extract only the relevant customer details. Unrelated information, such as the customer's interest in cricket, should not be included in the ticket.
Step 6: Ask the LLM for Structured JSON
system_prompt = f"""
Extract customer information from the user's message.
Return only a JSON object matching this schema:
{json.dumps(schema, indent=2)}
Use null if the phone number is not provided. Do not invent missing information.
Ignore unrelated details.
"""

messages = [
    {"role": "system", "content": system_prompt},
    {
        "role": "user",
        "content": f"Extract the customer information from this message:\n{customer_message}"
    },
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
Here, two things are important:
- The system prompt explains what information to extract and includes the expected schema.
- response_format requests a response that follows the supplied JSON Schema, where supported by the selected model and API.
Setting temperature=0 makes the output more focused and less variable. It does not guarantee factual correctness.
Step 7: Parse the JSON Response
raw_json = response.choices[0].message.content

if not raw_json:
    raise ValueError("The model returned an empty response.")

data = json.loads(raw_json)
The model response is received as text. json.loads() parses that JSON string into a Python dictionary.
Step 8: Validate the Data with Pydantic
ticket = Ticket.model_validate(data)
Pydantic checks whether the parsed data follows the structure and types defined in the Ticket model.

If the data does not satisfy the model's validation rules, Pydantic raises a ValidationError.
Step 9: Display the Result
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
Useful Pydantic methods:
- model_dump() converts the model into a Python dictionary.
- model_dump_json() converts the model into a JSON string.
- model_validate() validates input data and creates a Pydantic model instance.
4. Important Concepts Learned
4.1 What is JSON?
JSON stands for JavaScript Object Notation. It is a text-based format used to store and exchange structured data.

Example:
{
  "name": "Uvais",
  "email": "Uvais@example.com",
  "phone": "9876543210",
  "issue": "earphone has stopped working"
}
JSON represents data using key-value pairs, arrays, strings, numbers, booleans, and null.
4.2 JSON vs Python Dictionary
JSON and Python dictionaries look similar, but they are not the same thing.
- JSON is a language-independent text format used for data exchange.
- Python dictionary is a data structure available inside a running Python program.
Python provides two commonly used functions to convert between them:
# JSON string -> Python dictionary
data = json.loads('{"name": "Uvais"}')

# Python dictionary -> JSON string
json_text = json.dumps(data)
4.3 What is Pydantic?
Pydantic is a Python library used to define data structures and validate data using Python type annotations.

Instead of manually checking every field, we define a model:
class User(BaseModel):
    name: str
    age: int
Pydantic then validates incoming data against the model.
4.4 What is a Schema?
A schema describes the expected structure of data.

For example, a customer ticket schema can specify that:
- name must be a string.
- email must be a string.
- phone can be a string or null.
- issue must be a string.
A schema acts like a blueprint. It tells the system what the data should look like, not whether the information itself is factually true.
4.5 What is Structured Output?
Normally, an LLM may return information as a paragraph:
The customer's name is Uvais, and his earphone has stopped working.

This is understandable to a person, but an application has to interpret the text before using the information.

With structured output, the model is asked to return data in a defined format, such as JSON. The application can then parse and validate that data before using it.
4.6 JSON Parsing vs Pydantic Validation
These are two separate operations:
1. JSON parsing: json.loads() checks whether the text is valid JSON and converts it into Python data.
2. Data validation: Ticket.model_validate() checks whether that Python data matches the defined Pydantic model.
Valid JSON does not automatically mean valid application data.

For example, this is valid JSON:
{
  "name": 123,
  "email": "Uvais@example.com",
  "phone": null,
  "issue": "Phone not working"
}
But it does not match the Ticket model because name is expected to be a string.
4.7 Structured Data Does Not Guarantee Correct Facts
Pydantic validates the structure and types of data. It does not independently verify whether the extracted information is true.

For example, a correctly formatted email field may still contain an email address that does not belong to the customer.

Therefore, remember:
- Structured output helps control the response format.
- JSON parsing converts the response into Python data.
- Pydantic validates the data structure and types.
- Application-level checks or external verification may still be necessary.
5. Execution
Run the Python file using UV:
uv run python pydantic_json.py
The program should:
1. Read the Groq API key from the .env file.
2. Initialize the Groq client.
3. Send the customer message and expected schema to the LLM.
4. Receive a structured JSON response.
5. Parse the JSON response into a Python dictionary.
6. Validate the dictionary using Pydantic.
7. Print the validated customer ticket.
Note: The json_schema response format depends on support from the API and selected model. If the request is rejected, check the current Groq documentation for supported structured-output formats and model compatibility.
6. Key Takeaways
- JSON is a standard text format for representing and exchanging structured data.
- Python dictionaries and JSON objects are related but are not the same thing.
- json.loads() converts a JSON string into Python data.
- json.dumps() converts Python data into a JSON string.
- Pydantic models define the expected structure of data.
- model_json_schema() generates a JSON Schema from a Pydantic model.
- Structured output helps an LLM return data in a predictable format.
- model_validate() validates parsed data against a Pydantic model.
- Correct structure does not guarantee that the extracted information is factually correct.
Day Completed
Week 1 – Day 4 completed: Learned how JSON represents structured data, how Pydantic defines and validates data models, and how to request structured JSON output from an LLM using the Groq API.