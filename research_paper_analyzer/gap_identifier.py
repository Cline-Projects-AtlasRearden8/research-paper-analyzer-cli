"""Gap identifier: compares multiple papers to identify research gaps."""

from typing import Any, Dict, List, Optional

from .extractor import _query_ollama


def identify_gaps(paper_texts: List[str], model: str = "qwen3.5:4b") -> Dict[str, Any]:
    """Identify research gaps by comparing contributions across multiple papers.
    
    Returns a dict with 'gaps' (list of identified gaps) and 'suggested_questions' (research questions)."""
    combined = "\n\n---\n\n".join(paper_texts)
    prompt = f"""You are an expert research analyst. Compare the following {len(paper_texts)} research papers and identify intellectual gaps - areas where no paper adequately addresses a question, or where findings are contradictory/unresolved, or where methodology could be improved/applied to new domains.

For each gap, provide:
1. A concise gap statement (15-word max)
2. A suggested research question to fill the gap
3. Why this gap matters

Paper texts:\n{combined}\n

Output as valid JSON with keys: gaps (array of objects with 'statement', 'research_question', 'importance')."""
    raw = _query_ollama(model, prompt)
    # Try to parse JSON from the response
    try:
        # Strip any surrounding text to find JSON array
        start = raw.index('[')
        end = raw.rindex(']') + 1
        gaps_data = json.loads(raw[start:end])
    except (ValueError, IndexError):
        gaps_data = []
    return {"gaps": gaps_data, "raw_output": raw}
