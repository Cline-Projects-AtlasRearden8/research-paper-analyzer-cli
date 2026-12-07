"""Pytest tests for Research Paper Analyzer CLI."""

import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

# Ensure the package is importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def _mock_query_ollama(model: str, prompt: str, stream: bool = False) -> str:
    """Mock Ollama query - returns predictable output based on prompt content."""
    # Check for extract_key_contribution prompt first (has "Key contribution sentence:" at end)
    if "Key contribution sentence:" in prompt:
        return "The key contribution of this paper is a new method for graph neural networks."
    # Check for generate_outline prompt (has "YAML outline:" at end)
    if "YAML outline:" in prompt:
        return "title: New GNN Method\nobjective: Improve graph classification\nmethod: Message passing with attention\nkey result: SOTA on TUDatasets\ncontribution: New GNN method\ntakeaway: Local-first GNN analysis"
    # Check for extract_methodology prompt
    if "Methodology summary:" in prompt:
        return "The methodology uses message passing on graph structures with PyTorch Geometric."
    # Check for extract_findings prompt
    if "Key findings:" in prompt:
        return "The key findings are that the new method achieves state-of-the-art results on benchmark datasets."
    # Check for identify_gaps prompt (has gap JSON)
    if '"statement"' in prompt:
        return '[{"statement": "No paper compares GNN methods on homogeneous graphs", "research_question": "How do GNNs perform on homogeneous vs heterogeneous graphs", "importance": "High"}]'
    # Check for suggest_related prompt (has "related_directions")
    if '"related_directions"' in prompt:
        return '{"related_directions": ["Applying GNNs to drug discovery"], "citation_suggestions": ["Zhang et al. (2023)"]}'
    return "Mock output for: " + prompt[:50]


from research_paper_analyzer.cli import main
from research_paper_analyzer.extractor import extract_key_contribution, extract_methodology, extract_findings
from research_paper_analyzer.summary import generate_outline
from research_paper_analyzer.gap_identifier import identify_gaps
from research_paper_analyzer.related_work import suggest_related


def test_imports():
    """Verify all modules import correctly."""
    assert callable(extract_key_contribution)
    assert callable(extract_methodology)
    assert callable(extract_findings)
    assert callable(generate_outline)
    assert callable(identify_gaps)
    assert callable(suggest_related)


def test_extractor_with_mock():
    """Test that extractor functions can query Ollama (with mock)."""
    with patch(
        "research_paper_analyzer.extractor._query_ollama", side_effect=_mock_query_ollama
    ):
        result = extract_key_contribution(
            "Test paper: we propose a new method for graph neural networks.", model="qwen3.5:4b"
        )
    assert isinstance(result, str)
    assert len(result) > 0
    assert "contribution" in result.lower() or "graph neural networks" in result


def test_generate_outline_basic():
    """Test outline generation with minimal inputs (with mock)."""
    with patch(
        "research_paper_analyzer.summary._query_ollama", side_effect=_mock_query_ollama
    ):
        outline = generate_outline(
            contribution="New GNN method",
            methodology="Message passing on graph structures",
            findings="Achieves state-of-the-art on benchmark datasets",
            model="qwen3.5:4b",
        )
    assert isinstance(outline, dict)
    assert len(outline) > 0


def test_identify_gaps_minimal():
    """Test gap identification with two papers (with mock)."""
    with patch(
        "research_paper_analyzer.gap_identifier._query_ollama", side_effect=_mock_query_ollama
    ):
        texts = [
            "Paper A proposes using CNNs for image classification.",
            "Paper B proposes using RNNs for text classification.",
        ]
        result = identify_gaps(texts, model="qwen3.5:4b")
    assert "gaps" in result
    assert isinstance(result["gaps"], list)


def test_suggest_related_minimal():
    """Test related work suggestion (with mock)."""
    with patch(
        "research_paper_analyzer.related_work._query_ollama", side_effect=_mock_query_ollama
    ):
        contributions = ["New GNN method", "Improved attention mechanism"]
        result = suggest_related(contributions, model="qwen3.5:4b")
    assert isinstance(result, dict)
    assert "related_directions" in result or "citation_suggestions" in result