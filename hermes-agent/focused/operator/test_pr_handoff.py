import copy
import unittest

from pr_handoff import render


class HandoffTests(unittest.TestCase):
    def setUp(self):
        self.head, self.base, self.merge = ("1" * 40, "2" * 40, "3" * 40)
        self.pr = {
            "number": 7,
            "base": {"repo": {"full_name": "team/project"}},
            "head": {"sha": self.head},
            "html_url": "https://forge.example/team/project/pulls/7",
            "merged": False,
            "state": "open",
            "merge_commit_sha": self.merge,
        }
        self.receipt = {
            "tested_tree": "tree",
            "submitted_passed": True,
            "old_code_failed": True,
            "submitted_tests": 2,
            "old_code_with_proposed_tests": 2,
            "old_code_unittest_failures": 3,
            "old_code_unittest_errors": 0,
        }

    def handoff(self, **changes):
        options = dict(
            pr=self.pr,
            owner_repo="team/project",
            number=7,
            head=self.head,
            baseline=self.base,
            digest="tree",
            evidence={"baseline": self.base, "receipt": self.receipt},
        )
        return render(**(options | changes))

    def test_exact_head_and_distinct_merge_only_when_merged(self):
        self.assertIn(self.head, self.handoff())
        self.assertNotIn(self.merge, self.handoff())
        self.pr.update(merged=True, state="closed")
        self.assertIn("Merge commit  " + self.merge, self.handoff())
        self.assertIn("3 failures", self.handoff())
        self.receipt.update(old_code_unittest_failures=1, old_code_unittest_errors=1)
        self.assertIn("1 failure, 1 error", self.handoff())

    def test_new_head_requires_fresh_evidence(self):
        self.pr["head"]["sha"] = "4" * 40
        with self.assertRaises(ValueError):
            self.handoff()
        self.assertIn(
            "4" * 40,
            self.handoff(
                head="4" * 40,
                digest="updated",
                evidence={
                    "baseline": self.base,
                    "receipt": self.receipt | {"tested_tree": "updated"},
                },
            ),
        )

    def test_refuse_unbound_or_incomplete_evidence(self):
        for change in (
            {"number": 8},
            {"owner_repo": "other/repo"},
            {"digest": "stale"},
            {"baseline": "5" * 40},
            {"head": self.head + "1234"},
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.handoff(**change)
        del self.receipt["old_code_unittest_errors"]
        with self.assertRaises(ValueError):
            self.handoff()

    def test_reject_wrong_url_or_missing_merge_commit(self):
        for fields in (
            {"html_url": self.pr["html_url"] + "/bad"},
            {"merged": True, "merge_commit_sha": None},
        ):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                self.handoff(pr=copy.deepcopy(self.pr) | fields)
