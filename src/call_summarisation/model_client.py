import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = "~openai/gpt-latest"
MAX_TOKENS = 1000
TEMPERATURE = 0.2


def get_openai_client():
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY environment variable is not set")

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )


def ask_model(prompt, model=MODEL):
    client = get_openai_client()
    response = client.chat.completions.create(
        model=model,
        max_tokens=MAX_TOKENS,
        temperature=TEMPERATURE,
        messages=[
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )
    return response.choices[0].message.content
