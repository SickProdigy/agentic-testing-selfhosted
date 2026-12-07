from types import SimpleNamespace
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import regression_receipt as checker


class ReceiptTests(unittest.TestCase):
    def setUp(self):
        self.args = SimpleNamespace(tests="tests", baseline="seed")
        self.original = {
            "pkg.py": (b"old", 0o644),
            "tests/test_pkg.py": (b"old test", 0o644),
        }
        self.changes = [
            {"path": "pkg.py", "content": "fix"},
            {"path": "tests/test_pkg.py", "content": "new test"},
        ]

    def verify(self):
        return checker.verify(
            {"files": self.changes, "baseline": "seed"}, self.original, self.args
        )

    def test_checker_reads_stored_bytes_and_executable_mode(self):
        with tempfile.TemporaryDirectory() as folder:
            repo = Path(folder)

            def git(*args):
                return subprocess.check_output(["git", "-C", repo, *args])

            git("init", "-q")
            (repo / ".gitattributes").write_text("helper export-ignore\n")
            (repo / "helper").write_bytes(b"exact content")
            (repo / "helper").chmod(0o755)
            git("add", ".")
            git(
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.invalid",
                "commit",
                "-qm",
                "seed",
            )
            sha = git("rev-parse", "HEAD").decode().strip()
            data, mode = checker.load_commit(repo, sha)["helper"]
            self.assertEqual(data, b"exact content")
            self.assertTrue(mode & 0o111)

    def test_parses_success_failure_and_infrastructure_error(self):
        for status, ending in [(0, "OK"), (1, "FAILED (failures=1)")]:
            result = checker.parse_suite(
                status, "test_work ... ok\nRan 2 tests in 0.001s\n\n" + ending + "\n"
            )
            self.assertEqual(result[:2], (2, status == 0))
        with self.assertRaises(ValueError):
            checker.parse_suite(125, "Could not start test image")

    def test_phases_use_separate_code_and_tests(self):
        with patch.object(
            checker, "suite", side_effect=[(2, True, ""), (3, False, ""), (3, True, "")]
        ) as suite:
            receipt = self.verify()
        phases = [call.args[0] for call in suite.call_args_list]
        self.assertEqual(
            [files["pkg.py"][0] for files in phases], [b"old", b"old", b"fix"]
        )
        self.assertEqual(
            [files["tests/test_pkg.py"][0] for files in phases],
            [b"old test", b"new test", b"new test"],
        )
        self.assertTrue(receipt["submitted_passed"])
        self.assertEqual(receipt["submitted_tests"], 3)

    def test_red_summary_distinguishes_failures_and_errors_from_executed_tests(self):
        red = "FAILED (failures=99)\nRan 7 tests in 0.01s\n\nFAILED (failures=2, errors=1, skipped=1)\n"
        with patch.object(
            checker,
            "suite",
            side_effect=[(2, True, ""), (7, False, red), (7, True, "")],
        ):
            receipt = self.verify()
        self.assertEqual(receipt["old_code_with_proposed_tests"], 7)
        self.assertEqual(receipt["old_code_unittest_failures"], 2)
        self.assertEqual(receipt["old_code_unittest_errors"], 1)

    def test_public_calls_preserve_keyword_and_positional_forms(self):
        def files(params):
            return {"pkg.py": (f"def run({params}): pass".encode(), 0o644)}

        original = files("events, mode=None")
        checker.check_public_calls(
            original, files("events, mode=None, *, limit=None"), "pkg.py:run"
        )
        for changed in (
            "events, /, mode=None, limit=None",
            "*, events, mode=None",
            "events, mode",
            "events, mode=None, *, limit",
        ):
            with (
                self.subTest(changed=changed),
                self.assertRaisesRegex(ValueError, "Existing call"),
            ):
                checker.check_public_calls(original, files(changed), "pkg.py:run")

    def test_public_calls_support_variadic_and_optional_keyword_params(self):
        def files(params):
            return {"pkg.py": (f"async def run({params}): pass".encode(), 0o644)}

        original = files("a, /, *args, flag=True, **kwargs")
        checker.check_public_calls(
            original,
            files("a, /, *args, flag=True, added=None, **kwargs"),
            "pkg.py:run",
        )
        for changed in ("a, /, *, flag=True, **kwargs", "a, /, *args, flag=True"):
            with (
                self.subTest(changed=changed),
                self.assertRaisesRegex(ValueError, "Existing call"),
            ):
                checker.check_public_calls(original, files(changed), "pkg.py:run")

    def test_receipt_rejects_breaking_public_call_before_running_any_tests(self):
        self.args.preserve_public_call = ["pkg.py:run"]
        self.original["pkg.py"] = (b"def run(events): pass", 0o644)
        self.changes[0]["content"] = "def run(events, /, limit=None): pass"
        with (
            patch.object(checker, "suite") as run,
            self.assertRaisesRegex(ValueError, "events"),
        ):
            self.verify()
        run.assert_not_called()

    def test_receipt_fingerprints_every_file_and_executable_mode(self):
        files = {"main.py": (b"data", 0o644), "other": (b"untouched", 0o644)}
        digest = checker.tested_tree_digest(files)
        self.assertEqual(
            digest, checker.tested_tree_digest(dict(reversed(list(files.items()))))
        )
        for other in [
            dict(files, other=(b"changed", 0o644)),
            dict(files, other=(b"untouched", 0o755)),
            {"main.py": files["main.py"]},
        ]:
            self.assertNotEqual(digest, checker.tested_tree_digest(other))

    def test_rejects_missing_coverage(self):
        self.changes.pop()
        with self.assertRaisesRegex(ValueError, "Add a discoverable regression"):
            self.verify()

    def test_rejects_ineffective_regression_or_failing_submission(self):
        for outcomes, reason in (
            ([True, True], "also pass"),
            ([False], "already fails"),
            ([True, False, False], "Submitted suite failed"),
        ):
            with (
                self.subTest(reason=reason),
                patch.object(
                    checker,
                    "suite",
                    side_effect=[(2, result, "") for result in outcomes],
                ),
            ):
                with self.assertRaisesRegex(ValueError, reason):
                    self.verify()

    def test_rejects_path_outside_snapshot(self):
        self.changes[0]["path"] = "../file"
        with self.assertRaisesRegex(ValueError, "Invalid project path"):
            self.verify()


if __name__ == "__main__":
    unittest.main()
