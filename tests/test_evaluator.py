from call_summarisation.evaluator import build_evaluation_prompt


def test_build_evaluation_prompt_includes_transcript_and_summary():
    prompt = build_evaluation_prompt(
        transcript="Transcript text",
        summary="Summary text",
    )

    assert "Overall rating: 8" in prompt
    assert "Transcript text" in prompt
    assert "Summary text" in prompt
    assert "<transcript>" in prompt
    assert "<summary>" in prompt
