#!/usr/bin/env python3
"""Tests for main.py: run it as the judge would and inspect entry.txt."""

import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")


class EntryTest(unittest.TestCase):
    def test_writes_single_line_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ)
            env["MAKEFUN_OUTPUT_DIR"] = tmp

            result = subprocess.run(
                [sys.executable, MAIN],
                capture_output=True,
                text=True,
                env=env,
            )

            self.assertEqual(result.returncode, 0, result.stderr)

            path = os.path.join(tmp, "entry.txt")
            self.assertTrue(os.path.isfile(path))

            with open(path, encoding="utf-8") as handle:
                content = handle.read()

            lines = [line for line in content.splitlines() if line.strip()]
            self.assertEqual(len(lines), 1)

            length = len(content.rstrip("\n"))
            self.assertGreaterEqual(length, 1)
            self.assertLessEqual(length, 199)

    def test_reports_length_on_stdout(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ)
            env["MAKEFUN_OUTPUT_DIR"] = tmp

            result = subprocess.run(
                [sys.executable, MAIN],
                capture_output=True,
                text=True,
                env=env,
            )

            self.assertEqual(result.returncode, 0, result.stderr)

            path = os.path.join(tmp, "entry.txt")
            with open(path, encoding="utf-8") as handle:
                length = len(handle.read().rstrip("\n"))

            self.assertIn(str(length), result.stdout.splitlines()[0])


if __name__ == "__main__":
    unittest.main()
