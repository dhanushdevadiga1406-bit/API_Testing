# file name: groq_test.py

from groq import Groq
from dotenv import load_dotenv
import os

# Load variables from .env file
load_dotenv()

# Get API key from .env
API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=API_KEY)

print("=== Groq AI Terminal Chat ===")
print("Type 'exit' to quit\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": user_input}
            ],
            temperature=0.7,
            max_tokens=1024
        )

        answer = response.choices[0].message.content

        print("\nGroq:", answer)
        print()

    except Exception as e:
        print("Error:", e)