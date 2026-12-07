"""CLI entry point for Research Paper Analyzer."""

import argparse
import json
import sys
from typing import Any, Dict, List

from .extractor import extract_key_contribution, extract_methodology, extract_findings
from .summary import generate_outline
from .gap_identifier import identify_gaps
from .related_work import suggest_related


def cmd_analyze(args: Any) -> None:
    """Analyze a single paper: extract contribution, methodology, findings."""
    with open(args.paper_path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()

    contribution = extract_key_contribution(text, args.model)
    methodology = extract_methodology(text, args.model)
    findings = extract_findings(text, args.model)

    print(f"\n=== Key Contribution ===\n{contribution}\n")
    print(f"\n=== Methodology ===\n{methodology}\n")
    print(f"\n=== Findings ===\n{findings}\n")


def cmd_multi(args: Any) -> None:
    """Analyze multiple papers and identify research gaps."""
    paper_texts = []
    for path in args.paper_paths:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            paper_texts.append(f.read())

    result = identify_gaps(paper_texts, args.model)

    print(f"\n=== Research Gaps Identified ===")
    for gap in result["gaps"]:
        print(f"- {gap.get('statement', 'N/A')}")
        print(f"  Research question: {gap.get('research_question', 'N/A')}")
        print(f"  Importance: {gap.get('importance', 'N/A')}\n")


def cmd_outline(args: Any) -> None:
    """Generate a summary outline from extracted components."""
    # Read the paper and extract components
    with open(args.paper_path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()

    contribution = extract_key_contribution(text, args.model)
    methodology = extract_methodology(text, args.model)
    findings = extract_findings(text, args.model)

    outline = generate_outline(contribution, methodology, findings, args.model)

    print(f"\n=== Summary Outline ===")
    for key, value in outline.items():
        print(f"{key.capitalize()}: {value}\n")


def cmd_related(args: Any) -> None:
    """Suggest related work based on contributions."""
    # First extract contributions from all papers
    contributions = []
    for path in args.paper_paths:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            text = f.read()
        c = extract_key_contribution(text, args.model)
        contributions.append(c)

    result = suggest_related(contributions, args.model)

    print(f"\n=== Related Research Directions ===")
    for d in result.get("related_directions", []):
        print(f"- {d}")

    print(f"\n=== Citation Suggestions ===")
    for c in result.get("citation_suggestions", []):
        print(f"- {c}")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="research-paper-analyzer",
        description="Analyze research papers using local LLMs (Ollama)",
    )
    parser.add_argument("--model", default="qwen3.5:4b", help="Ollama model to use")

    sub = parser.add_subparsers(dest="command")

    # analyze subcommand
    p_analyze = sub.add_parser("analyze", help="Analyze a single research paper")
    p_analyze.add_argument("paper_path", help="Path to PDF or text file")
    p_analyze.set_defaults(func=cmd_analyze)

    # multi subcommand
    p_multi = sub.add_parser("multi", help="Analyze multiple papers and identify gaps")
    p_multi.add_argument("paper_paths", nargs="+", help="Paths to PDF or text files")
    p_multi.set_defaults(func=cmd_multi)

    # outline subcommand
    p_outline = sub.add_parser("outline", help="Generate a summary outline")
    p_outline.add_argument("paper_path", help="Path to PDF or text file")
    p_outline.set_defaults(func=cmd_outline)

    # related subcommand
    p_related = sub.add_parser("related", help="Suggest related work")
    p_related.add_argument("paper_paths", nargs="+", help="Paths to PDF or text files")
    p_related.set_defaults(func=cmd_related)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)
    args.func(args)


if __name__ == "__main__":
    main()