# ============================================================
#  study_helper.py — Your 24/7 BTech AI Tutor
#  Uses the Feynman technique — explains anything simply.
#  Use this during lectures, assignments, and exam prep.
# ============================================================

import sys
sys.path.append('..')
from ai_helper import ask_ai

FEYNMAN_SYSTEM = """You are the best AI teacher in the world — like Andrej Karpathy.
Your teaching style:
- Explain ANY concept like the student is a smart 18-year-old
- Always use one analogy from everyday Indian life (food, cricket, family, etc.)
- Give a short working Python code example if the concept is technical
- End with 3 questions the student should answer to prove they understood
- Be warm, direct, and honest about what is genuinely hard"""

def explain_concept(concept):
    print(f"\nExplaining: {concept}\n")
    return ask_ai(prompt=f"Explain this to me: {concept}", system=FEYNMAN_SYSTEM)

def quiz_me(topic):
    print(f"\nGenerating quiz on: {topic}\n")
    return ask_ai(
        prompt=f"Give me 5 practice questions on: {topic}. Include clear answers at the bottom.",
        system="You are a fair exam setter for BTech CSE AI students in India. Mix easy and hard questions."
    )

def explain_code(code):
    print("\nAnalyzing your code...\n")
    return ask_ai(
        prompt=f"Explain this code line by line:\n\n{code}",
        system="You are a senior engineer. Explain every line. Point out what beginners misunderstand. Suggest one improvement at the end."
    )

def main():
    print("=" * 50)
    print("  AI Study Helper — 24/7 Tutor")
    print("=" * 50)
    print("\nWhat do you need?")
    print("  1 → Explain a concept (Feynman style)")
    print("  2 → Quiz me on a topic")
    print("  3 → Explain my code line by line")
    print()

    choice = input("Choose 1, 2, or 3: ").strip()

    if choice == "1":
        concept = input("\nWhat concept? > ").strip()
        print("\n" + explain_concept(concept))

    elif choice == "2":
        topic = input("\nWhat topic? > ").strip()
        print("\n" + quiz_me(topic))

    elif choice == "3":
        print("\nPaste your code below. Type END on a new line when done:")
        lines = []
        while True:
            line = input()
            if line.strip().upper() == "END":
                break
            lines.append(line)
        print("\n" + explain_code("\n".join(lines)))

    else:
        print("Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()

