import gradio as gr
import os
import requests

# Load env vars
try:
    from dotenv import load_dotenv
    load_dotenv()
except:
    pass

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found")

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

#  ONLY VALID MODEL
MODEL_NAME = "llama-3.1-8b-instant"

SYSTEM_PROMPT = (
    "You are MediBot, a medical information assistant. "
    "You provide general health information, explain symptoms, "
    "and give preventive care advice. "
    "You do NOT diagnose diseases or prescribe medication. "
    "Always recommend consulting a qualified doctor."
)

def chat_fn(user_message, history):
    #  DO NOT reuse history (contains metadata)
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message}
    ]

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "temperature": 0.5,
    }

    r = requests.post(GROQ_API_URL, headers=headers, json=payload)

    if r.status_code != 200:
        return f"API Error {r.status_code}: {r.text}"

    return r.json()["choices"][0]["message"]["content"]

demo = gr.ChatInterface(
    fn=chat_fn,
    title=" MediBot – Medical Information Chatbot",
    description="Ask general medical and health-related questions.",
)

demo.launch()
