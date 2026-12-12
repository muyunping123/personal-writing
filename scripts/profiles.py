#!/usr/bin/env python3
"""Maintain the shared writing baseline; use update.py for local personal learning. Python 3.9+."""
import argparse
import copy
import json
import os
from pathlib import Path
import re
import sys
import tempfile

DATA = Path(__file__).resolve().parents[1] / "references"
GENRES = {"all", "management", "hybrid", "algorithm"}
KINDS = {"instruction", "approved", "published", "draft", "reference", "note"}
AUTHORED = {"approved", "published", "draft"}
STATES = {"active", "candidate", "retired"}

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def ident(name):
    require(isinstance(name, str) and re.fullmatch(r"[a-z][a-z0-9-]{0,47}", name),
            "Use a lowercase stable ID of 1–48 letters, digits or hyphens, starting with a letter")
    return name

def path(author):
    return DATA / ("author-" + ident(author) + ".json")

def plain(s):
    return isinstance(s, str) and bool(s.strip())

def no_duplicates(pairs):
    obj = {}
    for key, val in pairs:
        require(key not in obj, "Duplicate key: " + key)
        obj[key] = val
    return obj

def loads(s):
    return json.loads(s, object_pairs_hook=no_duplicates)

def supported(rule, sources):
    cited = [sources[k] for k in rule["sources"]]
    return (any(s["kind"] in {"instruction", "approved"} for s in cited)
            or len({s["work"] for s in cited if s["kind"] in AUTHORED}) >= 2)

def check(p, author):
    require(set(p) == {"author","label","revision","sources","rules"} and p["author"] == author,
            "Author or schema mismatch")
    require(type(p["revision"]) is int and p["revision"] >= 1 and plain(p["label"]), "Invalid revision/label")
    sources, rules = p["sources"], p["rules"]
    require(isinstance(sources, dict) and isinstance(rules, dict), "Expected source and rule maps")
    for key, s in sources.items():
        ident(key)
        require(set(s) == {"kind","work","locator"} and s["kind"] in KINDS and plain(s["locator"]),
                "Invalid source: " + key)
        ident(s["work"])
    for key, r in rules.items():
        ident(key)
        require(set(r) == {"genre","state","text","sources"} and r["genre"] in GENRES and
                r["state"] in STATES and plain(r["text"]), "Invalid rule: " + key)
        refs = r["sources"]
        require(isinstance(refs, list) and refs and len(set(refs)) == len(refs)
                and all(k in sources for k in refs), "Check evidence for " + key)
        require(r["state"] != "active" or supported(r, sources), "Insufficient evidence for " + key)
    return p

def get(author):
    return check(loads(path(author).read_text(encoding="utf-8")), author)

def revise(p, delta):
    require(set(delta) <= {"author","base_revision","sources","rules","retire","promote"},
            "Invalid patch fields")
    require(delta["author"] == p["author"] and type(delta["base_revision"]) is int
            and delta["base_revision"] == p["revision"], "Author or base revision mismatch")
    q = copy.deepcopy(p)
    for field in ("sources","rules"):
        for key, value in delta.get(field, {}).items():
            require(ident(key) not in q[field], "ID already exists: " + key)
            q[field][key] = value
    for key, r in delta.get("rules", {}).items():
        require(r["state"] in ("candidate","active"), "New rules must be active or candidate")
        if r["state"] == "active" and not supported(r, q["sources"]):
            r["state"] = "candidate"
            print("Kept as candidate: " + key, file=sys.stderr)
    for key, extra in delta.get("promote", {}).items():
        require(key in p["rules"] and p["rules"][key]["state"] == "candidate"
                and isinstance(extra, list), "Promotion requires a prior candidate and a list of sources")
        r = q["rules"][key]
        r["sources"] = list(dict.fromkeys(r["sources"] + extra))
        r["state"] = "active"
    require(isinstance(delta.get("retire", []), list), "Expected a list of IDs to retire")
    for key in delta.get("retire", []):
        require(key in p["rules"] and key not in delta.get("promote", {}), "Unknown or conflicting retirement")
        q["rules"][key]["state"] = "retired"
    require(q != p, "No change")
    q["revision"] += 1
    return check(q, p["author"])

def write(p, old=None):
    target = path(p["author"])
    lock = target.with_suffix(".lock")
    # Keep the exclusive lock file, but close its handle before cleanup on Windows.
    with lock.open("x", encoding="utf-8"):
        pass
    tmp = None
    try:
        require(not target.is_symlink(), "Refuse a linked profile")
        require((old is None and not target.exists()) or
                (old is not None and get(p["author"]) == old), "Profile exists or changed: reload first")
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=DATA, delete=False) as f:
            tmp = Path(f.name)
            json.dump(p, f, ensure_ascii=False, indent=2)
            f.write("\n")
        os.replace(tmp, target)
    finally:
        if tmp:
            tmp.unlink(missing_ok=True)
        lock.unlink(missing_ok=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="cmd", required=True)
    for name in ("list","check","show","new","apply","baseline-update"):
        s = subs.add_parser(name)
        if name in ("show","new","apply"):
            s.add_argument("author")
        if name == "new":
            s.add_argument("--label", required=True)
        if name == "show":
            s.add_argument("--genre", choices=sorted(GENRES))
            s.add_argument("--all-states", action="store_true")
        if name == "baseline-update":
            s.set_defaults(author="baseline")
        if name in ("apply", "baseline-update"):
            s.add_argument("--input", default="-", help="JSON patch file or stdin")
            s.add_argument("--write", action="store_true", help="Save after preview")
    args = parser.parse_args()
    if args.cmd in ("list","check"):
        for f in sorted(DATA.glob("author-*.json")):
            p = get(f.stem[len("author-"):])
            print(p["author"], p["label"], "rev", p["revision"], "rules", len(p["rules"]))
        return
    if args.cmd == "new":
        p = check({"author":args.author,"label":args.label,"revision":1,"sources":{},"rules":{}},args.author)
        write(p)
        print("Created", args.author, "revision 1")
        return
    p = get(args.author)
    if args.cmd in ("apply", "baseline-update"):
        change = loads(sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8"))
        q = revise(p, change)
        print(json.dumps({"author":args.author,"revision":q["revision"],
                          "added_sources":sorted(set(q["sources"])-set(p["sources"])),
                          "changed_rules":{k:r for k,r in q["rules"].items() if r != p["rules"].get(k)}},
                         ensure_ascii=False,indent=2))
        if args.write:
            write(q, p)
            print("Saved", args.author, "revision", q["revision"])
        else:
            print("Preview only")
        return
    print(p["author"], p["label"], "rev", p["revision"])
    for key, r in p["rules"].items():
        if (args.all_states or r["state"] == "active") and (not args.genre or r["genre"] in ("all",args.genre)):
            print(key, r["state"], r["genre"], r["text"], "["+", ".join(r["sources"])+"]")

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        sys.exit("Profile operation failed: " + str(err))
