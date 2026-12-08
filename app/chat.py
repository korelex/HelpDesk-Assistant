"""Sample only: a tiny chat helper that still uses retired models."""
from anthropic import Anthropic
from openai import OpenAI

openai_client = OpenAI()
anthropic_client = Anthropic()


def ask_openai(question: str) -> str:
    reply = openai_client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": question}],
    )
    return reply.choices[0].message.content


def ask_claude(question: str) -> str:
    reply = anthropic_client.messages.create(
        model="claude-3-opus-20240229",
        max_tokens=512,
        messages=[{"role": "user", "content": question}],
    )
    return reply.content[0].text
