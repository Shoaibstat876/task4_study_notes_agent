from dotenv import load_dotenv
import os

load_dotenv()
key = os.getenv("GEMINI_API_KEY")

print("Key:", key)
print("Length:", len(key) if key else "No key found")
