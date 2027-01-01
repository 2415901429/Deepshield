import os
import json
from urllib.request import Request, urlopen


def explain(url, verdict, score, flags):
    # Safe links get an instant answer, without using the AI
    if verdict == "Safe":
        return ("No major warning signs were found. "
                "Still, check the address before entering a password or payment details.")

    body = json.dumps({
        "model": "llama3.2:1b",
        "prompt": f"A link was marked {verdict}. Warnings: {flags}. "
                  "In 2 short simple sentences, say what the user should do.",
        "stream": False,
        "keep_alive": "30m",              # keeps the model loaded
        "options": {"num_predict": 60},   # keeps the answer short
    }).encode()

    try:
        request = Request(os.getenv("OLLAMA_URL", "http://127.0.0.1:11434") + "/api/generate", data=body,
                          headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=45) as response:
            return json.load(response)["response"]
    except Exception as error:
        print("AI error:", error)
        return "Do not enter passwords or payment details until you have verified this link."
        