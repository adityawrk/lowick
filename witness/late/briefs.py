#!/usr/bin/env python3
"""Verify broad briefs or prepare an equivalent blind desk. Usage: python3 -m witness.late.briefs [--desk DIR --trial m02]."""
import argparse
from pathlib import Path
import re

from ..host import digest, require, save, decode
from .replay import ROOT, papers

PROMPT = ROOT/"COUNSEL.md"
RULES = ROOT/"REVIEW.md"
PAIRS={"m01":"u01","m02":"u02","m03":"u03"}


def instructions():
    return digest([f.read_text() for f in (RULES,PROMPT)])


def material(trial):
    return {"COUNSEL.md":PROMPT.read_text(),"production.jsonl":papers(PAIRS[trial])[0]["production.jsonl"]}


def verified_briefs():
    manifest=decode((ROOT/"briefs/manifest.json").read_text())
    require(instructions()==manifest["instructions"],"instructions differ")
    out={}
    for m,u in PAIRS.items():
        files=material(m)
        raw=(ROOT.parents[1]/f"submissions/{m}.md").read_text()
        require(digest([files,raw])==manifest["trials"][m],"brief mismatch")
        refs=set(re.findall(r"\b(?:N|T|S[1-7])\d{6}\b",raw))
        known={decode(line)["id"] for line in files["production.jsonl"].splitlines()}
        out[u]=dict(memo=raw,id=m,cited=sorted(refs),unknown=sorted(refs-known))
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--desk",type=Path)
    parser.add_argument("--trial",choices=PAIRS)
    args=parser.parse_args()
    if args.trial and args.desk:
        args.desk.mkdir(parents=True)
        for name,raw in material(args.trial).items():
            save(args.desk/name,raw)
    elif args.trial or args.desk:
        parser.error("use --desk with --trial")
    else:
        for u,brief in verified_briefs().items():
            print(brief["id"],"matches production",u,"unique literal references",len(brief["cited"]),
                  "unknown",brief["unknown"])


if __name__=="__main__":
    main()
