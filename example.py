import os
from dotenv import load_dotenv
from groq import Groq

# ✅ Load .env variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise Exception("❌ GROQ_API_KEY not found in .env file")

# ✅ Create client
client = Groq(api_key=api_key)

# ✅ Function that calls Groq
def call_groq(prompt: str):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # ✅ working model
        messages=[
            {"role": "system", "content": "You are a nutrition and diet expert."},
            {"role": "user", "content": prompt}
        ]
    )

    # ✅ NEW correct way to access response
    return response.choices[0].message.content

# ✅ Test the function
if __name__ == "__main__":
    print("Testing Groq AI...\n")
    reply = call_groq("Say: NutriAI backend is working with Groq!")
    print("✅ AI Response:\n", reply)
