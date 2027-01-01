Week 1 – Day 3: Understanding Tokens in LLMs
Objective
Understand what tokens are, how Large Language Models process text using tokens, and how to track token usage when making API requests.

This experiment explores tokenization through the Groq API using the GPT-OSS 120B model. It also compares token usage across prompts of different lengths and observes how the response-token limit affects generated output.
1. Technologies Used
- Python: Programming language used to write the experiment.
- Groq API: Provides access to hosted LLMs.
- Groq Python SDK: Allows interaction with Groq models through Python.
- Python-dotenv: Loads environment variables from a .env file.
- GPT-OSS 120B: The language model used for generating responses.
2. Project Setup
Install Dependencies
Using UV:
uv add groq python-dotenv
Configure API Key
Create a .env file in the project directory:
GROQ_API_KEY=your_groq_api_key
The API key is loaded using python-dotenv and accessed through Python's environment variable functionality.

Important: Never expose your API key or commit the .env file to GitHub.
3. Implementation – tokens.py
Step 1: Import Libraries
import os
from dotenv import load_dotenv
from groq import Groq
- os: Accesses environment variables.
- load_dotenv: Loads variables from the .env file.
- Groq: Initializes the Groq API client.
Step 2: Load the API Key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Add it to your .env file.")
- load_dotenv() loads the variables stored in .env.
- os.getenv() retrieves the value of GROQ_API_KEY.
- The if condition checks whether the key is missing.
- raise ValueError(...) stops the program with a clear error instead of sending a request without an API key.
Step 3: Initialize the Groq Client
client = Groq(api_key=api_key)
Creates a client object that Python uses to communicate with Groq's API.
Step 4: Select the Model
model = "openai/gpt-oss-120b"
Specifies the model that will process the prompts. Groq provides the API infrastructure through which this hosted model is accessed.
Step 5: Prepare Multiple Prompts
prompts = [
    "Hi",
    "Explain time travel in detail.",
    "Write a 1000-word essay on machine learning.",
]
A list is used to store three prompts of different lengths and complexity.

The purpose is to observe how the amount of input text and the generated response can affect token usage.
- The first prompt is short.
- The second prompt asks for a detailed explanation.
- The third prompt requests a long essay.
The prompt's word count alone does not determine its exact token count. Tokenization depends on the tokenizer used by the model.
Step 6: Set the Response Token Limit
max_tokens = 50
Sets a limit on how many tokens the model can generate in the completion.

This is a generation limit, not a limit on the number of tokens in the input prompt. Because the limit is only 50, even the prompt requesting a 1000-word essay will receive a much shorter response.
Step 7: Iterate Through the Prompts
for index, prompt in enumerate(prompts, start=1):
    messages = [
        {"role": "user", "content": prompt}
    ]
- for runs the same process for every prompt in the list.
- enumerate() provides both the prompt and its sequence number.
- start=1 makes the numbering begin at 1.
- Each prompt is placed in a message dictionary with a role and content.
- The message dictionary is placed inside a list because the chat-completion API expects a list of messages.
Step 8: Send the API Request
response = client.chat.completions.create(
    model=model,
    messages=messages,
    max_tokens=max_tokens,
)
Sends the request to Groq.

The request contains:
- model: The selected LLM.
- messages: The conversation input.
- max_tokens: The maximum number of tokens allowed in the generated completion.
The API returns a response object containing the generated answer, usage information, and other metadata.
Step 9: Extract Usage and Completion Information
usage = response.usage
choice = response.choices[0]
- response.usage contains token-usage information for the request.
- response.choices[0] accesses the first generated completion choice.
The script then reads the following fields:
usage.prompt_tokens
usage.completion_tokens
usage.total_tokens
choice.finish_reason
choice.message.content
Understanding these fields:
- prompt_tokens: Number of tokens used by the input sent to the model.
- completion_tokens: Number of tokens generated in the response.
- total_tokens: Total token usage for the request. It is generally the sum of prompt and completion tokens.
- finish_reason: Explains why the model stopped generating.
- choice.message.content: Contains the generated text.
Step 10: Display the Results
print(f"Prompt tokens: {usage.prompt_tokens}")
print(f"Completion tokens: {usage.completion_tokens}")
print(f"Total tokens: {usage.total_tokens}")
print(f"Finish reason: {choice.finish_reason}")
The script displays the prompt, generated response, token counts, and finish reason for each request.

This makes it possible to compare token usage across the three prompts.
4. Important Concepts Learned
What is a Token?
A token is a piece of text that a language model processes. A token can represent:
- A complete word.
- Part of a word.
- Punctuation.
- A space or other text fragment, depending on the tokenizer.
A token is not necessarily equal to one word or one character.

For example, a common word may be represented by one token, while a less common or longer word may be split into multiple tokens. The exact split depends on the tokenizer used by the model.
How Does an LLM Process Text?
An LLM does not directly process a sentence as ordinary human-readable text.

At a simplified level:
1. The input text is passed through a tokenizer.
2. The tokenizer splits the text into tokens.
3. Tokens are represented using numerical token IDs.
4. The model processes those token IDs and generates output token IDs.
5. The generated token IDs are decoded back into readable text.
Tokens are therefore the basic text units used in the model's input and output process.
What are Prompt Tokens?
Prompt tokens are the tokens present in the input sent to the model.

For example:
prompt = "Explain time travel in detail."
The tokenizer converts this input into tokens before the model processes it. The API reports the number of input tokens through usage.prompt_tokens.
What are Completion Tokens?
Completion tokens are the tokens generated by the model as its response.

The API reports their number through usage.completion_tokens.
What are Total Tokens?
Total tokens represent the combined token usage of the input and generated output.
Total Tokens = Prompt Tokens + Completion Tokens
For example, if a request uses 10 prompt tokens and generates 40 completion tokens:
Total Tokens = 10 + 40 = 50
The actual counts are returned by the API and can vary depending on the prompt, model, and response.
What is max_tokens?
max_tokens sets the maximum number of tokens the model can generate for the completion.

For example:
max_tokens = 50
This limits the generated response to at most 50 tokens. It does not mean that the complete request, including the input prompt, is limited to 50 tokens.

A low value can cause a response to stop before the model has completed its answer.
What is finish_reason?
finish_reason tells us why the model stopped generating a response.

Common values include:
- stop: The model reached a natural stopping point or a configured stop condition.
- length: Generation stopped because the token limit was reached.
In this experiment, the third prompt requests a 1000-word essay, but max_tokens is set to 50. Therefore, the response may be cut short and the finish reason may be length.

The exact finish reason depends on the response returned by the API.
Why Does Token Usage Matter?
Token usage matters because:
1. API usage and pricing can depend on the number of input and output tokens.
2. Models have context limits that restrict how much input and conversation history they can process.
3. Longer prompts and responses generally consume more tokens.
4. Token limits can affect how complete a generated response is.
Token counts are model/tokenizer-dependent, so the same text can have different token counts with different models.
5. Execution
Run the Python file from the Day 3 project directory:
python tokens.py
Alternatively, when using UV:
uv run python tokens.py
The program sends all three prompts to the selected model and prints the generated response and token-usage details for each request.
6. Important Observation
The third prompt asks for a 1000-word essay, but the script sets:
max_tokens = 50
This means the model is not allowed to generate a full 1000-word essay. The prompt itself can still be sent, but the generated completion is restricted by the output-token limit.

To experiment with longer responses, increase max_tokens to a suitable value supported by the selected model and API.

Also, token count is not the same as word count. A 50-token response does not necessarily contain 50 words.
7. Key Takeaways
1. Understood that tokens are the text units processed by an LLM.
2. Learned that a token can be a word, part of a word, punctuation, or another text fragment.
3. Understood the simplified process of tokenization, token IDs, model generation, and decoding.
4. Learned the difference between prompt tokens and completion tokens.
5. Understood how to calculate total token usage.
6. Learned how to retrieve token-usage information through response.usage.
7. Understood how max_tokens limits generated output.
8. Learned how finish_reason helps identify why generation stopped.
9. Observed that token usage is relevant to API cost and model context limits.
Day 3 completed: Learned the fundamentals of LLM tokenization and used the Groq API to inspect prompt tokens, completion tokens, total token usage, and response finish reasons.