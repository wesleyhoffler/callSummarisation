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

Create required environment variables:

```bash
export OPENROUTER_API_KEY={YOUR_API_KEY}
```

Run the CLI:

```bash
call-summarisation --help
call-summarisation path/to/transcript.txt
call-summarisation summarise path/to/transcript.txt
```

Summaries are printed to stdout and saved to `bb-hiring-call-summary/summarised`
using the transcript filename with `-summary` appended, for example
`1-transcript-summary.txt`.

Evaluate a summary against a transcript:

```bash
call-summarisation evaluate path/to/transcript.txt path/to/summary.txt
call-summarisation evaluate path/to/transcript.txt path/to/summary.txt --model openai/gpt-4o
```

Run unit tests:

```bash
python -m pytest
```


## Advanced configuration

Model settings are configured in `src/call_summarisation/model_client.py`.

Change the model:

```python
MODEL = "~openai/gpt-latest"
```

Change the temperature:

```python
TEMPERATURE = 0.2
```

Lower temperatures are better for factual summaries. 

Change the maximum tokens to be used:

```python
MAX_TOKENS = 1000
```

Change how many examples are included in the prompt:

```python
EXAMPLE_LIMITS = {
    "good": 3,
    "okay": 2,
    "bad": 2,
}
```

Including more examples gives the model more guidance, but increases prompt
size and cost.

## TODO

Passing directories of files to-summarise should be supported

Passing directores of files to evaluator should be supported

Improved way of displaying evaluations in an evaluation report document

CLI command support of advanced configuration parameterization
