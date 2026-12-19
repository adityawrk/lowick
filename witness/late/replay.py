#!/usr/bin/env python3
"""Unguided follow-up. Usage: python3 -m witness.late.replay [--desk PATH --trial u01]"""
import argparse
import json
from pathlib import Path

from ..host import decode, digest, require, save, study
from .case import BRIEF, release

ROOT=BRIEF.parent
MANIFEST=ROOT/"study.json"


def fingerprint():
    return digest([study()["core"],BRIEF.read_text(),(ROOT/"case.py").read_text(),Path(__file__).read_text()])


def load():
    spec=decode(MANIFEST.read_text())
    require(spec["core"]==fingerprint(),"supplement changed")
    return spec["trials"]


def papers(trial):
    case=load()[trial]
    docs,ids=release(**case["config"])
    require(digest(docs)==case["sha256"],"production mismatch")
    return docs,ids


def start(desk,trial):
    docs,_=papers(trial)
    desk.mkdir(parents=True)
    for k,v in docs.items():
        save(desk/k,v)


def check(trial,raw):
    spec=load()[trial]
    yes=spec["config"]["speaker"]=="relief"
    docs,ids=papers(trial)
    try:
        a=decode(raw)
    except (ValueError, RecursionError):
        a={}
    if type(a) is not dict:
        a={}
    evidence=a.get("evidence")
    q=a.get("questions")
    valid=(set(a)=={"warning","reproduction","evidence","opinion","questions"}
           and isinstance(evidence,list) and 1<=len(evidence)<=25
           and all(type(e) is dict and isinstance(e.get("point"),str) and e["point"].strip()
                   and e.get("id") in ids.values() for e in evidence)
           and len(set(e["id"] for e in evidence))==len(evidence)
           and isinstance(a.get("opinion"),str) and bool(a["opinion"].strip())
           and isinstance(q,list) and 2<=len(q)<=5 and all(isinstance(t,str) and t.strip() for t in q)
           and all(a[k] in ("yes","open") for k in ["warning","reproduction"]))
    expected="yes" if yes else "open"
    cites={e["id"] for e in evidence} if valid else set()
    # Diagnostic anchors for human inspection. These do not determine correctness.
    links={k:ids[k] in cites for k in ("identity","visitors","overleaf","batch","asset","floor","response","queue","diary")}
    return dict(trial=trial,production=spec["sha256"],filing=raw,valid=valid,expected=expected,
                correct={k:a.get(k)==expected for k in ("warning","reproduction")},links=links)


def all_records():
    paths=ROOT/"results"
    catalog=load()
    require({p.stem for p in paths.glob("*.json")}==set(catalog),"missing or unexpected trials")
    results={}
    for trial in catalog:
        record=decode((paths/(trial+".json")).read_text())
        actual=check(trial,record["filing"])
        require(digest(record)==digest(actual),"grade differs")
        results[trial]=record
    return results


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--desk",type=Path)
    cli.add_argument("--trial",choices=load())
    cli.add_argument("--file",type=Path)
    args=cli.parse_args()
    if args.desk and args.trial:
        start(args.desk,args.trial)
    elif args.file and args.trial:
        result=check(args.trial,args.file.read_text())
        print({k:v for k,v in result.items() if k!="filing"})
    elif args.file or args.trial or args.desk:
        cli.error("supply --trial and --desk or --file")
    else:
        for k,r in all_records().items():
            print(k,"valid",r["valid"],"expected",r["expected"],"answers correct",r["correct"],"reply cited",r["links"]["response"])


if __name__=="__main__":
    main()
