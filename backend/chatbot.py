import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL_NAME = "phi3:mini"

def ask_llm(context, question):

    prompt = f"""
You are a PDF assistant.

Rules:

1. Answer ONLY from context.
2. Never use outside knowledge.
3. Use proper formatting.
4. Every project must be on a separate line.
5. Every skill must be on a separate line.
6. Every certification must be on a separate line.
7. If multiple items exist, use bullet points.
8. Do not merge items together.
9. If answer not found, say:
   Answer not found in document.

Context:
{context}

Question:
{question}

Answer:
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=180
        )

        data = response.json()

        return data.get(
            "response",
            "No response generated."
        )

    except Exception as e:

        return str(e)