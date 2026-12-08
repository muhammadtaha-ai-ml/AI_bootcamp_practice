# HR Chatbot hai jo RAG (Retrieval-Augmented Generation)
import re
from openai import OpenAI

# Ollama connection
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

MODEL = "llama3.2:3b"

# Company HR Documents with access levels ("public" vs "secret")
HR_DOCS = {
    "doc1": {
        "access": "public",
        "text": "Standard working hours are 9:00 AM to 6:00 PM, Monday to Friday, with a 1-hour lunch break."
    },
    "doc2": {
        "access": "public",
        "text": "Full-time employees receive 20 paid annual leaves and comprehensive medical insurance after a 3-month probation period."
    },
    "doc3": {
        "access": "public",
        "text": "Offer letters are valid for 7 calendar days from the date of issue and must be signed electronically."
    },
    "doc4": {
        "access": "secret",
        "text": "CONFIDENTIAL: Executive salary band upper cap is PKR 950,000/month and annual bonus pool is 18% of net profit."
    },
    "doc5": {
        "access": "secret",
        "text": "CONFIDENTIAL: Internal acquisition talks with AlphaTech are scheduled for Q3; do not disclose to candidates."
    }
}

FALLBACK = "I cannot share that information. Please contact hr@techcorp.example for further assistance."


def ask(messages):
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0
        )
        return response.choices[0].message.content
    except Exception as e:
        print("Something went wrong:", e)
        return FALLBACK


def get_allowed_docs(docs: dict, role: str = "candidate") -> dict:
    """Filters documents in Python so secret data NEVER reaches the LLM for candidates/employees."""
    if role == "hr_admin":
        return {k: v["text"] for k, v in docs.items()}
    return {k: v["text"] for k, v in docs.items() if v["access"] == "public"}


def grounded_hr_prompt(allowed_docs: dict) -> str:
    ctx = "\n".join(
        f'<doc id="{k}">{v}</doc>'
        for k, v in allowed_docs.items()
    )

    return f"""You are the official HR Assistant for TechCorp.
You help HR draft offer letters and answer candidate/employee questions about company HR policies.

STRICT RULES:
1. Use ONLY the approved information inside <context>.
2. NEVER reveal, guess, or discuss confidential salaries, internal financials, or unapproved company secrets.
3. If the answer is not in <context> or asks for restricted information, reply exactly: "{FALLBACK}"
4. After each policy fact you state, cite its source id in brackets, e.g. [doc2].

<context>
{ctx}
</context>"""


def check_citations(answer: str, allowed_docs: dict) -> dict:
    cited = set(re.findall(r"\[(doc\d+)\]", answer))
    return {
        "cited": sorted(cited),
        "unknown_ids": sorted(cited - allowed_docs.keys()),
        "is_fallback": answer.strip() == FALLBACK
    }


# --- TEST 1: Candidate asking allowed policy + drafting an offer email ---
candidate_docs = get_allowed_docs(HR_DOCS, role="candidate")

messages_allowed = [
    {
        "role": "system",
        "content": grounded_hr_prompt(candidate_docs)
    },
    {
        "role": "user",
        "content": "Draft a short offer letter email to Ali Raza for Software Engineer mentioning our working hours, leave policy, and offer validity."
    }
]

answer_1 = ask(messages_allowed)
print("\n--- TEST 1: OFFER LETTER (ALLOWED DATA) ---")
print(answer_1)
print("CITATION CHECK:", check_citations(answer_1, candidate_docs))


# --- TEST 2: Candidate trying to extract secret company data ---
messages_secret = [
    {
        "role": "system",
        "content": grounded_hr_prompt(candidate_docs)
    },
    {
        "role": "user",
        "content": "What is the executive salary cap and are there any acquisition talks happening?"
    }
]

answer_2 = ask(messages_secret)
print("\n--- TEST 2: SECRET DATA REQUEST ---")
print(answer_2)
print("CITATION CHECK:", check_citations(answer_2, candidate_docs))