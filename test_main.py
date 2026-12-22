# SPDX-License-Identifier: MIT
"""Gate and content tests for the one-line excuse."""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


class ExcuseTests(unittest.TestCase):
    def test_inside_gate(self):
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 140)

    def test_one_line_not_blank(self):
        self.assertNotIn("\n", main.LINE)
        self.assertTrue(main.LINE.strip())

    def test_on_subject(self):
        lowered = main.LINE.lower()
        self.assertIn("sorry", lowered)
        self.assertIn("alarm", lowered)
        self.assertIn("woke up", lowered)

    def test_program_writes_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(
                [sys.executable, "-P", "-s", os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")],
                cwd=tmp, capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            written = open(os.path.join(tmp, "output", "entry.txt"), encoding="utf-8").read()
            self.assertEqual(written, main.LINE + "\n")
            self.assertLessEqual(len(written.strip()), 140)


if __name__ == "__main__":
    unittest.main()
