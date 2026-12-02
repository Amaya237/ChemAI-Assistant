
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key is missing")

client = genai.Client(api_key=api_key)

def get_response(messages):

    history = [
        types.Content(
            role="user" if msg["role"] == "user" else "model",
            parts=[types.Part.from_text(text=msg["content"])]
        )
        for msg in messages
    ]

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=history,
        config=types.GenerateContentConfig(
            system_instruction="""
                    You are ChemAI, a molecular chemistry assistant.

                    Answer questions about chemistry, molecular structures,
                    solubility and molecular properties.

                    Explain concepts using simple English.

                    When machine learning prediction results are provided,
                    explain the results without changing their values.

                    Distinguish predicted values from experimentally
                    measured values.

                    Explain prediction limitations and uncertainty.

                    Do not invent scientific information.
                    If you are unsure, acknowledge it.
                    """,
            temperature=0.3
        )
    )

    return response.text
