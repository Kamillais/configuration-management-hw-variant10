"""Parser and evaluator for the configuration language."""

from pathlib import Path

from lark import Lark, Transformer
from lark.exceptions import LarkError


GRAMMAR = Path(__file__).with_name("grammar.lark")

PARSER = Lark(
    GRAMMAR.read_text(encoding="utf-8"),
    parser="lalr",
)


class Evaluator(Transformer):
    """Evaluate language constructs."""

    def __init__(self):
        """Initialize the evaluator."""
        super().__init__()
        self.constants = {}

    def number(self, items):
        """Convert a hexadecimal number."""
        return int(str(items[0]), 16)

    def string(self, items):
        """Extract the string value."""
        return str(items[0])[2:-1]

    def reference(self, items):
        """Resolve a constant reference."""
        name = str(items[0])
        if name not in self.constants:
            raise LarkError(f"Unknown constant: {name}")
        return self.constants[name]

    def declaration(self, items):
        """Register a constant."""
        name = str(items[0])
        if name in self.constants:
            raise LarkError(f"Duplicate constant: {name}")
        self.constants[name] = items[1]

    def pair(self, items):
        """Return a dictionary entry."""
        return str(items[0]), items[1]

    def dictionary(self, items):
        """Build a dictionary."""
        result = {}
        for key, value in items:
            if key in result:
                raise LarkError(f"Duplicate key: {key}")
            result[key] = value
        return result

    def start(self, items):
        """Return the evaluated value."""
        return items[-1]


def parse(source):
    """Parse and evaluate source code."""
    return Evaluator().transform(PARSER.parse(source))
