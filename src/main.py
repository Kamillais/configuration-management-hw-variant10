"""Command-line configuration translator."""

import argparse
from pathlib import Path

from lark.exceptions import LarkError

from src.parser import parse
from src.render import render


def main():
    """Read configuration and write TOML."""
    cli = argparse.ArgumentParser(
        description="Configuration language to TOML"
    )
    cli.add_argument("input", help="Input configuration file")
    cli.add_argument("output", help="Output TOML file")
    args = cli.parse_args()

    try:
        source = Path(args.input).read_text(encoding="utf-8")
        result = render(parse(source))
        Path(args.output).write_text(result, encoding="utf-8")
    except (OSError, LarkError, ValueError) as error:
        cli.exit(1, f"Error: {error}\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
