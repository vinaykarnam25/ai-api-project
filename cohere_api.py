# Cohere API Integration
import os
import cohere
from dotenv import load_dotenv

load_dotenv()

co = cohere.Client(os.getenv("COHERE_API_KEY"))

try:
    user_input = input("Enter your prompt: ")

    response = co.generate(
        model='command',
        prompt=user_input,
        max_tokens=100
    )

    print("\nResponse:")
    print(response.generations[0].text)

except Exception as e:
    print("Error:", e)