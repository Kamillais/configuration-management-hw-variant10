"""TOML serialization."""

import json


def literal(value):
    """Convert a value into a TOML literal."""
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, dict):
        pairs = [
            f"{key} = {literal(item)}"
            for key, item in value.items()
        ]
        return "{ " + ", ".join(pairs) + " }"
    raise TypeError("Unsupported value")


def render(value):
    """Serialize a value into TOML."""
    if not isinstance(value, dict):
        value = {"value": value}

    return "".join(
        f"{key} = {literal(item)}\n"
        for key, item in value.items()
    )
