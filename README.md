# Research Paper Analyzer CLI

A Python command-line tool that analyzes research papers (PDFs/text) using local LLMs (Ollama) to extract key contributions, methodologies, and findings. Generates summary outlines, identifies research gaps, and suggests related work. Configurable OpenAI-compatible endpoints, no API keys required.

## Usage

Copy-paste these commands to get started:

```bash
# 1. Install the package
pip install -e .

# 2. Ensure Ollama is running with a model
ollama pull qwen3.5:4b

# 3. Analyze a single paper
python -m research_paper_analyzer analyze paper.pdf --model qwen3.5:4b

# 4. Analyze multiple papers and identify gaps
python -m research_paper_analyzer multi --model qwen3.5:4b paper1.pdf paper2.pdf paper3.pdf

# 5. Generate a summary outline
python -m research_paper_analyzer outline paper.pdf --model qwen3.5:4b --output summary.md
```

## Features

- **Key contribution extraction**: Identifies the core contribution, problem statement, and novelty of each paper
- **Methodology extraction**: Extracts methods, datasets, and experimental setups
- **Findings summary**: Summarizes key results and conclusions
- **Research gap identification**: Compares across multiple papers to find unexplored areas
- **Related work suggestion**: Suggests related papers and research directions
- **Local-first**: All processing happens via local Ollama; no API keys or data leaves your machine
- **Configurable endpoints**: Works with any OpenAI-compatible API endpoint

## Installation

```bash
# Clone and install
git clone https://github.com/AsdaleDynamics/research-paper-analyzer-cli.git
cd research-paper-analyzer-cli
pip install -e .
```

## Requirements

- Python 3.10+
- Ollama running locally (https://ollama.ai)
- One of: qwen3.5:4b, granite4.2:3b, nomic-embed-text

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.