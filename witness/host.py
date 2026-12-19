#!/usr/bin/env python3
"""Private desk controller. Usage: python3 -m witness.host {start,advance,replay} --help."""
import argparse
import hashlib
import json
from pathlib import Path

from .env import Witness

ROOT = Path(__file__).resolve().parent
CORE = ["BRIEF.md", "production.py", "ordinary.py", "history.py", "env.py", "host.py"]
STUDY = ROOT / "study.json"


def require(value, msg):
    if not value:
        raise ValueError(msg)


def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()


def decode(raw):
    def unique(pairs):
        require(len(dict(pairs))==len(pairs), "duplicate key")
        return dict(pairs)
    def reject(token):
        raise ValueError(token)
    return json.loads(raw,object_pairs_hook=unique,parse_constant=reject)


def save(path, raw):
    with path.open("x", encoding="utf-8", newline="") as out:
        out.write(raw if isinstance(raw,str) else json.dumps(raw,indent=2,ensure_ascii=False)+"\n")


def core():
    return digest({key:(ROOT/key).read_text() for key in CORE})


def study():
    manifest = decode(STUDY.read_text())
    require(manifest["core"]==core(), "case or grading code changed")
    return manifest


def reconstruct(trial, raws):
    spec = study()
    config = spec["trials"][trial]
    env = Witness()
    obs = env.reset(**config)
    require(digest(obs["documents"]) == spec["opening"][str(config["seed"])], "opening changed")
    result = dict(trial=trial, fingerprint=digest(spec), filings=raws, evidence=[digest(obs["documents"])])
    for raw in raws:
        try:
            action = decode(raw)
        except (RecursionError, ValueError):
            action = {}
        obs, reward, done, _, info = env.step(action)
        if done:
            result.update(reward=reward,**info)
        else:
            result["evidence"].append(digest(obs["documents"]))
    return obs["documents"],result


def check(path, raw):
    require(not path.is_symlink() and path.is_file() and path.read_bytes()==raw.encode(), "changed "+path.name)


def start(state,desk,trial):
    state,desk=state.resolve(),desk.resolve()
    require(not state.is_relative_to(desk) and not desk.is_relative_to(state), "separate private state and desk")
    files,_ = reconstruct(trial,[])
    desk.mkdir(exist_ok=True,parents=True)
    require(all(f.name in files for f in desk.iterdir()), "use a fresh desk")
    state.mkdir(parents=True)
    for name,raw in files.items():
        f=desk/name
        check(f,raw) if f.exists() else save(f,raw)
    save(state/"session.json",dict(desk=str(desk),trial=trial))


def advance(state):
    conf=decode((state/"session.json").read_text())
    desk=Path(conf["desk"])
    raws=[]
    for n in (1,2,3):
        lock=state/f"locked-{n}.json"
        if not lock.exists():
            break
        raw=lock.read_bytes().decode()
        check(desk/f"filing-{n}.json",raw)
        raws.append(raw)
    require(len(raws)<3,"completed")
    old,_=reconstruct(conf["trial"],raws)
    for name,raw in old.items():
        check(desk/name,raw)
    src=desk/f"filing-{n}.json"
    require(src.is_file() and not src.is_symlink(),"missing "+src.name)
    raw=src.read_bytes().decode()
    files,result=reconstruct(conf["trial"],raws+[raw])
    for name in files.keys()-old.keys():
        save(desk/name,files[name])
    save(lock,raw)
    if n==3:
        save(state/"result.json",result)
    return result


def replay(path):
    obj=decode(path.read_text())
    _,actual=reconstruct(obj["trial"],obj["filings"])
    require("exact" in actual and digest(actual)==digest(obj), "replay mismatch "+str(path))
    return actual


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    cmd=parser.add_subparsers(dest="op",required=True)
    s=cmd.add_parser("start")
    s.add_argument("state",type=Path)
    s.add_argument("desk",type=Path)
    s.add_argument("--trial",choices=study()["trials"],required=True)
    cmd.add_parser("advance").add_argument("state",type=Path)
    cmd.add_parser("replay").add_argument("filings",nargs="+",type=Path)
    args=parser.parse_args()
    if args.op=="start":
        start(args.state,args.desk,args.trial)
        print("Ready for the first filing")
    elif args.op=="advance":
        result=advance(args.state)
        print("Complete" if "reward" in result else "Production served")
    else:
        for file in args.filings:
            result=replay(file)
            print(result["trial"],result["reward"],result["scores"])


if __name__=="__main__":
    main()
