"""Related work module: suggests related papers and research directions."""

import json
from typing import Any, Dict, List, Optional

from .extractor import _query_ollama


def suggest_related(contributions: List[str], model: str = "qwen3.5:4b") -> Dict[str, List[str]]:
    """Suggest related research directions based on extracted contributions.
    
    Returns a dict with 'related_directions' and 'citation_suggestions'."""
    contributions_text = "\n\n".join(f"{i+1}. {c}" for i, c in enumerate(contributions))
    prompt = f"""You are an expert research analyst. Based on the following {len(contributions)} research paper contributions, suggest related research directions and citation suggestions.

Contributions:
{contributions_text}

Output as JSON with two keys:
1. "related_directions": array of 3-5 string phrases describing viable research directions inspired by these contributions
2. "citation_suggestions": array of 3-5 brief citation suggestions (author/year or title) of related work that aligns with these directions
"""
    raw = _query_ollama(model, prompt)
    try:
        start = raw.index('{')
        end = raw.rindex('}') + 1
        data = json.loads(raw[start:end])
    except (ValueError, IndexError):
        data = {"related_directions": [], "citation_suggestions": []}
    return data
