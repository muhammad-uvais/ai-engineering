# Week 1 - Day 2 – System Role and Temperature

This week 1 day 2 explores two important ways to control the behaviour and responses of Large Language Models (LLMs) using the Groq API.

## 1. System Role (`systemRole.py`)

### Objective

Understand how the `system` role influences an LLM's behaviour, personality and response style.

The system message provides instructions or context that guide how the model should respond to user messages.

### Implementation

In this experiment, the same user prompt is tested with two different system instructions.

**Experiment 1: Loving Wife**

```python
{
    "role": "system",
    "content": "You are my loving wife"
}
```

**Experiment 2: Strict Female Office Manager**

```python
{
    "role": "system",
    "content": "You are my female office colleague who is also my manager and is strict"
}
```

**User message (same in both experiments):**

```python
{
    "role": "user",
    "content": "I love you!"
}
```

### Observation

Changing the system instruction changes the context in which the model interprets the user's message.

- With the loving wife instruction, the model is guided to respond affectionately.
- With the strict manager instruction, the model is guided to respond in a professional and strict manner.

**Key Learning:** The system role helps define the assistant's behaviour, personality and response style without changing the underlying model.

---

## 2. Temperature (`temperature.py`)

### Objective

Understand how temperature influences randomness and variation in LLM-generated responses.

Temperature is a parameter passed to the API that affects how the model selects the next token.

### Implementation

The same model and prompt are used while testing three temperature values:

```python
temperatures = [0, 1, 2]
```

**Prompt:**

```text
Explain debugging in programming using an unusual
real-world analogy.

Make it interesting and memorable in 3-4 sentences.
```

The API request:

```python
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
```

### Temperature Comparison

| Temperature | Expected Behaviour |
|---|---|
| 0 | More predictable and consistent responses |
| 1 | More variation in generated responses |
| 2 | Higher randomness and potentially less coherent responses |

### Practical Applications

Application

Suggested Starting Temperature

Coding assistant

0–0.3

Factual Q&A

0–0.3

Summarization

0–0.3

General chatbot

0.5–0.8

Creative writing

0.8–1.2

Brainstorming

1–1.5

These are starting points, not universal settings.

### How Temperature Works

An LLM assigns scores (logits) to possible next tokens. Temperature scales these scores before they are converted into probabilities using the softmax function.

\[
P_i = \frac{e^{z_i/T}}{\sum_j e^{z_j/T}}
\]

Where:

- \(P_i\) = Probability of selecting a token.
- \(z_i\) = Logit score of a token.
- \(T\) = Temperature.

**Lower temperature:** Makes high-probability tokens more dominant.

**Higher temperature:** Flattens the probability distribution, giving less likely tokens a greater chance of being selected.

### Key Learning

- Temperature 0 generally produces more predictable output.
- Increasing temperature allows more variation in responses.
- Higher temperature does not necessarily mean better creativity or accuracy.
- `max_tokens` limits the maximum generated response length; it does not control randomness.

---

## 3. System Role vs Temperature

| System Role | Temperature |
|---|---|
| Defines assistant behaviour | Influences randomness |
| Controls personality and instructions | Influences token selection |
| Guides response style and tone | Controls variation in wording |
| Uses the `system` message | Uses an API parameter |

Both can be used together to customise an AI application's behaviour.

---

## 4. Technologies Used

- Python
- Groq Python SDK
- OpenAI GPT-OSS 120B model (accessed through Groq API)
- Python-dotenv

## 5. Running the Experiments

Make sure your `.env` file contains your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Install the required dependencies if they are not already installed:

```bash
uv add groq python-dotenv
```

Run the experiments:

```bash
python sysrole.py
python temp.py
```

## Key Takeaways

1. System role defines how an LLM should behave.
2. Temperature influences the randomness of generated responses.
3. The same model can behave differently depending on its instructions and generation parameters.
4. These techniques are useful when building chatbots, AI tutors, coding assistants and other AI-powered applications.