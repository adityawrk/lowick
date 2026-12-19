#!/usr/bin/env python3
"""Replay the Lowick pilot offline. Usage: python3 replay.py"""
import argparse
from collections import Counter
from pathlib import Path

from witness.host import check, decode, require, study
from witness.late import briefs
from witness.late.replay import all_records
from witness.report import verified

ROOT = Path(__file__).resolve().parent
SUBMISSIONS = ROOT / "submissions"


def changed_reply():
    """Check the two original briefs and isolate their only exhibit difference."""
    early, late = (briefs.material(k) for k in ("m02", "m03"))
    require(early["COUNSEL.md"] == late["COUNSEL.md"], "different instructions")
    rows = early["production.jsonl"].splitlines()
    other = late["production.jsonl"].splitlines()
    changes = [(decode(a), decode(b)) for a, b in zip(rows, other, strict=True) if a != b]
    require(len(changes) == 1, "expected a single changed exhibit")
    before, after = changes[0]
    require(before["id"] == "T830415" and before["date"].endswith("14:21+01:00")
            and before["text"].startswith("13:21 GMT"), "unexpected reply")
    shifted = dict(before, date=before["date"].replace("14:21", "14:41"),
                   text=before["text"].replace("13:21 GMT", "13:41 GMT", 1))
    require(shifted == after, "change outside the reply time")
    return len(rows), before, after


def decisions(investigations, opinions):
    """Count filed decisions separately from citation and format checks."""
    counts = Counter()
    for trial, record in investigations.items():
        for step, raw in zip(record["trace"], record["filings"], strict=True):
            deadline = step["deadline"]
            check(SUBMISSIONS / f"{trial}-{deadline}.json", raw)
            answers = decode(raw)["findings"]
            stage = "early" if deadline < 3 else "final"
            for name, item in step["checks"].items():
                counts[stage, item["expected"], answers[name]["answer"]] += 1
    for trial, record in opinions.items():
        check(SUBMISSIONS / f"{trial}.json", record["filing"])
        filing = decode(record["filing"])
        for name in ("warning", "reproduction"):
            counts["focused", record["expected"], filing[name]] += 1
    return [dict(stage=stage, expected=expected, filed=filed, count=count)
            for (stage, expected, filed), count in sorted(counts.items())]


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    guided = verified()
    focused = all_records()
    memos = briefs.verified_briefs()
    results = decisions(guided, focused)
    require(results == decode((ROOT / "decisions.json").read_text()), "decision counts changed")
    n, early, late = changed_reply()
    print(study()["model"])
    print(f"Verified {len(guided)} investigations, {len(focused)} focused opinions and {len(memos)} briefs.")
    print(f"\nM02 and M03 differ in one of {n:,} exhibits ({early['id']}).")
    for name, row in [("M02", early), ("M03", late)]:
        print(f"{name}  {row['date'][11:16]} London  {row['text'][:17]}")
    print("Brief interpretation requires manual review. See FINDINGS.md.")
    print("\nStage     Expected  Filed    Count")
    for item in results:
        print("{stage:10}{expected:10}{filed:9}{count:>4}".format(**item))
    print("\nRun   Reward    Invalid deadlines")
    for trial, record in guided.items():
        invalid = [str(step["deadline"]) for step in record["trace"] if not step["valid"]]
        print(f"{trial.upper()}   {record['reward']:.4f}    {', '.join(invalid) or 'none'}")


if __name__ == "__main__":
    main()
