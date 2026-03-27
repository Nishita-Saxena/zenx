import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def call_llm(prompt: str, model: str = "llama3.2") -> str:
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        }
    )

    if response.status_code != 200:
        raise Exception(f"LLM Error: {response.text}")

    return response.json()["response"]