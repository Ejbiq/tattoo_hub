import json

import requests
from django.conf import settings

SYSTEM_PROMPT = (
    "You are an assistant in a tattoo equipment app. "
    "Every question is about tattooing or permanent makeup. "
    "Use this context to answer"
    "Answer in simple, correct Polish. If you are not sure, say so."
)


def ask_model(prompt, schema):
    """Send a prompt to Ollama and return the answer as a dictionary."""
    response = requests.post(
        f"{settings.OLLAMA_URL}/api/chat",
        json={
            "model": settings.OLLAMA_MODEL,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
            "format": schema,  # Force a JSON answer with this structure
            "stream": False,
            "think": False,
        },
        timeout=300,
    )
    if not response.ok:
        print(response.text)  # Show the reason sent by Ollama
    response.raise_for_status()
    return json.loads(response.json()["message"]["content"])
