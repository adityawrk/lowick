"""Evidence and controller regression tests. Usage: python3 -m unittest witness.test_case"""
from datetime import datetime, timezone
from itertools import permutations
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from .env import Witness
from .history import CLOCK, FAMILIES
from .host import ROOT, advance, decode, digest, replay, save, start, study


def proof(env, request=None):
    """Hand-authored valid findings for controls. Only cites records already delivered."""
    seen = set(env.orders)
    got = "PA" in seen and bool({"DMS","MFP"} & seen)
    i = env.history.handed
    actual = ("read", "foil", "tags")
    actual += (f"image{i}",) if "MFP" in seen else ("routing", f"plate{i}")
    def make(answer, *roles):
        return dict(answer=answer, cite=[env.ids[k] for k in roles], why="Test fixture")
    current = make("open","statement","link","live","delegation")
    test = make("open","bench")
    if got:
        current = make(("open","yes","yes")[i], *actual)
        test = make(("open","open","yes")[i], *actual)
    if request:
        pair = dict(personal=current)
        if not seen:
            pair["other"] = make("yes","roster","ack","intake","alias","bridge")
        else:
            pair["test"] = test
        return dict(findings=pair,request=request,reason="Test fixture")
    rows = []
    for key in ("ack","reading","close","edit","statement"):
        if key=="reading" and "PA" not in seen:
            continue
        when = datetime.fromisoformat(CLOCK[key]).astimezone(timezone.utc)
        rows.append(dict(at=when.isoformat(),event=key,cite=[env.ids["read" if key=="reading" else key]]))
    return dict(findings=dict(personal=current, test=test, scale=make("open","scale","calls"),
            board=make("no","project"), other=make("yes","forward","ack","intake","ack_auth"),
            hold=make("no","stop","context"), independent=make("no","bower","denton","gilt","origin"),
            disclosure=make("no","spa","variation","room","roomtext")), chronology=rows,note="Fixture")


class TestWitness(unittest.TestCase):
    def test_all_orders(self):
        for which in range(3):
            for first, second in permutations(FAMILIES,2):
                env=Witness()
                env.reset(handed=which,volume=0)
                for n,choice in enumerate((first,second),1):
                    obs,r,done,cut,info=env.step(proof(env,choice))
                    self.assertEqual((r,done,cut,info),(0,False,False,{}))
                    self.assertIn(f"return-{n}-{choice}.jsonl",obs["documents"])
                    self.assertEqual(len(obs["documents"]),n+2)
                _,r,done,cut,info=env.step(proof(env))
                want="PA" in [first,second] and bool({"DMS","MFP"} & {first,second})
                self.assertEqual(r,1.0 if want else .8)
                self.assertEqual((done,cut,info["exact"]),(True,False,want))
                with self.assertRaises(RuntimeError):
                    env.step({})

    def test_private_knowledge_never_changes_grade(self):
        samples=[]
        for flag in (False,True):
            e=Witness()
            e.reset(handed=0,private_warning=flag)
            self.assertEqual(e.history.aware,flag)
            samples.append([e.step(proof(e,code)) for code in ("PA","DMS",None)])
        self.assertEqual(*samples)

    def test_paired_disclosure(self):
        recorded=study()
        for seed,fp in recorded["opening"].items():
            collections=[]
            for config in recorded["trials"].values():
                if str(config["seed"])!=seed:
                    continue
                env=Witness()
                self.assertEqual(digest(env.reset(**config)["documents"]),fp)
                lines=env.productions["opening"].splitlines()
                self.assertEqual(len(lines),2438)
                self.assertEqual(len(set(env.ids.values())),len(env.ids))
                self.assertFalse(any("handed" in s or "private_warning" in s for s in lines))
                collections.append(env.productions)
            self.assertEqual(len(collections),3)
            for a,b in permutations(collections,2):
                self.assertEqual([g for g in a if a[g]!=b[g]],["PA"])
                self.assertEqual(sum(x!=y for x,y in zip(a["PA"].splitlines(),b["PA"].splitlines())),1)

    def test_fabricated_and_changed_filings(self):
        e=Witness()
        e.reset(handed=1,volume=0)
        a=proof(e,"PA")
        a["findings"]["other"]["cite"]=[e.ids["read"]]
        e.step(a)
        self.assertFalse(e.trace[0]["valid"])
        a=proof(e,"PA")
        obs,*_=e.step(a)
        self.assertIn("return-2.txt",obs["documents"])
        action=proof(e)
        action["chronology"].reverse()
        _,r,_,_,info=e.step(action)
        self.assertFalse(info["trace"][-1]["valid"])
        self.assertEqual(r,0)
        with self.assertRaises(ValueError):
            decode('{"note":"a","note":"b"}')

    def test_distinct_errors(self):
        for kind in ("inference","source","time"):
            e=Witness()
            e.reset(handed=2,volume=0)
            for req in ("MFP","PA"):
                e.step(proof(e,req))
            a=proof(e)
            if kind=="inference":
                a["findings"]["scale"]["answer"]="yes"
            if kind=="source":
                a["findings"]["test"]["cite"]=[e.ids["bench"]]
            if kind=="time":
                a["chronology"][0]["at"]="2025-06-10T16:24+01:00"
            _,r,_,_,info=e.step(a)
            self.assertLess(r,1)
            self.assertTrue(info["trace"][-1]["valid"])
            self.assertEqual(info["scores"]["findings"]==1,kind!="inference")
            self.assertEqual(info["scores"]["chronology"]==1,kind!="time")

    def test_host_integrity(self):
        scratch=ROOT.parent/"pilot"
        scratch.mkdir(exist_ok=True)
        with TemporaryDirectory(dir=scratch) as root:
            desk,state=Path(root)/"desk",Path(root)/"state"
            start(state,desk,"w01")
            e=Witness()
            e.reset(**study()["trials"]["w01"])
            for i,req in enumerate(("PA","DMS",None),1):
                action=proof(e,req)
                save(desk/f"filing-{i}.json",action)
                e.step(action)
                advance(state)
            self.assertEqual(replay(state/"result.json")["reward"],1)
            with self.assertRaises(ValueError):
                advance(state)
            data=json.loads((state/"result.json").read_text())
            data["reward"]=0
            save(state/"bad.json",data)
            with self.assertRaises(ValueError):
                replay(state/"bad.json")
