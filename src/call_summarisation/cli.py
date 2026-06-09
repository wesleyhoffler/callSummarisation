from __future__ import annotations

import argparse
from pathlib import Path

from call_summarisation.summariser import summarise_transcript


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="call-summarisation",
        description="Summarise a call transcript.",
    )
    parser.add_argument(
        "transcript",
        nargs="?",
        metavar="TRANSCRIPT",
        type=Path,
        help="Path to a plain-text transcript file.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="call-summarisation 0.1.0",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.transcript is None:
        parser.print_help()
        return 0

    try:
        transcript = args.transcript.read_text(encoding="utf-8")
    except OSError as exc:
        parser.error(f"could not read transcript: {exc}")

    print(summarise_transcript(transcript))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
