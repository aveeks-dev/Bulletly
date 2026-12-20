# Bulletly

A CLI tool for analyzing and improving resume bullets. Bulletly evaluates your bullets for impact and clarity, then generates better alternatives. Powered by [Groq AI](https://groq.com/).

## Features

- **Instant Assessment**: Get immediate feedback on bullet strength
- **Smart Suggestions**: Groq-powered rewrites with checks for changed numeric claims
- **Interactive Mode**: Simple conversation-style interface—just type bullets and get results
- **Numeric review**: Rejects suggestions that add, remove, or change recognized numeric claims. Check that the wording still reflects your work.
- **Local Testing**: `--dry-run` mode for offline testing without an API key

## Quick Start

Just run the tool and start entering bullets:

```bash
python -m bulletly
```

Paste one bullet at a time. With `--dry-run`, Bulletly uses local critique and conservative cleanup. When more context is needed, it asks a question so you can supply a verifiable outcome.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Set your Groq API key:

```bash
export GROQ_API_KEY=<your-key>
```

Get a free API key at [console.groq.com](https://console.groq.com)

## Options

```
--dry-run      Test locally without API key (deterministic suggestions)
--role         Optional: your target role (e.g., "Data Engineer")
```

## Examples

With a specific role:

```bash
python -m bulletly --role "Senior Engineer"
```

Offline testing:

```bash
python -m bulletly --dry-run
```

## Development

Run tests:

```bash
pip install pytest
python -m pytest -q
```

Notes: The CLI supports `--dry-run` for offline testing; API usage requires `GROQ_API_KEY` to be set.

## Continuous Integration ✅

A GitHub Actions workflow is included at `.github/workflows/ci.yml` which runs the test suite on Python 3.10–3.12 for pushes and pull requests.

## Installing from source / pip

You can install locally with pip:

```bash
pip install -e .
# then run with script name
resume-bullet-rewriter "Built something" --dry-run
```
# Updated Wed Feb 11 23:11:17 EST 2026
