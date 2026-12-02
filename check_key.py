import os
from dotenv import load_dotenv

load_dotenv(override=True)

key = os.getenv("GEMINI_API_KEY", "")

print("Gemini key loaded:", bool(key))
print("Key length:", len(key))
print("Key has spaces:", key != key.strip())