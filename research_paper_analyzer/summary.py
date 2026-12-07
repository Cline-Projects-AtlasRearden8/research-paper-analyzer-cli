"""Summary module: generates summary outlines from extracted paper components."""

from typing import Any, Dict, List, Optional

from .extractor import _query_ollama


def generate_outline(
    contribution: str,
    methodology: str,
    findings: str,
    model: str = "qwen3.5:4b",
) -> Dict[str, str]:
    """Generate a structured summary outline from paper components."""
    prompt = f"""You are an expert research analyst. Create a concise summary outline for a research paper based on the extracted components. Output in valid YAML with these exact keys: title, objective, method, key_result, contribution, takeaway. Keep each value to 1-2 sentences.

Contribution: {contribution}
Methodology: {methodology}
Findings: {findings}

YAML outline:"""
    raw = _query_ollama(model, prompt)

    # Parse YAML-like output
    outline: Dict[str, str] = {}
    for line in raw.splitlines():
        line = line.strip()
        if ":" in line and not line.startswith("-"):
            key, _, value = line.partition(":")
            outline[key.strip()] = value.strip()
    return outline
