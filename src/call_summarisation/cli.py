import argparse
import sys
from pathlib import Path

from call_summarisation.evaluator import evaluate_summary
from call_summarisation.summariser import save_summary, summarise_transcript


def build_summary_parser():
    parser = argparse.ArgumentParser(
        prog="call-summarisation",
        description="Summarise and evaluate call transcripts.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="call-summarisation 0.1.0",
    )
    subparsers = parser.add_subparsers(dest="command")

    summarise_parser = subparsers.add_parser(
        "summarise",
        help="Summarise a call transcript.",
    )
    summarise_parser.add_argument(
        "transcript",
        metavar="TRANSCRIPT",
        type=Path,
        help="Path to a plain-text transcript file.",
    )

    evaluate_parser = subparsers.add_parser(
        "evaluate",
        help="Evaluate a call summary against its source transcript.",
    )
    evaluate_parser.add_argument(
        "transcript",
        type=Path,
        help="Path to the source transcript file.",
    )
    evaluate_parser.add_argument(
        "summary",
        type=Path,
        help="Path to the summary file to evaluate.",
    )
    evaluate_parser.add_argument(
        "--model",
        help="Model to use for evaluation. Defaults to the configured model.",
    )

    return parser


def read_text(path, parser):
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        parser.error(f"could not read input file: {exc}")


def normalise_args(argv):
    args = sys.argv[1:] if argv is None else argv
    commands = {"summarise", "evaluate"}

    if args and not args[0].startswith("-") and args[0] not in commands:
        return ["summarise"] + args

    return args


def main(argv=None):
    parser = build_summary_parser()
    args = parser.parse_args(normalise_args(argv))

    if args.command == "evaluate":
        transcript = read_text(args.transcript, parser)
        summary = read_text(args.summary, parser)
        print(evaluate_summary(transcript, summary, model=args.model))
        return 0

    if args.command == "summarise":
        transcript = read_text(args.transcript, parser)
        summary = summarise_transcript(transcript)
        save_summary(args.transcript, summary)
        print(summary)
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
