from openai import OpenAI  # Use OpenAI client for Groq/OpenRouter/Gemini
from app.config import settings

# Initialize Groq Client (or OpenRouter)
# Settings should now point to: 
# BASE_URL: https://api.groq.com/openai/v1
# API_KEY: Your Groq Key
client = OpenAI(
    base_url=settings.BASE_URL, 
    api_key=settings.GROQ_KEY
)

# In-memory chat history
chat_history: list[dict] = []

def chat_with_llm(message: str, system_prompt: str) -> str:
    """
    Sends a message to a free LLM and returns the reply.
    """
    # Step 1: Add user message
    chat_history.append({"role": "user", "content": message})

    # Step 2: Call the API (Standard OpenAI format)
    response = client.chat.completions.create(
        model=settings.MODEL_NAME, # e.g., "llama-3.3-70b-versatile"
        messages=[
            {"role": "system", "content": system_prompt},
            *chat_history # Unpacks the list into the messages
        ],
        max_tokens=settings.MAX_TOKEN
    )

    # Step 3: Extract reply
    reply = response.choices[0].message.content

    # Step 4: Save assistant's reply
    chat_history.append({"role": "assistant", "content": reply})

    return reply

def get_history() -> list[dict]:
    return chat_history

def clear_history():
    chat_history.clear()