"""Extractor module: sends prompts to Ollama REST API and parses responses."""

import json
import requests
from typing import Any, Dict, Optional


OLLAMA_API = "http://localhost:11434/api/generate"


def _query_ollama(model: str, prompt: str, stream: bool = False) -> str:
    """Send a prompt to Ollama and return the generated text."""
    payload = {"model": model, "prompt": prompt, "stream": stream}
    resp = requests.post(OLLAMA_API, json=payload, timeout=120)
    resp.raise_for_status()
    # Ollama streaming: collect all chunks into one response
    full_text = ""
    for line in resp.iter_lines():
        if line:
            try:
                chunk = json.loads(line)
                if "response" in chunk:
                    full_text += chunk["response"]
                if chunk.get("done", False):
                    break
            except json.JSONDecodeError:
                continue
    return full_text.strip()


def extract_key_contribution(text: str, model: str = "qwen3.5:4b") -> str:
    """Extract the key contribution from a research paper."""
    prompt = f"""You are an expert research analyst. Read the following research paper and extract exactly ONE concise sentence (max 30 words) that states the key contribution/novelty of this work. Output only the sentence, no surrounding text.

Paper text:
---BEGIN PAPER---
{text}
---END PAPER---

Key contribution sentence:"""
    return _query_ollama(model, prompt)


def extract_methodology(text: str, model: str = "qwen3.5:4b") -> str:
    """Extract the methodology from a research paper."""
    prompt = f"""You are an expert research analyst. Read the following research paper and extract the methodology section. Summarize in 2-3 sentences the methods, datasets, and experimental setup used. If no explicit methodology section exists, describe how the research was conducted in 2-3 sentences.

Paper text:
---BEGIN PAPER---
{text}
---END PAPER---

Methodology summary:"""
    return _query_ollama(model, prompt)


def extract_findings(text: str, model: str = "qwen3.5:4b") -> str:
    """Extract the findings/results from a research paper."""
    prompt = f"""You are an expert research analyst. Read the following research paper and extract the key findings/results. Summarize in 2-3 sentences the main results, their significance, and any conclusions drawn. If the paper is theoretical, describe the key theoretical insights.

Paper text:
---BEGIN PAPER---
{text}
---END PAPER---

Key findings:"""
    return _query_ollama(model, prompt)