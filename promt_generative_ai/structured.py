# Structured Output (JSON Extraction)

import json
from openai import OpenAI

# 1. Connect to local Ollama
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

# 2. Select your LLM
MODEL = "llama3.2:3b"

# 3. Input email
email = "Hi, order 1042 never arrived and it's been two weeks. Please help!"

messageBasic = [
    {
        "role": "system",
        "content": """
Extract information from the customer email.
Put the complete email string in the keys "mainEmail" and "completeEmail".
Put the actual email text in the key "email".

Return ONLY valid JSON with these exact keys:
- order_id: integer
- issue: string
- email: string
- mainEmail: string
- completeEmail: string
""".strip()
    },
    {
        "role": "user",
        "content": email
    }
]


def extract_email_info(messages: list) -> dict:
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0,
        response_format={"type": "json_object"}
    )
    raw_content = response.choices[0].message.content
    return json.loads(raw_content)


if __name__ == "__main__":
    try:
        parsed_data = extract_email_info(messageBasic)
        print("Extracted JSON:")
        print(json.dumps(parsed_data, indent=2))
        print("\nOrder ID:", parsed_data.get("order_id"))
        print("Issue:", parsed_data.get("issue"))
    except json.JSONDecodeError as e:
        print("JSON parsing failed:", e)
    except Exception as e:
        print("Error calling Ollama:", e)