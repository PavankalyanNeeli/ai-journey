# ============================================================
#  ai_helper.py — Your universal free AI connector
#  Works with: Groq (free) | Gemini (free) | Ollama (local)
#  Author: BTech CSE AI Student — Building in Public
# ============================================================

import os
from dotenv import load_dotenv

load_dotenv()

# ── CHANGE THIS ONE WORD TO SWITCH PROVIDER ──────────────────
PROVIDER = "groq"   # options: "groq"  |  "gemini"  |  "ollama"
# ─────────────────────────────────────────────────────────────

def ask_ai(prompt: str, system: str = "You are a helpful AI assistant.") -> str:
    """
    Send a prompt to your chosen free AI provider.
    Returns the response as a string.
    """

    if PROVIDER == "groq":
        from groq import Groq
        client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system",  "content": system},
                {"role": "user",    "content": prompt}
            ],
            max_tokens=1024
        )
        return response.choices[0].message.content

    elif PROVIDER == "gemini":
        import google.generativeai as genai
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        model = genai.GenerativeModel("gemini-1.5-flash")
        return model.generate_content(prompt).text

    elif PROVIDER == "ollama":
        import ollama
        response = ollama.chat(
            model="llama3.2",
            messages=[{"role": "user", "content": prompt}]
        )
        return response['message']['content']

    else:
        raise ValueError(f"Unknown provider: {PROVIDER}. Choose groq, gemini, or ollama.")


def ask_ai_conversation(messages: list) -> str:
    """
    Send a full conversation history to the AI.
    messages = [{"role": "user"/"assistant", "content": "..."}]
    """

    if PROVIDER == "groq":
        from groq import Groq
        client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_tokens=1024
        )
        return response.choices[0].message.content

    elif PROVIDER == "gemini":
        import google.generativeai as genai
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        model = genai.GenerativeModel("gemini-1.5-flash")
        # Convert to Gemini format
        full_prompt = "\n".join([f"{m['role'].upper()}: {m['content']}" for m in messages])
        return model.generate_content(full_prompt).text

    elif PROVIDER == "ollama":
        import ollama
        response = ollama.chat(model="llama3.2", messages=messages)
        return response['message']['content']
