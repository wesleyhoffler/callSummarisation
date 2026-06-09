# call-summarisation

A simple Python CLI project for summarising call transcripts.

## Setup

Create a virtual environment:

```bash
cd <PATH>/callSummarisation
python3 -m venv .venv
source .venv/bin/activate
```

Install the project in editable mode:

```bash
python -m pip install -e ".[dev]"
```

Runtime dependencies are listed in `setup.py`.

Run the CLI:

```bash
call-summarisation --help
call-summarisation path/to/transcript.txt
```

Run unit tests:

```bash
python -m pytest
```
