# ============================================================
#  chatbot.py — AI chatbot with memory
#  The chatbot remembers everything you said earlier
#  in the conversation — just like ChatGPT.
# ============================================================

import sys
sys.path.append('..')
from ai_helper import ask_ai_conversation

SYSTEM_PROMPT = """You are a smart study assistant for a BTech CSE AI student 
in Andhra Pradesh, India. You explain complex AI and coding concepts simply, 
using real-life Indian examples. You are encouraging and honest."""

def run_chatbot():
    print("=" * 50)
    print("  Your Personal AI Study Chatbot")
    print("  Type 'quit' to exit | Type 'clear' to reset memory")
    print("=" * 50)
    print()

    conversation_history = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "quit":
            print("Bye! Keep building. 🚀")
            break

        if user_input.lower() == "clear":
            conversation_history = [{"role": "system", "content": SYSTEM_PROMPT}]
            print("Memory cleared. Fresh start.\n")
            continue

        if not user_input:
            continue

        # Add to memory
        conversation_history.append({"role": "user", "content": user_input})

        # AI sees full history — this is how memory works
        print("\nAI: ", end="", flush=True)
        response = ask_ai_conversation(conversation_history)
        print(response)

        # Store AI reply in memory too
        conversation_history.append({"role": "assistant", "content": response})

        turns = len([m for m in conversation_history if m["role"] == "user"])
        print(f"\n  [{turns} message(s) in memory]\n")

if __name__ == "__main__":
    run_chatbot()
