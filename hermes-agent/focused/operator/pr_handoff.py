"""Render independently fetched PR metadata and the operator's matching unittest receipt."""

import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from regression_receipt import load_commit, tested_tree_digest


def revision(value):
    if not isinstance(value, str) or not re.fullmatch("[0-9a-f]{40}", value):
        raise ValueError("Expected a complete Git commit ID")
    return value


def render(pr, owner_repo, number, head, baseline, digest, evidence):
    """Call after fetching the live PR for the expected upstream and reading its Git tree."""
    revision(head)
    revision(baseline)
    if (
        pr["number"] != number
        or pr["base"]["repo"]["full_name"] != owner_repo
        or pr["head"]["sha"] != head
        or evidence["baseline"] != baseline
    ):
        raise ValueError("PR identity, tested head or original revision changed")
    url = pr["html_url"]
    parsed = urlsplit(url)
    if (
        parsed.scheme not in {"http", "https"}
        or not parsed.hostname
        or parsed.username
        or parsed.query
        or parsed.fragment
        or parsed.path != f"/{owner_repo}/pulls/{number}"
        or any(c.isspace() for c in url)
    ):
        raise ValueError("Unexpected PR URL in forge metadata")
    r = evidence["receipt"]
    if (
        r["tested_tree"] != digest
        or r["submitted_passed"] is not True
        or r["old_code_failed"] is not True
    ):
        raise ValueError(
            "A passing receipt for the published tree and a failing original suite are required"
        )
    fields = (
        "submitted_tests",
        "old_code_with_proposed_tests",
        "old_code_unittest_failures",
        "old_code_unittest_errors",
    )
    if any(type(r.get(k)) is not int or r[k] < 0 for k in fields):
        raise ValueError("Missing or invalid unittest totals")
    if (
        not r["submitted_tests"]
        or not r["old_code_with_proposed_tests"]
        or not (r[fields[2]] or r[fields[3]])
    ):
        raise ValueError("No verified tests or recorded failure on the original")
    if type(pr["merged"]) is not bool or pr["state"] not in ("open", "closed"):
        raise ValueError("Missing PR status")
    lines = [
        f"PR {number} ({'merged' if pr['merged'] else pr['state']})  {url}",
        f"Tested PR head  {head}",
        f"Original implementation tested  {baseline}",
    ]
    if pr["merged"]:
        lines.append("Merge commit  " + revision(pr.get("merge_commit_sha")))

    def count(field, noun):
        amount = r[field]
        return f"{amount} {noun}" + ("" if amount == 1 else "s")

    lines.extend(
        [
            f"Published suite passed, {count('submitted_tests', 'test')} run",
            f"Same suite on original, {count('old_code_with_proposed_tests', 'test')} run, "
            f"{count('old_code_unittest_failures', 'failure')}, {count('old_code_unittest_errors', 'error')}",
        ]
    )
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pr", type=Path, required=True, help="Fresh operator-fetched Gitea PR JSON"
    )
    parser.add_argument("--upstream", required=True)
    parser.add_argument("--number", type=int, required=True)
    parser.add_argument(
        "--repository",
        type=Path,
        required=True,
        help="Independent clone of the published Git tree",
    )
    parser.add_argument("--head", required=True)
    parser.add_argument("--baseline", required=True)
    parser.add_argument("--receipt-directory", type=Path, required=True)
    args = parser.parse_args()
    digest = tested_tree_digest(load_commit(args.repository, revision(args.head)))
    evidence = json.loads((args.receipt_directory / (digest + ".json")).read_text())
    print(
        render(
            json.loads(args.pr.read_text()),
            args.upstream,
            args.number,
            args.head,
            args.baseline,
            digest,
            evidence,
        )
    )


if __name__ == "__main__":
    main()
