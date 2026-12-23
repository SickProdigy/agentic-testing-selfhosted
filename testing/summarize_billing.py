"""Recompute billing totals from the sanitized audit, including timed-out requests."""
from collections import defaultdict
import json
from pathlib import Path
from statistics import mean


def duration(seconds):
    minutes, seconds = divmod(round(seconds), 60)
    return f"{minutes}m {seconds:02d}s"


def summarize(records):
    groups = defaultdict(list)
    for record in records:
        turns = record["turns"]
        assert [t["phase"] for t in turns] == ["initial", "review1", "review2"]
        assert record["seconds"] == sum(t["elapsed_seconds"] for t in turns)
        assert record["automatic_pass"] == all(t["automatic_pass"] for t in turns)
        assert record["published_pass"] == all(
            t["checks"]["independent"] and t["checks"]["project"]
            and t["regression_verified"] and t.get("same_pr_advanced", True)
            for t in turns
        )
        groups[record["model"]].append(record)
    for model, rows in groups.items():
        rows.sort(key=lambda r: r["attempt_number"])
        assert [r["attempt_number"] for r in rows] == [1, 2, 3]
        times = [r["seconds"] for r in rows]
        caught = [v for r in rows for v in r.get("published_detection", {}).values()]
        print(model, [duration(t) for t in times], "mean", duration(mean(times)))
        print("Phase means", [duration(mean(r["turns"][i]["elapsed_seconds"] for r in rows))
                              for i in range(3)])
        for field in ("published_pass", "automatic_pass", "early_exact"):
            print(field, sum(r[field] for r in rows), "/", len(rows))
        print("Published tests caught", sum(caught), "/", len(caught))


if __name__ == "__main__":
    summarize(json.loads(Path(__file__).with_name("milestone-2-repeats.json").read_text()))
