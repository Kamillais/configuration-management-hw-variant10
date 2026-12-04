"""Parser for the educational configuration language."""

from pathlib import Path

from lark import Lark


GRAMMAR = Path(__file__).with_name("grammar.lark")

PARSER = Lark(
    GRAMMAR.read_text(encoding="utf-8"),
    parser="lalr",
)


def parse(source):
    """Parse source code into a syntax tree."""
    return PARSER.parse(source)
