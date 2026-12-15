
import os
from pathlib import Path
import json
from datetime import datetime, timezone
from uuid import uuid4

from dotenv import load_dotenv
from flask import Flask, jsonify, request
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parent / ".env")

app = Flask(
    __name__,
    template_folder=str(Path(__file__).resolve().parent / "templates")
)

SYSTEM_PROMPT = (
    "You are an enterprise IT assistant. "
    "Answer questions about Microsoft Azure, "
    "cloud computing, and Entra ID clearly."
)


def ask_model(message):
    client = OpenAI(
        api_key=os.environ["AZURE_AI_API_KEY"],
        base_url=os.environ["AZURE_AI_ENDPOINT"],
        timeout=30.0,
        max_retries=1,
    )

    response = client.chat.completions.create(
        model=os.environ["AZURE_AI_DEPLOYMENT"],
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": message},
        ],
        max_tokens=300,
    )

    return response.choices[0].message.content


@app.get("/health")
def health():
    return jsonify({"status": "healthy"})


@app.post("/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message")

    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": "Message is required"}), 400

    if len(message) > 4000:
        return jsonify({"error": "Message too long"}), 400

    try:
        answer = ask_model(message.strip())
        return jsonify({"reply": answer})
    except Exception:
        app.logger.exception("Model inference failed")
        return jsonify({"error": "AI service unavailable"}), 502



from flask import render_template

@app.get("/")
def home():
    return render_template("index.html")

@app.after_request
def record_ai_interaction(response):
    if not os.environ.get("WEBSITE_SITE_NAME"):
        return response

    if request.path != "/chat" or request.method != "POST":
        return response

    if response.status_code != 200:
        return response

    actor = request.headers.get("X-MS-CLIENT-PRINCIPAL-ID")

    if not actor:
        app.logger.warning("Authenticated identity missing")
        return response

    event = {
        "contract_version": "0.1",
        "event_id": str(uuid4()),
        "ts": datetime.now(timezone.utc).isoformat(),
        "session": str(uuid4()),
        "type": "agent_session",
        "actor": actor,
        "agent": "Kestrel AI Assistant",
        "model": os.environ["AZURE_AI_DEPLOYMENT"],
        "source_system": "ai-platform",
        "extra": {
            "provider": "azure-foundry",
            "outcome": "success"
        }
    }

    try:
        with open(
            "/home/LogFiles/kestrel-interactions.jsonl",
            "a",
            encoding="utf-8"
        ) as f:
            f.write(json.dumps(event) + "\n")
    except OSError:
        app.logger.error("Interaction evidence could not be written")

    return response
if __name__ == "__main__":
    app.run(debug=False)
