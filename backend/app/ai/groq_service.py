import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise Exception("❌ GROQ_API_KEY missing in .env")

client = Groq(api_key=api_key)

def call_groq(prompt: str):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a diet and nutrition expert."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
