import requests


def ask_ai(prompt):

    url = url = "http://127.0.0.1:11434/api/generate"

    data = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False,
        "options": {
            "num_predict": 120
        }
    }

    try:
        response = requests.post(url, json=data, timeout=180)
        response.raise_for_status()

        result = response.json()

        return result.get("response", "No response from AI")

    except requests.exceptions.RequestException:
        return "AI service is currently unavailable."