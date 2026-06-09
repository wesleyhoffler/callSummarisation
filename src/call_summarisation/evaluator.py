from call_summarisation.model_client import ask_model


def evaluate_summary(transcript, summary, model=None):
    prompt = build_evaluation_prompt(transcript, summary)
    if model is None:
        return ask_model(prompt)
    return ask_model(prompt, model=model)


def build_evaluation_prompt(transcript, summary):
    return f"""
    You evaluate structured summaries of insurance call transcripts.

    Compare the summary against the transcript. Be strict about factual accuracy.
    Penalise invented details, wrong parties, missing important facts, incorrect
    next steps, and sections that discuss topics not actually covered in the call.

    Return your evaluation with a number between 1 and 10 in this format:

    Overall rating: 8

    Accuracy:
    [Assessment of whether the summary facts match the transcript]

    Missing details:
    [Important transcript details omitted from the summary, or "None"]

    Invented or incorrect details:
    [Details in the summary that are unsupported or wrong, or "None"]

    Format and next steps:
    [Assessment of structure, conditional sections, and action ownership]

    Recommended improvements:
    - [Concrete improvement]
    - [Concrete improvement]

    Transcript:
    <transcript>
    {transcript}
    </transcript>

    Summary:
    <summary>
    {summary}
    </summary>
    """
