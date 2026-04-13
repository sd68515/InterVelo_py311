import argparse
from pathlib import Path

from . import __version__


def build_parser():
    parser = argparse.ArgumentParser(
        prog="InterVelo",
        description=(
            "InterVelo compatibility fork. The package is primarily used as a Python "
            "library; see the example scripts for end-to-end usage."
        ),
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"InterVelo {__version__}",
    )
    parser.add_argument(
        "--examples",
        action="store_true",
        help="Print the bundled example script locations and exit.",
    )
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.examples:
        root = Path(__file__).resolve().parent.parent
        examples = [
            root / "example" / "test.py",
            root / "example" / "test_Multi_omics.py",
            root / "example" / "simulation.py",
        ]
        for example in examples:
            print(example)
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
