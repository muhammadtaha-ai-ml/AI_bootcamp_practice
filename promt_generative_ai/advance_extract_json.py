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


def build_advance_messages(email_text: str) -> list:
    return [
        {
            "role": "system",
            "content": """
Extract information from the customer email.

Return valid JSON with exactly these keys:
{
  "order_id": 1042,
  "issue": "Order not delivered after two weeks",
  "mainEmail": "Complete original customer email"
}

Instructions:
- Extract order_id as an integer.
- Extract issue as a short description.
- Copy the complete original customer email into mainEmail.
- Preserve the original email wording exactly.
- Do not summarize or modify mainEmail.
- Return JSON only.
""".strip()
        },
        {
            "role": "user",
            "content": email_text
        }
    ]


def extract_advance_info(email_text: str) -> dict:
    messages = build_advance_messages(email_text)
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0,
        response_format={"type": "json_object"}
    )
    return json.loads(response.choices[0].message.content)


if __name__ == "__main__":
    # Example 1 (from your prompt)
    email_1 = "Hi, order 1042 never arrived and it's been two weeks. Please help!"

    # Example 2 (additional test case)
    email_2 = "Hello support, my order #5089 arrived with a cracked screen yesterday. Please send a replacement."

    for idx, sample_email in enumerate([email_1, email_2], start=1):
        try:
            result = extract_advance_info(sample_email)
            print(f"\n--- Example {idx} Output ---")
            print(json.dumps(result, indent=2))
            print("Exact match check for mainEmail:", result.get("mainEmail") == sample_email)
        except json.JSONDecodeError as e:
            print(f"Example {idx} JSON decode error:", e)
        except Exception as e:
            print(f"Example {idx} API error:", e)