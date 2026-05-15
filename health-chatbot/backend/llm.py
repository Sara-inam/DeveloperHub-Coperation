import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def get_llm_response(user_input):

    prompt = f"""
    You are a helpful medical assistant.

    Rules:
    - No dangerous medical advice
    - No medicine dosage
    - Always suggest doctor if serious
    - Simple, friendly answers

    User: {user_input}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",   # YOUR WORKING MODEL
        contents=prompt
    )

    return response.text