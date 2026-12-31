# Week 1 – Day 1: Introduction to LLM API

## Objective

Understand how to interact with a Large Language Model (LLM) using an API and generate responses programmatically through Python.

This is my first hands-on experiment with an LLM using the Groq API and the GPT-OSS 120B model.

## 1. Technologies Used

- **Python:** Programming language.
- **Groq API:** Provides access to hosted LLMs.
- **Groq Python SDK:** Allows interaction with Groq models through Python.
- **Python-dotenv:** Loads environment variables from a `.env` file.
- **GPT-OSS 120B:** The language model used for generating responses.

## 2. Project Setup

### Install Dependencies

Using UV:

```bash
uv add groq python-dotenv
```

### Configure API Key

Create a `.env` file in the root directory of the repository:

```env
GROQ_API_KEY=your_groq_api_key
```

The API key is loaded using `python-dotenv` and accessed through Python's environment variable functionality.

**Important:** Never expose API keys or commit the `.env` file to GitHub.

## 3. Implementation – `hello_llm.py`

### Step 1: Import Libraries

```python
import os
from dotenv import load_dotenv
from groq import Groq
```

- `os`: Accesses environment variables.
- `load_dotenv`: Loads variables from the `.env` file.
- `Groq`: Initializes the Groq API client.

### Step 2: Load API Key

```python
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found!")
```

Loads the API key from `.env` and checks whether it is available.

### Step 3: Initialize the Client

```python
client = Groq(api_key=my_api_key)
```

Creates a Groq client that will be used to communicate with the API.

### Step 4: Select the Model

```python
model = "openai/gpt-oss-120b"
```

Specifies which LLM should process the request.

The model is hosted and served through Groq.

### Step 5: Prepare the Message

```python
role = "user"
prompt = "Do you know Virat Kohli?"

message = {
    "role": role,
    "content": prompt
}

messages = [message]
```

The API accepts messages as a list of dictionaries.

Each message contains:

- `role`: Identifies who is sending the message.
- `content`: Contains the actual text.

Here, the role is `user`, meaning the message comes from the user.

### Step 6: Send the API Request

```python
response = client.chat.completions.create(
    model=model,
    messages=messages
)
```

Sends the model name and conversation messages to Groq.

The API processes the request and returns a response object containing the generated answer and other metadata.

### Step 7: Extract the Answer

```python
answer = response.choices[0].message.content

print(response)
print("-------------------------")
print(answer)
```

Understanding the response structure:

- `response`: Complete API response object.
- `choices`: Contains the generated completion choices.
- `[0]`: Accesses the first choice.
- `message`: Contains the assistant's message.
- `content`: Contains the generated text.

## 4. Important Concepts Learned

### What is an API?

An API (Application Programming Interface) allows different software applications to communicate with each other.

In this experiment, Python communicates with Groq's API to send prompts and receive LLM-generated responses.

### What is an LLM?

A Large Language Model is an AI model trained on large amounts of text to understand and generate human-like language.

Examples include GPT, Gemini, Llama and other language models.

### What is Inference?

Inference is the process of using an already-trained model to generate an output based on an input.

In this experiment:

1. Python sends a prompt to Groq.
2. Groq processes the request using the selected model.
3. The model generates a response.
4. Python receives and extracts the generated text.

No model training takes place in this experiment.

### What is a Prompt?

A prompt is the input or instruction provided to an LLM to generate a response.

Example:

```python
prompt = "Do you know Virat Kohli?"
```

### What is a Model?

A model is the underlying trained AI system responsible for generating responses.

Here, `openai/gpt-oss-120b` is the selected model, while Groq provides the API infrastructure to access it.

## 5. Execution

Run the Python file from the Day 1 project directory:

```bash
python hello_llm.py
```

Alternatively, when using UV:

```bash
uv run python hello_llm.py
```

## 6. Key Takeaways

1. Learned how to connect a Python application to an LLM through an API.
2. Understood how to securely load API keys using environment variables.
3. Learned how to initialize the Groq client.
4. Understood the structure of chat completion messages using `role` and `content`.
5. Learned how to send prompts and receive model-generated responses.
6. Understood the basic concept of LLM inference.

**Day 1 completed:** Successfully connected to an LLM through the Groq API and generated my first AI response using Python.