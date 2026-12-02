
import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing. Check your .env file.")

client = genai.Client(api_key=api_key)


def generate_home_plan(room_name, requirements):

    prompt = f"""
    You are Home Organize AI.

    Generate a personalized home organization plan.

    Room: {room_name}
    Requirements: {requirements}

    Include:
    1. Organization ideas
    2. Storage suggestions
    3. Cleaning tips
    4. Step-by-step action plan
    5. Budget-friendly suggestions

    Use simple language and clear headings.
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as error:
        print("FULL ERROR:", repr(error))
        return f"AI generation error: {error}"
