
import requests


OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL_NAME = "llama3.2:1b"


def ask_ai(prompt: str, response_format: str = None):

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    if response_format:
            payload["format"] = response_format

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    return result["response"]
