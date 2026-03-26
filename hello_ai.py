# ============================================================
#  hello_ai.py — Your first AI script
#  This is the starting point of your entire AI journey.
#  Run this first to confirm your setup works.
# ============================================================

from ai_helper import ask_ai

print("=" * 50)
print("  Lesson 2 — Hello AI")
print("  Your first API call. You are now a builder.")
print("=" * 50)
print()

response = ask_ai(
    prompt="I am a BTech CSE AI student from Andhra Pradesh, India. "
           "I just wrote my first AI script. "
           "Say something genuinely encouraging in exactly 3 lines.",
    system="You are a supportive mentor for engineering students in India. "
           "Be warm, direct, and specific."
)

print("AI says:")
print(response)
print()
print("✓ Setup working. You are ready to build.")
