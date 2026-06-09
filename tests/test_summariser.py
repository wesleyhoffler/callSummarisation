from pathlib import Path

from call_summarisation.summariser import load_examples, save_summary, summary_output_path


def test_load_examples_reads_labelled_examples_and_applies_limits(tmp_path):
    files = {
        "good-1-transcript.txt": "Transcript for good-1",
        "good-1-summary.txt": "Summary for good-1",
        "good-1-feedback.txt": "Feedback for good-1",
        "good-2-transcript.txt": "Transcript for good-2",
        "good-2-summary.txt": "Summary for good-2",
        "good-2-feedback.txt": "Feedback for good-2",
        "okay-1-transcript.txt": "Transcript for okay-1",
        "okay-1-summary.txt": "Summary for okay-1",
        "okay-1-feedback.txt": "Feedback for okay-1",
        "bad-1-transcript.txt": "Transcript for bad-1",
        "bad-1-summary.txt": "Summary for bad-1",
        "bad-1-feedback.txt": "Feedback for bad-1",
    }

    for filename, text in files.items():
        Path(tmp_path / filename).write_text(text, encoding="utf-8")
    
    examples = load_examples(
        examples_dir=tmp_path,
        limits={
            "good": 1,
            "okay": 1,
            "bad": 1,
        },
    )

    assert "Example: good-1" in examples
    assert "Summary for good-1" in examples
    assert "Quality: GOOD" in examples
    assert "Example: good-2" not in examples
    assert "Transcript excerpt:" in examples

    assert "Quality: OKAY" in examples
    assert "Quality: BAD" in examples
    assert "Feedback for bad-1" in examples


def test_summary_output_path_follows_existing_naming_convention(tmp_path):
    transcript_path = Path("bb-hiring-call-summary/to-summarise/1-transcript.txt")

    output_path = summary_output_path(transcript_path, output_dir=tmp_path)

    assert output_path == tmp_path / "1-transcript-summary.txt"


def test_save_summary_writes_summary_to_output_directory(tmp_path):
    transcript_path = Path("bb-hiring-call-summary/to-summarise/1-transcript.txt")

    output_path = save_summary(transcript_path, "Summary text\n", output_dir=tmp_path)

    assert output_path == tmp_path / "1-transcript-summary.txt"
    assert output_path.read_text(encoding="utf-8") == "Summary text\n"
