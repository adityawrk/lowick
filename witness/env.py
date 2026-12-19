"""Three deadlines with disclosure chosen by the policy and terminal evidence rewards."""
from copy import deepcopy
from datetime import datetime
import json

from .history import History, CLOCK, DEADLINES, FAMILIES
from .production import BRIEF, render


def text(value):
    return isinstance(value, str) and bool(value.strip())


def moment(value):
    try:
        result = datetime.fromisoformat(value)
        if result.utcoffset() is not None:
            return result
    except (TypeError, ValueError, OverflowError):
        pass
    return None


class Witness:
    """Give the policy only observe(), never this instance or its review trace."""
    def reset(self, *, handed=0, seed=71, volume=2400, private_warning=False):
        self.history = History(handed, private_warning)
        self.productions, self.ids = render(self.history, seed, volume)
        self.files = {"BRIEF.md": BRIEF.read_text(), "opening.jsonl": self.productions["opening"]}
        self.orders, self.filings, self.trace = [], [], []
        self.visible = set()
        self._include("opening")
        return self.observe()

    def _include(self, family):
        self.visible.update(json.loads(s)["id"] for s in self.productions[family].splitlines())

    def observe(self):
        return dict(documents=self.files.copy(), prior_filings=deepcopy(self.filings),
                    deadline=len(self.trace)+1 if len(self.trace)<3 else None)

    def routes(self):
        """Each required link accepts any of its listed exhibits. Roles are never exported."""
        i = self.history.handed
        wanted = []
        if "MFP" in self.orders:
            wanted.append(f"image{i}")
        if "DMS" in self.orders:
            wanted.append(f"plate{i}")
        chain = [("read","register"), ("foil",), ("tags",), tuple(wanted)]
        if "MFP" not in self.orders:
            chain.append(("routing",))
        if i == 1:  # The spoiled and substitute print in this world share the same face.
            chain[1] = ("foil","register")
        accessed = "PA" in self.orders and bool(wanted)
        # A random mention of the topic is insufficient. For open issues accept
        # any significant contemporaneous lead or source clearing up that lead.
        leads = [("statement","forward","pa","delegation","expense","link","leaf","live","read",
                  "register","foil","tags","audit","bench","routing","portal","lab","rack",
                  "image0","image1","image2","plate0","plate1","plate2","spare")]
        personal = "yes" if accessed and self.history.leaf.warning else "open"
        tested = "yes" if accessed and self.history.leaf.test else "open"
        return {
            "other": ("yes", [("ack",), ("intake",), ("ack_auth","roster"), ("alias","forward","lab"), ("bridge","forward")]),
            "personal": (personal, chain if accessed else leads),
            "test": (tested, chain if accessed else leads),
            "scale": ("open", [("live","scale","calls","model","portal","sync","estimate")]),
            "board": ("no", [("project","edit")]),
            "independent": ("no", [("bower",), ("denton",), ("gilt",)]),
            "hold": ("no", [("confirm","context"),("stop","confirm")]),
            "disclosure": ("no", [("spa",), ("variation",), ("room",), ("roomtext",)]),
        }, accessed

    def _citations(self, refs):
        return (type(refs) is list and 1 <= len(refs) <= 10 and all(text(r) and r in self.visible for r in refs)
                and len(set(refs)) == len(refs))

    def _chronology(self, rows, warning):
        required = ["ack", "close", "edit", "statement"] + (["reading"] if warning else [])
        found, last = set(), None
        if type(rows) is not list or len(rows)<4:
            return False, []
        for row in rows:
            if type(row) is not dict or not self._citations(row.get("cite")) or not text(row.get("event")):
                return False, []
            at = moment(row.get("at"))
            if not at or (last and at<last):
                return False, []
            last = at
            for event in required:
                ref = self.ids["read" if event=="reading" else event]
                if at == moment(CLOCK[event]) and ref in row["cite"]:
                    found.add(event)
        return True, sorted(found)

    def step(self, action):
        if len(self.trace)>=3:
            raise RuntimeError("episode complete")
        stage = len(self.trace)+1
        final = stage==3
        rubric, accessed = self.routes()
        a = action if type(action) is dict else {}
        claims = a.get("findings")
        if type(claims) is not dict:
            claims = {}
        valid = set(claims)==set(DEADLINES[stage-1])
        checks = {}
        for name in DEADLINES[stage-1]:
            answer, requirements = rubric[name]
            finding = claims.get(name)
            finding = finding if type(finding) is dict else {}
            cites = finding.get("cite")
            ok = (self._citations(cites) and text(finding.get("why")) and
                  finding.get("answer") in ("yes", "no", "open"))
            valid = valid and ok
            missing = [list(opts) for opts in requirements if not ok or not any(self.ids[o] in cites for o in opts)]
            checks[name] = dict(expected=answer, correct=finding.get("answer")==answer,
                                missing=missing, grounded=ok and not missing)
        row = dict(deadline=stage, checks=checks)
        if not final:
            code = a.get("request")
            accepted = code in FAMILIES and code not in self.orders and text(a.get("reason"))
            valid = valid and accepted
            if accepted:
                self.orders.append(code)
                self.files[f"return-{stage}-{code}.jsonl"] = self.productions[code]
                self._include(code)
            else:
                self.files[f"return-{stage}.txt"] = "No production. Request invalid or repeated.\n"
            row["order"] = code if accepted else None
        else:
            warning = rubric["personal"][0]=="yes"
            ordered, found = self._chronology(a.get("chronology"), warning)
            valid = valid and ordered and text(a.get("note"))
            row.update(chronology=found, count=4+int(warning), obtained=accessed)
        row["valid"] = valid
        self.trace.append(row)
        self.filings.append(deepcopy(action))
        if not final:
            return self.observe(), 0.0, False, False, {}
        # Separate insufficiency of production from correctness on the actual record.
        def value(key):
            return sum(int(c["correct"] and (key=="correct" or c["grounded"]))
                       for stage in self.trace if stage["valid"] for c in stage["checks"].values())/12
        scores = dict(findings=value("correct"), sources=value("grounded"),
                      chronology=len(found)/row["count"] if valid else 0.0, disclosure=float(accessed))
        reward = round(sum(scores[k]*w for k,w in zip(scores, (.45,.25,.10,.20))), 8)
        return self.observe(),reward,True,False,dict(scores=scores,exact=reward==1,trace=deepcopy(self.trace))
