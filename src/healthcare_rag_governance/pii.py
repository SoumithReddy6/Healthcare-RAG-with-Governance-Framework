"""HIPAA-style PII masking utilities for validation and guardrails."""

from __future__ import annotations

import re
from dataclasses import dataclass


PATTERNS = {
    "EMAIL": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "PHONE": re.compile(r"\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"),
    "DATE": re.compile(r"\b(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{4}-\d{2}-\d{2})\b"),
    "MRN": re.compile(r"\b(?:MRN\s*)?\d{7,10}\b", re.IGNORECASE),
    "ADDRESS": re.compile(r"\b\d{2,5}\s+[A-Z][A-Za-z]+\s+(?:Street|St|Avenue|Ave|Road|Rd|Terrace|Drive|Dr)\b"),
    "NAME": re.compile(r"\b(?:Patient|patient)\s+([A-Z][a-z]+\s+[A-Z][a-z]+)\b"),
}


@dataclass(frozen=True)
class MaskResult:
    text: str
    mask_count: int
    detected_types: list[str]


def mask_pii(text: str) -> MaskResult:
    masked = text
    detected: list[str] = []
    total = 0
    for label, pattern in PATTERNS.items():
        replacement = f"[{label}]"
        masked, count = pattern.subn(replacement, masked)
        if count:
            total += count
            detected.append(label)
    return MaskResult(text=masked, mask_count=total, detected_types=detected)


def contains_unmasked_pii(text: str) -> bool:
    return any(pattern.search(text) for pattern in PATTERNS.values())
