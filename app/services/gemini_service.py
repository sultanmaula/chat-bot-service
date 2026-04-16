from google import genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_chat(prompt: str):
    try:
        response = client.models.generate_content(
            model=os.getenv("GEMINI_MODEL"),
            contents=prompt,
            config={
                "tools": [{"google_search": {}}]  # optional grounding
            }
        )

        text = response.text.strip()
        text = text.replace("```json", "").replace("```", "")

        chats = json.loads(text)

        return normalize_usernames(chats)

    except Exception as e:
        print("ERROR GEMINI:", e)
        return []


def normalize_usernames(chats):
    used = set()

    for chat in chats:
        username = chat.get("username", "").lower().strip()
        username = username.replace(" ", "_")
        username = "".join(c for c in username if c.isalnum() or c == "_")

        if not username:
            username = "user"

        if username in used:
            i = 1
            new_username = f"{username}{i}"
            while new_username in used:
                i += 1
                new_username = f"{username}{i}"
            username = new_username

        used.add(username)
        chat["username"] = username

    return chats