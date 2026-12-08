from sklearn.feature extraction.text import Tf
from sklearn.linear model import logisticRegression


# 2. Select our downloaded model
model = "llama3.2"

# One shot plompt
messages = [
    {"role": "system", "content": "Classify support tickets. Reply with JSON only."},
    # example 1
    {"role": "user",      "content": "My parcel hasn't arrived after 10 days."},
    {"role": "assistant", "content": '{"category": "delivery", "urgency": "high"}'},
    # example 2
    {"role": "user",      "content": "Can I change the colour of my order?"},
    {"role": "assistant", "content": '{"category": "order_change", "urgency": "low"}'},
    # example 3
    {"role": "user",      "content": "I was charged twice for one book!"},
    {"role": "assistant", "content": '{"category": "billing", "urgency": "high"}'},
    {"role": "user", "content": "I need help now"}
]

messages2=[
    {
        "role": "user",
        "content": "Explain Artificial Intelligence in simple words."
    }
]

# 3. Send a question to the model
response = client.chat.completions.create(
    model=model,
    messages= messages
)



messages2=[
        {
            "role": "user",
            "content": "Explain Artificial Intelligence in simple words."
        }
    ]


# One shot plompt
# messages = [
#     {"role": "system", "content": "Classify support tickets. Reply with JSON only."},
    
#     # example 1
#     {"role": "user",      "content": "My parcel hasn't arrived after 10 days."},
#     {"role": "assistant", "content": '{"category": "delivery", "urgency": "high"}'},
    
#     # example 2
#     {"role": "user",      "content": "Can I change the colour of my order?"},
#     {"role": "assistant", "content": '{"category": "order_change", "urgency": "low"}'},
    
#     # example 3
#     {"role": "user",      "content": "I was charged twice for one book!"},
#     {"role": "assistant", "content": '{"category": "billing", "urgency": "high"}'},
    
#     # example 4 (Return / Refund)
#     {"role": "user",      "content": "The jacket doesn't fit, how do I send it back?"},
#     {"role": "assistant", "content": '{"category": "returns", "urgency": "medium"}'},
    
#     # example 5 (Technical / Account)
#     {"role": "user",      "content": "I can't log into my account, reset link isn't working."},
#     {"role": "assistant", "content": '{"category": "account_tech", "urgency": "high"}'},
    
#     # example 6 (General Inquiry)
#     {"role": "user",      "content": "Do you guys ship internationally to Canada?"},
#     {"role": "assistant", "content": '{"category": "general_inquiry", "urgency": "low"}'},
    
#     # example 7 (Vague / Urgent)
#     {"role": "user",      "content": "I need help now"},
#     {"role": "assistant", "content": '{"category": "general_support", "urgency": "high"}'},

#     # --- NAYA USER QUERY (Isay model classify karega) ---
#     {"role": "user",      "content": "My promo code didn't apply at checkout and I already paid."}
# ]    