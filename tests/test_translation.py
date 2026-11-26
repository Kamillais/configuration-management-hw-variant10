"""Tests for the configuration translator."""

import unittest
import tomllib

from lark.exceptions import LarkError
from src.parser import parse
from src.render import render


class TranslationTests(unittest.TestCase):

    def test_hex(self):
        self.assertEqual(parse("0xFF"), 255)

    def test_zero(self):
        self.assertEqual(parse("0x0"), 0)

    def test_string(self):
        self.assertEqual(parse("q(Привет)"), "Привет")

    def test_comment(self):
        self.assertEqual(parse("#= comment =# 0xA"), 10)

    def test_multiline_comment(self):
        self.assertEqual(parse("#= a\nb =# 0xA"), 10)

    def test_dictionary(self):
        self.assertEqual(parse("{ a : 0x1; }"), {"a": 1})

    def test_nested(self):
        source = "{ a : { b : q(x); }; }"
        self.assertEqual(parse(source), {"a": {"b": "x"}})

    def test_empty(self):
        self.assertEqual(parse("{}"), {})

    def test_constant(self):
        self.assertEqual(parse("global A = 0xA ^[A]"), 10)

    def test_string_constant(self):
        self.assertEqual(parse("global A = q(x) ^[A]"), "x")

    def test_constant_reuse(self):
        source = "global A = 0xA { x : ^[A]; y : ^[A]; }"
        self.assertEqual(parse(source), {"x": 10, "y": 10})

    def test_invalid_hex(self):
        with self.assertRaises(LarkError):
            parse("0xG")

    def test_invalid_dictionary(self):
        with self.assertRaises(LarkError):
            parse("{ a : 0x1 }")

    def test_unknown_constant(self):
        with self.assertRaises(LarkError):
            parse("^[UNKNOWN]")

    def test_toml(self):
        value = {"a": {"b": "text"}, "c": 255}
        self.assertEqual(tomllib.loads(render(value)), value)

    def test_scalar(self):
        self.assertEqual(tomllib.loads(render(10)), {"value": 10})


if __name__ == "__main__":
    unittest.main()