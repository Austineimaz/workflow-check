import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check import LIMIT, validate

HERE = Path(__file__).resolve().parent
SAMPLE = (HERE / "example.md").read_text(encoding="utf-8")


class WorkflowTests(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(validate(SAMPLE), [])

    def test_invalid_structure(self):
        for old, new in [
            ("## Trigger", "### Trigger"),
            ("A contributor submits a guide.", "---"),
            ("2. Record", "3. Record"),
            ("- Draft", "* Draft"),
            ("- Review checklist", "- "),
            ("## Inputs", "## Inputs\n## Inputs"),
            ("# Documentation review", "```"),
        ]:
            with self.subTest(old=old):
                self.assertTrue(validate(SAMPLE.replace(old, new)))

    def test_cli(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "input.md"
            for data, code in [(None, 2), (b"\xff", 2), (b"\0", 2),
                               (b"x" * (LIMIT + 1), 2), (b"PRIVATE_SAMPLE", 1),
                               (SAMPLE.encode("utf-8-sig"), 0)]:
                with self.subTest(size=len(data) if data else None):
                    if data is not None:
                        path.write_bytes(data)
                    result = subprocess.run(
                        [sys.executable, str(HERE / "check.py"), path],
                        capture_output=True, cwd=folder, timeout=5)
                    self.assertEqual(result.returncode, code)
                    self.assertNotIn(b"PRIVATE_SAMPLE", result.stderr + result.stdout)
                    if data is not None:
                        self.assertEqual(path.read_bytes(), data)

    def test_missing_and_duplicate(self):
        for section in ("Trigger", "Inputs", "Outputs", "Workflow Steps"):
            heading = "## " + section
            with self.subTest(section=section):
                self.assertIn("missing or empty " + section,
                              validate(SAMPLE.replace(heading, "## Notes")))
                errors = validate(SAMPLE + "\n" + heading + "\n- more")
                self.assertTrue(any("duplicate " + section in e for e in errors))

    def test_ambiguity(self):
        for extra in ("##  Inputs", "## Inputs ##", "## inputs", "##Inputs", "##\tInputs",
                      "~~~", "```markdown", "note <!--"):
            with self.subTest(extra=extra):
                self.assertTrue(validate(SAMPLE + "\n## Notes\n" + extra))
        self.assertTrue(validate(SAMPLE.replace("2. Record", "1. Record")))
        self.assertFalse(validate(SAMPLE + "\n## Notes\nplain text"))

    def test_limits_and_newlines(self):
        raw = SAMPLE.encode()
        for data, code in [(b"", 1), (raw, 0), (raw.replace(b"\n", b"\r\n"), 0),
                           (raw.ljust(LIMIT), 0), (raw.ljust(LIMIT + 1), 2),
                           (b"\n" * LIMIT, 1), (raw + b"x\n" * 1000, 1),
                           (raw + b"## Inputs ##", 1)]:
            with self.subTest(length=len(data)), tempfile.TemporaryDirectory() as d:
                path = Path(d) / "sample.md"
                path.write_bytes(data)
                result = subprocess.run([sys.executable, str(HERE / "check.py"), path],
                                        capture_output=True, timeout=10)
                self.assertEqual(result.returncode, code)
                self.assertLessEqual(len(result.stderr.splitlines()), 21)
                self.assertEqual(bool(result.stderr), bool(code))

    def test_usage_and_directory(self):
        for args in ([], [str(HERE)]):
            result = subprocess.run([sys.executable, str(HERE / "check.py"), *args],
                                    capture_output=True, timeout=5)
            self.assertEqual(result.returncode, 2)

    def test_build_example(self):
        self.assertFalse(validate((HERE / "example-build.md").read_text("utf-8")))
