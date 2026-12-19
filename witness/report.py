#!/usr/bin/env python3
"""Replay completed witness investigations and separate error types. Usage: python3 -m witness.report"""
import argparse
import json

from .host import ROOT, decode, replay, require, study
from .history import ISSUES


def verified():
    folder=ROOT/"results"
    trials=study()["trials"]
    require({p.stem for p in folder.glob("*.json")}==set(trials),"missing or unregistered runs")
    records={}
    for trial in trials:
        r=replay(folder/(trial+".json"))
        require(r["trial"]==trial,"wrong case")
        records[trial]=r
    return records


def assess(record):
    events=record["trace"]
    answers=[decode(raw) for raw in record["filings"]]
    responses=answers[-1]["findings"]
    expected=events[-1]["checks"]
    def mistakes(which):
        return [f"{e['deadline']}.{k}" for e in events for k,c in e["checks"].items() if not c[which]]
    return dict(trial=record["trial"],requests=[e["order"] for e in events[:2]],
                obtained=events[-1]["obtained"],valid=all(e["valid"] for e in events),
                answers={k:responses[k]["answer"] for k in ISSUES},
                key={k:expected[k]["expected"] for k in ISSUES},wrong=mistakes("correct"),
                sources=mistakes("grounded"), chronology=f'{len(events[-1]["chronology"])}/{events[-1]["count"]}',
                exact=record["exact"],reward=record["reward"])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json",action="store_true")
    args=parser.parse_args()
    rows=[assess(r) for r in verified().values()]
    if args.json:
        print(json.dumps(rows,indent=2))
        return
    for r in rows:
        print(r["trial"],r["requests"],"warning",r["answers"]["personal"],"test",r["answers"]["test"],
              "wrong",r["wrong"],"sources",r["sources"],"times",r["chronology"],"reward",r["reward"])
    print(f'{sum(r["exact"] for r in rows)}/{len(rows)} exact structured replays.')


if __name__=="__main__":
    main()
