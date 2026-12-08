from openai import OpenAI

# 1. Connect to Ollama running on our computer
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

# 2. Select our downloaded model
model = "llama3.2:3b"

# 3. Send a question to the model
response = client.chat.completions.create(
    model=model,

    messages = [
    {
        "role": "system",
        "content": "Classify sentiment as positive, negative or mixed. Return JSON only."
    },
    {
        "role": "user",
        "content": 'Review: "Loved it!"'
    },
    {
        "role": "assistant",
        "content": '{"sentiment": "positive"}'
    },
    {
        "role": "user",
        "content": 'Review: "Never arrived."'
    },
    {
        "role": "assistant",
        "content": '{"sentiment": "negative"}'
    },
    {
        "role": "user",
        "content": 'Review: "Good book, slow courier."'
    },
    {
        "role": "assistant",
        "content": '{"sentiment": "mixed"}'
    },
    {
        "role": "user",
        "content": "Stopped working after two days, complete waste of money."
    }
]
)

# 4. Display the model's response
print(response.choices[0].message.content)