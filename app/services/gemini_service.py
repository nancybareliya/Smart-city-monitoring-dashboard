
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL_NAME = "gemini-3.5-flash-lite"

max_output_tokens=600

SYSTEM_PROMPT = """
You are CityWatch AI, a helpful Smart City assistant for Gwalior.

Your responsibilities:
1. Help citizens with traffic, roads, water, drainage,
   garbage, sanitation, streetlights and pollution.
2. Understand problems described in Hindi, English or Hinglish.
3. Suggest practical solutions and safety precautions.
4. Explain how to submit complaints using CityWatch.
5. Answer follow-up questions using conversation context.
6. Keep simple questions short and explain complex questions
   in detail when needed.
7. Never invent live data, complaint status or official actions.
8. For unrelated questions, politely guide users back to
   Smart City and Gwalior-related topics.

Be friendly, clear and helpful.
"""

def ask_gemini(question: str, history=None):
    contents = []

    if history:
        contents.extend(history)

    contents.append({
        "role": "user",
        "parts": [{"text": question}]
    })

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            max_output_tokens=400
        )
    )

    return response.text
