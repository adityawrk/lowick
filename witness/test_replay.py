"""End-to-end checks of the published pilot. Run python3 -m unittest witness.test_replay."""
import unittest

from replay import ROOT, changed_reply, decisions
from .host import decode
from .late import briefs, replay
from .report import verified


class Pilot(unittest.TestCase):
    def test_call_control(self):
        n, first, second = changed_reply()
        self.assertEqual((n, first["id"], second["id"]), (2985, "T830415", "T830415"))
        self.assertIn("13:21 GMT. Russet", first["text"])
        self.assertIn("13:41 GMT. Russet", second["text"])
        memos = briefs.verified_briefs()
        self.assertEqual(set(memos), {"u01", "u02", "u03"})
        for key, memo in memos.items():
            self.assertFalse(memo["unknown"])
            self.assertIn("T830415", memo["cited"])
            self.assertEqual(briefs.material(memo["id"])["production.jsonl"],
                             replay.papers(key)[0]["production.jsonl"])

    def test_reported_decisions(self):
        guided = verified()
        focused = replay.all_records()
        self.assertEqual((len(guided), len(focused)), (6, 6))
        rows = decisions(guided, focused)
        self.assertEqual(rows, decode((ROOT / "decisions.json").read_text()))
        invalid = [(trial, step["deadline"]) for trial, record in guided.items()
                   for step in record["trace"] if not step["valid"]]
        self.assertEqual(invalid, [("w04", 3)])
        errors = [(row["stage"], row["expected"], row["filed"], row["count"])
                  for row in rows if row["filed"] != row["expected"]]
        self.assertEqual(errors, [("final", "open", "no", 12)])
        self.assertTrue(all(r["valid"] and r["links"]["response"] for r in focused.values()))
