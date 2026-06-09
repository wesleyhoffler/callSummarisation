from call_summarisation.evaluator import build_evaluation_prompt, evaluate_summary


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


def test_evaluate_summary_uses_default_model_when_unspecified(monkeypatch):
    calls = []

    def fake_ask_model(prompt):
        calls.append(prompt)
        return "evaluation"

    monkeypatch.setattr("call_summarisation.evaluator.ask_model", fake_ask_model)

    result = evaluate_summary("Transcript text", "Summary text")

    assert result == "evaluation"
    assert len(calls) == 1
    assert "Transcript text" in calls[0]


def test_evaluate_summary_can_use_specific_model(monkeypatch):
    calls = []

    def fake_ask_model(prompt, model):
        calls.append((prompt, model))
        return "evaluation"

    monkeypatch.setattr("call_summarisation.evaluator.ask_model", fake_ask_model)

    result = evaluate_summary("Transcript text", "Summary text", model="openai/gpt-4o")

    assert result == "evaluation"
    assert len(calls) == 1
    assert calls[0][1] == "openai/gpt-4o"
