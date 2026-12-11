from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key not found. Check your .env file.")

client = genai.Client(api_key=api_key)

print("Healthcare Chatbot (type exit to quit)")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        break

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"""
            You are a healthcare assistant.
            Do NOT diagnose or prescribe medicine.
            Suggest general advice and possible conditions.
            Always recommend consulting a doctor.

            User: {user}
            """
        )

        print("Bot:", response.text)

    except Exception as e:
        print("Error:", e)











