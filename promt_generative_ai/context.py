# HR Chatbot hai jo RAG (Retrieval-Augmented Generation)
import re
from openai import OpenAI

# Ollama connection
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

MODEL = "llama3.2:3b"


def ask(messages):

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0
        )

    except Exception as e:
        print("Something went wrong:", e)
        return FALLBACK
    return response.choices[0].message.content


DOCS = {
    "doc1": "Fall 2027 applications close on 15 July.",
    "doc2": "BS Computer Science fee: PKR 180,000 per semester.",
    "doc3": "Applicants need 60% marks in intermediate (FSc/ICS or equivalent).",
}

FALLBACK = "I don't have that information. Please email admissions@citycollege.example."

# they only provide information about City College admissions. that you only answer questions about City College admissions. If the answer is not in the context, you must reply with "I don't have that information. Please email
#
def grounded_prompt(docs: dict) -> str:
    ctx = "\n".join(
        f'<doc id="{k}">{v}</doc>'
        for k, v in docs.items()
    )

    return f"""You answer questions about City College admissions (a fictional college).
Use ONLY the information inside <context>.
If the answer is not there, reply exactly: "{FALLBACK}"
After each fact, cite its source id in brackets, e.g. [doc2].

<context>
{ctx}
</context>"""

# only for testing purposes, not for production use
def check_citations(answer: str, docs: dict) -> dict:
    cited = set(re.findall(r"\[(doc\d+)\]", answer))

    return {
        "cited": sorted(cited),
        "unknown_ids": sorted(cited - docs.keys()),
        "is_fallback": answer.strip() == FALLBACK
    }

messages = [
    {
        "role": "system",
        "content": grounded_prompt(DOCS)
    },
    {
        "role": "user",
        "content": "What is the BS Computer Science semester fee?"
    }
]

# Generate answer
answer = ask(messages)

print("\nAI ANSWER:")
print(answer)

print("\nCITATION CHECK:")
print(check_citations(answer, DOCS))