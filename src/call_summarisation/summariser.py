import os
import re
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parents[2]
EXAMPLES_DIR = PROJECT_ROOT / "bb-hiring-call-summary" / "examples"
SUMMARISED_DIR = PROJECT_ROOT / "bb-hiring-call-summary" / "summarised"
EXAMPLE_LIMITS = {
    "good": 3,
    "okay": 2,
    "bad": 2,
}
EXAMPLE_INSTRUCTIONS = {
    "good": "Imitate the accuracy, structure, and level of detail.",
    "okay": "This is mostly acceptable but has issues. Avoid the feedback points.",
    "bad": "This is a poor summary. Do not repeat the mistakes in the feedback.",
}
MAX_EXAMPLE_TRANSCRIPT_CHARS = 4000
MODEL = "~openai/gpt-latest"
MAX_TOKENS = 1000
TEMPERATURE = 0.2


def get_openai_client():
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY environment variable is not set")

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )


def summarise_transcript(transcript):
    examples = load_examples()
    prompt = build_prompt(transcript, examples)
    return ask_model(prompt)


def summary_output_path(transcript_path, output_dir=SUMMARISED_DIR):
    return output_dir / f"{transcript_path.stem}-summary.txt"


def save_summary(transcript_path, summary, output_dir=SUMMARISED_DIR):
    output_path = summary_output_path(transcript_path, output_dir=output_dir)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{summary.rstrip()}\n", encoding="utf-8")
    return output_path


def ask_model(prompt, model=MODEL):
    client = get_openai_client()
    response = client.chat.completions.create(
        model=model,
        max_tokens=MAX_TOKENS,
        temperature=TEMPERATURE,
        messages=[
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )
    return response.choices[0].message.content


def read_file(path):
    return path.read_text(encoding="utf-8").strip()


def truncate_text(text, max_chars):
    text = " ".join(text.split())
    if len(text) <= max_chars:
        return text
    return f"{text[:max_chars].rstrip()}..."


def example_sort_key(path):
    match = re.match(r"(good|okay|bad)-(\d+)-", path.name)
    if not match:
        return path.name
    state, index = match.groups()
    return state, int(index)


def load_examples(examples_dir=EXAMPLES_DIR, limits=EXAMPLE_LIMITS):
    examples = []
    for state, limit in limits.items():
        transcript_paths = sorted(
            examples_dir.glob(f"{state}-*-transcript.txt"),
            key=example_sort_key,
        )[:limit]

        for transcript_path in transcript_paths:
            prefix = transcript_path.name.replace("-transcript.txt", "")
            summary_path = examples_dir / f"{prefix}-summary.txt"
            feedback_path = examples_dir / f"{prefix}-feedback.txt"

            if not summary_path.exists() or not feedback_path.exists():
                continue

            transcript = truncate_text(
                read_file(transcript_path),
                MAX_EXAMPLE_TRANSCRIPT_CHARS,
            )
            summary = read_file(summary_path)
            feedback = read_file(feedback_path)
            instruction = EXAMPLE_INSTRUCTIONS[state]

            examples.append(f"""
Example: {prefix}
Quality: {state.upper()}
Instruction: {instruction}

Transcript excerpt:
{transcript}

Summary:
{summary}

Human feedback:
{feedback}
""".strip())

    return "\n\n---\n\n".join(examples)


def build_prompt(transcript, examples):
    return f"""
    You generate structured summaries from insurance calls. Given a transcript of a call, you produce a structured summary in the following format, adhering to the specified rules.

    Output Format:
    <output_format>
    Caller: [Name if known], [relationship to claim], [direction]

    Subject:
    [One-line description of what the call was about]

    Executive Summary:
    [Paragraph explaining what happened on the call and why]
    - [Key detail or fact from the call]
    - [Key detail or fact from the call]
    - [Additional details as needed]

    Next Steps:
    [COMPANY_NAME]: [Action to be taken by the company]
    Other: [Action to be taken by other parties, or "None"]
    </output_format>

    Conditional Output sections:
    <conditional_output_sections>
    Liability Summary:
    [Only if liability was discussed]

    Negotiation Summary:
    [Only if negotiation occurred]

    Vehicle Damage:
    Vehicle Status: [Status]
    Towage: [Details or "None"]
    Car hire: [Details or "None"]

    Injury:
    Treatment: [Details of injury discussion]

    Property:
    [Details of property damage discussion]
    </conditional_output_sections>
    
    Format Rules
    <format_rules>
    Caller line: Include relationship (policyholder, third party representative, solicitor, family member, etc.) and call direction (inbound/outbound)
    Subject: Single line, concise description
    Executive Summary: Opening paragraph plus bullet points for key details
    Next Steps: Always include company action and "Other" (use "None" if no action required)
    Conditional sections: Only include if that topic was actually discussed on the call
    Character limit: Total summary must be ≤ 1,500 characters
    </format_rules>

    Learn from the labelled examples below:
    - GOOD examples show the target summary quality.
    - OKAY examples show summaries with minor issues; avoid the issues called out in feedback.
    - BAD examples show summaries with major issues; avoid the issues called out in feedback.
    - Do not copy facts from the examples into the new summary.
    - Only use the examples to learn style, structure, accuracy standards, and common mistakes.

    <examples>
    {examples}
    </examples>

    Only include facts explicitly stated in the transcript. Do not infer, assume, or fill gaps. If a detail is unclear, omit it or say "Not discussed".

    Do not include Liability Summary, Negotiation Summary, Vehicle Damage, Injury, or Property unless the transcript contains explicit discussion of that topic.

    Now summarise only this new transcript:

    Transcript:
    <transcript>
    {transcript}
    </transcript>
    """
