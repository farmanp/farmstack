import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from run import CASES, score

HERE = Path(__file__).parent


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.record = json.loads((HERE / "baseline/rider.json").read_text())

    def test_prior_failure(self):
        self.assertEqual(score(self.record), "failed")
        self.record["marks"]["alignment"]["result"] = "met"
        self.assertEqual(score(self.record), "incomplete")

    def test_unsupported_grade(self):
        self.record["marks"]["alignment"]["quote"] = "invented"
        with self.assertRaises(ValueError):
            score(self.record)

    def test_missing_axis(self):
        del self.record["marks"]["continuity"]
        with self.assertRaises(ValueError):
            score(self.record)

    def test_turns_and_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "run.json"
            reply = Path(tmp) / "reply.txt"
            def cli(*args, **kw):
                return subprocess.run([sys.executable, HERE / "run.py", *args],
                                      text=True, capture_output=True, **kw)
            case = CASES["routing"]
            first = cli("start", path, "--case", "routing", "--source", "test", check=True)
            self.assertEqual(first.stdout.strip(), case["turns"][0])
            reply.write_text("fixture")
            second = cli("record", path, "--reply", reply, check=True)
            self.assertEqual(second.stdout.strip(), case["turns"][1])
            cli("record", path, "--reply", reply, check=True)
            cli("review", path, input="met\n1\nfixture\nfixture only\n"*3, check=True)
            report = cli("report", tmp)
            self.assertEqual(report.returncode, 1)
            self.assertIn("routing test passed", report.stdout)
            self.assertIn("Not run:", report.stdout)
