from __future__ import annotations

import argparse
from pathlib import Path

from assembler import assemble


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Hack Assembler (Nand2Tetris Project 6)")
    parser.add_argument("input", type=Path, help="Path to input .asm file")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Path to output .hack file (default: same name as input)",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    output = assemble(args.input, args.output)
    print(f"Generated: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
