# claude-oss-toolkit

Open-source developer toolkit for Claude / Anthropic API workflows.

## Features
- Lightweight CLI helpers for chat and batch prompts
- Prompt template library for common engineering tasks
- Simple evaluation harness for response quality checks
- Zero hard dependency on proprietary SDKs beyond HTTP

## Install
```bash
pip install -e .
```

## Quick start
```bash
export ANTHROPIC_API_KEY=sk-...
python -m claude_oss chat "Summarize this repository"
```

## Why this exists
Teams adopting Claude for OSS projects often need a thin, auditable layer around the API — templates, retries, and eval hooks without a heavy framework.

## License
MIT
