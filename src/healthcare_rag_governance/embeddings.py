"""Embedding adapters for local smoke tests and production APIs."""

from __future__ import annotations

import hashlib
import math
import os
import re
from typing import Protocol


TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z0-9_'-]+")


class Embedder(Protocol):
    dimensions: int

    def embed(self, text: str) -> list[float]:
        ...


class LocalBiomedicalEmbedder:
    """Deterministic biomedical-ish sparse hashing embedder for local tests."""

    def __init__(self, dimensions: int = 384) -> None:
        self.dimensions = dimensions

    def embed(self, text: str) -> list[float]:
        vector = [0.0] * self.dimensions
        for token in TOKEN_RE.findall(text.lower()):
            digest = hashlib.blake2b(token.encode("utf-8"), digest_size=8).digest()
            index = int.from_bytes(digest, "big") % self.dimensions
            vector[index] += self._weight(token)
        norm = math.sqrt(sum(value * value for value in vector)) or 1.0
        return [value / norm for value in vector]

    @staticmethod
    def _weight(token: str) -> float:
        biomedical_terms = {
            "bleeding", "renal", "diabetes", "hypoglycemia", "atrial", "fibrillation",
            "clinical", "trial", "coding", "phi", "bias", "heart", "failure",
        }
        return 2.0 if token in biomedical_terms else 1.0


class OpenAIEmbedder:
    def __init__(self, model: str = "text-embedding-3-large") -> None:
        if not os.getenv("OPENAI_API_KEY"):
            raise RuntimeError("OPENAI_API_KEY is required for OpenAI embeddings")
        from openai import OpenAI

        self.client = OpenAI()
        self.model = model
        self.dimensions = 3072

    def embed(self, text: str) -> list[float]:
        response = self.client.embeddings.create(model=self.model, input=text)
        return list(response.data[0].embedding)


def build_embedder(provider: str = "local", dimensions: int = 384, openai_model: str = "text-embedding-3-large") -> Embedder:
    if provider == "openai":
        return OpenAIEmbedder(openai_model)
    return LocalBiomedicalEmbedder(dimensions=dimensions)
