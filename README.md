# 🤖 My AI Journey — Lesson 2 Project

> BTech CSE AI Student from Andhra Pradesh  
> Building in public · Targeting Google, OpenAI, Anthropic, Meta  

---

## What this project is

This is my first real AI development setup. Built during Lesson 2 of my self-learning AI engineering curriculum.

**Tools used:**
- Python 3.11
- Groq API (free — Llama 3.3 70B)
- LangChain (for Lesson 3 RAG)
- ChromaDB (vector database)

---

## Project structure

```
lesson2-ai-starter/
│
├── ai_helper.py          # Universal AI connector — works with Groq, Gemini, Ollama
├── hello_ai.py           # First AI script — confirms setup works
├── requirements.txt      # All dependencies
├── .env.example          # Template for API keys (rename to .env)
│
└── projects/
    ├── chatbot.py           # AI chatbot WITH memory (no external DB)
    ├── content_generator.py # LinkedIn + Twitter + Instagram from one topic
    └── study_helper.py      # Feynman-style AI tutor for BTech subjects
```

---

## How to run

**1. Clone and install**
```bash
git clone https://github.com/YOURUSERNAME/ai-journey
cd lesson2-ai-starter
pip install -r requirements.txt
```

**2. Set up your API key**
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your Groq key (free at console.groq.com)
```

**3. Run any project**
```bash
# Test your setup
python hello_ai.py

# Start the chatbot (has memory!)
python projects/chatbot.py

# Generate LinkedIn content from your day
python projects/content_generator.py

# Get help with any BTech subject
python projects/study_helper.py
```

---

## What I learned

- How AI APIs work (request → response over the internet)
- What tokens are and why they matter
- How to store API keys safely using .env files
- How conversation memory works in chatbots (just a list of messages!)
- How to structure a Python project properly

---

## Next: Lesson 3

Building a **RAG system** — upload any PDF and ask questions about it using AI.  
This is the most in-demand AI engineering skill in 2025.

---

*Day 2 of building in public. Follow my journey on LinkedIn.*
