# ============================================================
#  content_generator.py — AI content factory
#  One topic → LinkedIn post + Twitter thread + Instagram caption
#  This is Vaibhav Sisinty's exact workflow — automated.
# ============================================================

import sys
sys.path.append('..')
from ai_helper import ask_ai

MY_VOICE = """
Write like a warm BTech CSE AI student from Andhra Pradesh, India.
Short punchy sentences. First person. Conversational.
Bring friends or family into the story when possible.
Explain hard things with everyday Indian life examples.
End with a question that makes people want to comment.
Max 3 hashtags. Sound like a real person, not a LinkedIn influencer.
"""

def generate_linkedin(topic):
    return ask_ai(
        prompt=f"Topic: {topic}. Write a LinkedIn post.",
        system=f"{MY_VOICE} Format: Hook (1 punchy line) → Story (3 short paragraphs) → 2 bullet lessons → Closing question. Max 200 words."
    )

def generate_twitter(linkedin_post):
    return ask_ai(
        prompt=f"Turn this LinkedIn post into a 5-tweet thread:\n\n{linkedin_post}",
        system="Each tweet max 280 characters. Number them 1/5, 2/5 etc. Tweet 1 = hook. Tweet 5 = call to action."
    )

def generate_instagram(linkedin_post):
    return ask_ai(
        prompt=f"Turn this into an Instagram caption:\n\n{linkedin_post}",
        system="Keep under 100 words. Casual and warm tone. End with 5 relevant hashtags."
    )

def main():
    print("=" * 50)
    print("  AI Content Generator — Your Personal Vaibhav Bot")
    print("=" * 50)

    topic = input("\nWhat did you learn or build today?\n> ").strip()
    if not topic:
        topic = "I just set up my Python and AI development environment for the first time"

    print("\nGenerating your content...\n")

    linkedin = generate_linkedin(topic)
    twitter  = generate_twitter(linkedin)
    instagram = generate_instagram(linkedin)

    print("=" * 50)
    print("LINKEDIN POST — Post this tonight")
    print("=" * 50)
    print(linkedin)

    print("\n" + "=" * 50)
    print("TWITTER / X THREAD")
    print("=" * 50)
    print(twitter)

    print("\n" + "=" * 50)
    print("INSTAGRAM CAPTION")
    print("=" * 50)
    print(instagram)

    print("\n✓ Done. Copy. Post. Sleep. Repeat.")

if __name__ == "__main__":
    main()
