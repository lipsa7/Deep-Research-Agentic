import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

_groq_client = None


def get_llm_client() -> Groq:
    global _groq_client
    if _groq_client is None:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise RuntimeError("Missing GROQ_API_KEY in .env")
        _groq_client = Groq(api_key=api_key)
    return _groq_client


def call_llm(prompt: str, max_tokens: int = 2000, model: str = "llama-3.1-8b-instant") -> str:
    client = get_llm_client()

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=max_tokens,
    )

    return response.choices[0].message.content