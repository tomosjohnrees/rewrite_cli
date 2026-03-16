import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Rewrite text in a chosen tone."
    )

    parser.add_argument(
        "text",
        help="The text to rewrite.",
    )

    parser.add_argument(
        "--tone",
        choices=["formal", "casual", "technical", "funny"],
        default="formal",
        help="Tone to use for the rewrite.",
    )

    return parser
