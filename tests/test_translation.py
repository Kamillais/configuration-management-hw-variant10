"""Tests for the configuration translator."""

import unittest
import tomllib

from lark.exceptions import LarkError
from src.parser import parse
from src.render import render


class TranslationTests(unittest.TestCase):

    """Test configuration translation."""
    def test_hex(self):
        """Test hex."""
        self.assertEqual(parse("0xFF"), 255)

    def test_zero(self):
        """Test zero."""
        self.assertEqual(parse("0x0"), 0)

    def test_string(self):
        """Test string."""
        self.assertEqual(parse("q(Привет)"), "Привет")

    def test_comment(self):
        """Test comment."""
        self.assertEqual(parse("#= comment =# 0xA"), 10)

    def test_multiline_comment(self):
        """Test multiline comment."""
        self.assertEqual(parse("#= a\nb =# 0xA"), 10)

    def test_dictionary(self):
        """Test dictionary."""
        self.assertEqual(parse("{ a : 0x1; }"), {"a": 1})

    def test_nested(self):
        """Test nested."""
        source = "{ a : { b : q(x); }; }"
        self.assertEqual(parse(source), {"a": {"b": "x"}})

    def test_empty(self):
        """Test empty."""
        self.assertEqual(parse("{}"), {})

    def test_constant(self):
        """Test constant."""
        self.assertEqual(parse("global A = 0xA ^[A]"), 10)

    def test_string_constant(self):
        """Test string constant."""
        self.assertEqual(parse("global A = q(x) ^[A]"), "x")

    def test_constant_reuse(self):
        """Test constant reuse."""
        source = "global A = 0xA { x : ^[A]; y : ^[A]; }"
        self.assertEqual(parse(source), {"x": 10, "y": 10})

    def test_invalid_hex(self):
        """Test invalid hex."""
        with self.assertRaises(LarkError):
            parse("0xG")

    def test_invalid_dictionary(self):
        """Test invalid dictionary."""
        with self.assertRaises(LarkError):
            parse("{ a : 0x1 }")

    def test_unknown_constant(self):
        """Test unknown constant."""
        with self.assertRaises(LarkError):
            parse("^[UNKNOWN]")

    def test_toml(self):
        """Test toml."""
        value = {"a": {"b": "text"}, "c": 255}
        self.assertEqual(tomllib.loads(render(value)), value)

    def test_scalar(self):
        """Test scalar."""
        self.assertEqual(tomllib.loads(render(10)), {"value": 10})


if __name__ == "__main__":
    unittest.main()
