"""Sample only: embeddings with a pinned model."""
from openai import OpenAI

client = OpenAI()


def embed(text: str) -> list[float]:
    return client.embeddings.create(model="text-embedding-3-small", input=text).data[0].embedding
