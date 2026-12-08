import dotenv import load_dotenv
import os
from openai import OpenAI, RateLimitError

try:

    # Send request
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": "Explain Artificial Intelligence in simple words."
            }
        ]
    )

    # Display response
    print(response.choices[0].message.content)

except RateLimitError:
    print("API credits exhausted or request rate limit reached.")
    print("Please check your OpenAI API billing.")

except AuthenticationError:
    print("Invalid API key. Please check your .env file.")

except APIConnectionError:
    print("Unable to connect to OpenAI. Check your internet connection.")

except Exception as e:
    print("Something went wrong:", e)
