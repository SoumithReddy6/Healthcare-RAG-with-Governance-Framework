#!/usr/bin/env python3
"""Mask PII in an input string."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from healthcare_rag_governance.pii import mask_pii


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text")
    return parser.parse_args()


def main() -> None:
    result = mask_pii(parse_args().text)
    print(result.text)


if __name__ == "__main__":
    main()
