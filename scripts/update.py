#!/usr/bin/env python3
"""Personal overlays on a shared writing baseline; Python 3.9+, local files only."""
import argparse
import copy
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import sys
import tempfile

import profiles as core

ROOT = Path(__file__).resolve().parents[1]
ABSENT = object()
RESERVED = {"baseline"}
GENRES = ("management", "hybrid", "algorithm")


def require(ok, message):
    core.require(ok, message)


def emit(value):
    print(json.dumps(value, ensure_ascii=False, indent=2))


def digest(value):
    data = value if isinstance(value, bytes) else json.dumps(
        value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def read_json(path):
    return core.loads(path.read_text(encoding="utf-8"))


def inside(path, directory):
    return path == directory or directory in path.parents


def home():
    directory = Path(os.environ.get("PERSONAL_WRITING_HOME", "~/.personal-writing")).expanduser().resolve()
    require(not inside(directory, ROOT.resolve()), "Personal data must be outside the skill repository")
    return directory


def user_id(value):
    core.ident(value)
    require(value not in RESERVED, "baseline is reserved for shared writing defaults")
    return value


def local_path(*parts):
    base = home()
    target = base.joinpath(*parts)
    require(inside(target.resolve(), base), "Personal path escapes its data directory")
    for path in (target, *target.parents):
        if path == base:
            break
        require(not path.is_symlink(), "Refuse a linked personal file or directory")
    return target


def profile_path(user):
    return local_path("users", user_id(user), "profile.json")


def baseline():
    manifest_path = ROOT / "references/baseline.json"
    raw = manifest_path.read_bytes()
    manifest = core.loads(raw.decode("utf-8"))
    require(isinstance(manifest, dict) and core.plain(manifest.get("version")), "Invalid baseline manifest")
    baseline_id = core.ident(manifest.get("id"))
    profile_name = manifest.get("profile", "references/author-baseline.json")
    files = manifest.get("files")
    require(isinstance(files, list) and files and all(isinstance(f, str) for f in files)
            and len(set(files)) == len(files), "Baseline files must be a unique list")
    require(isinstance(profile_name, str) and profile_name in files, "Baseline must include its profile")
    contents = {"references/baseline.json": raw}
    for name in files:
        relative = PurePosixPath(name)
        require(not relative.is_absolute() and ".." not in relative.parts and "\\" not in name,
                "Invalid baseline path: " + name)
        path = ROOT / name
        require(inside(path.resolve(), ROOT.resolve()), "Baseline path escapes the skill")
        contents[name] = path.read_bytes()
    shared = core.check(core.loads(contents[profile_name].decode("utf-8")), baseline_id)
    hashes = {name: digest(data) for name, data in sorted(contents.items())}
    return {"id": baseline_id, "version": manifest["version"], "fingerprint": digest(hashes),
            "files": hashes, "rules": shared["rules"]}


def metadata(snapshot):
    # Historical local snapshots can retain an old label; do not publish it.
    return {"id": "baseline", "version": snapshot["version"], "fingerprint": snapshot["fingerprint"]}


def legacy_token(value):
    return "legacy-" + digest(value)[:12]


def displayed_rule(rule, current):
    shown = copy.deepcopy(rule)
    if "replaces" in shown:
        shown["replaces"] = [target if target in current["rules"] else legacy_token(target)
                             for target in shown["replaces"]]
    return shown


def bare_profile(profile):
    return {"author": profile["user"], "label": profile["label"], "revision": profile["revision"],
            "sources": copy.deepcopy(profile["sources"]),
            "rules": {key: {k: copy.deepcopy(v) for k, v in rule.items() if k != "replaces"}
                      for key, rule in profile["rules"].items()}}


def validate(profile, structural_only=False):
    require(isinstance(profile, dict) and set(profile) == {
        "schema_version", "user", "label", "revision", "baseline", "sources", "rules"},
        "Personal profile schema mismatch")
    user_id(profile["user"])
    require(type(profile["schema_version"]) is int and profile["schema_version"] == 1, "Unknown profile schema")
    snapshot = profile["baseline"]
    require(isinstance(snapshot, dict) and set(snapshot) == {"id", "version", "fingerprint", "files", "rules"}
            and core.plain(snapshot["id"]) and core.plain(snapshot["version"])
            and isinstance(snapshot["files"], dict) and isinstance(snapshot["rules"], dict)
            and isinstance(snapshot["fingerprint"], str) and len(snapshot["fingerprint"]) == 64,
            "Invalid acknowledged baseline snapshot")
    core.ident(snapshot["id"])
    simple = bare_profile(profile)
    if structural_only:
        for rule in simple["rules"].values():
            if rule.get("state") == "active":
                rule["state"] = "candidate"
    core.check(simple, profile["user"])
    for key, rule in profile["rules"].items():
        targets = rule.get("replaces", [])
        require(isinstance(targets, list) and len(set(targets)) == len(targets), "Invalid replaces: " + key)
        for target in targets:
            core.ident(target)
    if not structural_only:
        for genre in GENRES:
            claimed = set()
            for key, rule in profile["rules"].items():
                if rule["state"] == "active" and rule["genre"] in ("all", genre):
                    targets = set(rule.get("replaces", []))
                    require(not (targets & claimed), "Overlapping active replacements in " + genre + ": " + key)
                    claimed.update(targets)
    return profile


def get(user):
    profile = validate(read_json(profile_path(user)))
    require(profile["user"] == user, "Profile identity differs from its directory")
    return profile


def settings():
    path = local_path("settings.json")
    if not path.exists():
        return None
    value = read_json(path)
    require(isinstance(value, dict) and set(value) == {"schema_version", "active_user"}
            and value["schema_version"] == 1, "Invalid local settings")
    user_id(value["active_user"])
    return value


def selected(user=None):
    if user in RESERVED:
        return None
    if user is not None:
        return user_id(user)
    value = settings()
    return value["active_user"] if value else None


def atomic_json(target, value, old=ABSENT, fingerprint=None):
    require(inside(target.resolve(), home()), "Write target is outside personal data")
    target.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    local_path(*target.relative_to(home()).parts)
    lock = target.with_name(target.name + ".lock")
    with lock.open("x", encoding="utf-8"):
        pass  # Close the handle before unlinking the lock on Windows.
    temporary = None
    try:
        require(not target.is_symlink(), "Refuse a linked personal file")
        require((old is ABSENT and not target.exists()) or
                (old is not ABSENT and target.exists() and read_json(target) == old),
                "Personal file exists or changed: reload it first")
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=target.parent, delete=False) as handle:
            temporary = Path(handle.name)
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
        if fingerprint is not None:
            require(baseline()["fingerprint"] == fingerprint, "Baseline changed during this operation: reload it")
        local_path(*target.relative_to(home()).parts)
        os.replace(temporary, target)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
        lock.unlink(missing_ok=True)


def activate(user, first_only=False):
    get(user)
    old = settings()
    if first_only and old is not None:
        return old["active_user"]
    value = {"schema_version": 1, "active_user": user}
    if old != value:
        atomic_json(local_path("settings.json"), value, ABSENT if old is None else old)
    return user


def initialize(user, label, current):
    user_id(user)
    require(core.plain(label), "A display label is required")
    target = profile_path(user)
    require(not target.exists(), "Profile already exists; init never overwrites a user")
    starter = (ROOT / "prompts/update-starter.md").read_text(encoding="utf-8")
    starter = starter.replace("{{USER_ID}}", user).replace("{{USER_LABEL}}", label)
    prompt = local_path("users", user, "update-prompt.md")
    profile = validate({"schema_version": 1, "user": user, "label": label, "revision": 1,
                        "baseline": current, "sources": {}, "rules": {}})
    atomic_json(target, profile, fingerprint=current["fingerprint"])
    if not prompt.exists():
        with prompt.open("x", encoding="utf-8") as handle:
            handle.write(starter)
    active = activate(user, first_only=True)
    return {"created": user, "revision": 1, "profile_path": str(target), "prompt_path": str(prompt),
            "active_user": active, "baseline": metadata(current)}


def drift(profile, current):
    if profile is None:
        return {"baseline_fingerprint": current["fingerprint"], "current_baseline": metadata(current),
                "baseline_changed": False, "mode": "baseline-only"}
    old = profile["baseline"]
    before, after = old["rules"], current["rules"]
    changed = {key: {"before_fingerprint": digest(before[key]), "after": after[key]}
               for key in sorted(before.keys() & after.keys())
               if before[key] != after[key]}
    affected = {}
    for key, rule in profile["rules"].items():
        if rule["state"] != "active":
            continue
        targets = rule.get("replaces", [])
        report = {"changed": [t for t in targets if t in changed and after[t]["state"] == "active"],
                  "missing": [legacy_token(t) for t in targets if t not in after],
                  "inactive": [t for t in targets if t in after and after[t]["state"] != "active"]}
        if any(report.values()):
            affected[key] = report
    return {"user": profile["user"], "revision": profile["revision"],
            "baseline_fingerprint": current["fingerprint"], "current_baseline": metadata(current),
            "acknowledged_baseline": metadata(old), "baseline_changed": old["fingerprint"] != current["fingerprint"],
            "changed_files": sorted(name for name in current["files"]
                                    if old["files"].get(name) != current["files"][name]),
            "removed_file_count": len(old["files"].keys() - current["files"].keys()),
            "added_rules": sorted(after.keys() - before.keys()),
            "removed_rules": sorted(legacy_token(key) for key in before.keys() - after.keys()),
            "changed_rules": changed, "affected_replacements": affected}


def effective(profile, current, genre=None):
    groups = (genre,) if genre else GENRES
    personal = profile["rules"] if profile else {}
    rendered = {}
    for group in groups:
        own = {key: rule for key, rule in personal.items()
               if rule["state"] == "active" and rule["genre"] in ("all", group)}
        masked = {target for rule in own.values() for target in rule.get("replaces", [])}
        inherited = {key: rule for key, rule in current["rules"].items()
                     if rule["state"] == "active" and rule["genre"] in ("all", group) and key not in masked}
        rendered[group] = {"rules": [dict(rule, id=key, origin="baseline") for key, rule in inherited.items()]
                          + [dict(displayed_rule(rule, current), id=key, origin="personal/" + profile["user"])
                             for key, rule in own.items()],
                          "replaced_baseline_rules": sorted(masked & current["rules"].keys())}
    return {"mode": "personalized" if profile else "baseline-only", "user": profile["user"] if profile else None,
            "priority": ["scientific facts and evidence constraints", "current explicit task", "active personal preferences",
                         "shared writing baseline"], "effective_by_genre": rendered, "diagnostics": drift(profile, current),
            "candidate_rules": sorted(k for k, r in personal.items() if r["state"] == "candidate")}


def revise(profile, delta, current):
    allowed = {"user", "base_revision", "baseline_fingerprint", "sources", "rules", "retire", "promote"}
    require(isinstance(delta, dict) and set(delta) <= allowed and
            {"user", "base_revision", "baseline_fingerprint"} <= set(delta), "Invalid personalization patch fields")
    require(delta["user"] == profile["user"] and type(delta["base_revision"]) is int
            and delta["base_revision"] == profile["revision"], "User or base revision mismatch")
    require(delta["baseline_fingerprint"] == current["fingerprint"], "Patch baseline fingerprint is stale")
    revised = copy.deepcopy(profile)
    for field in ("sources", "rules"):
        additions = delta.get(field, {})
        require(isinstance(additions, dict), "Expected a map for " + field)
        for key, value in additions.items():
            require(core.ident(key) not in revised[field], "ID already exists: " + key)
            revised[field][key] = copy.deepcopy(value)
    promotions = delta.get("promote", {})
    retirements = delta.get("retire", [])
    require(isinstance(promotions, dict) and isinstance(retirements, list), "Invalid promote/retire fields")
    for key, extra in promotions.items():
        require(key in profile["rules"] and profile["rules"][key]["state"] == "candidate"
                and isinstance(extra, list), "Promotion requires an existing candidate and evidence IDs")
        rule = revised["rules"][key]
        rule["sources"] = list(dict.fromkeys(rule["sources"] + extra))
        rule["state"] = "active"
    for key in retirements:
        require(key in profile["rules"] and key not in promotions, "Unknown or conflicting retirement")
        revised["rules"][key]["state"] = "retired"
    validate(revised, structural_only=True)
    demoted = []
    changed_ids = set(delta.get("rules", {})) | set(promotions)
    for key in changed_ids:
        rule = revised["rules"][key]
        require(rule["state"] in {"active", "candidate"}, "New rules must be active or candidate")
        if key in delta.get("rules", {}) and rule["state"] == "active" and not core.supported(rule, revised["sources"]):
            rule["state"] = "candidate"
            demoted.append(key)
        for target in rule.get("replaces", []):
            base = current["rules"].get(target)
            require(base is not None and base["state"] == "active", "Replacement requires a current active baseline target")
            require(rule["genre"] == "all" or base["genre"] == "all" or rule["genre"] == base["genre"],
                    "Replacement has no overlapping genre: " + target)
    require(revised != profile, "No change")
    revised["revision"] += 1
    return validate(revised), sorted(demoted)


def sync(profile, current, reviewed):
    report = drift(profile, current)
    require(report["baseline_changed"], "Baseline is already acknowledged")
    changes = report["affected_replacements"]
    blocked = {key: value for key, value in changes.items() if value["missing"] or value["inactive"]}
    require(not blocked, "Retire/remap local rules with missing or inactive baseline targets before sync: " + ", ".join(blocked))
    expected = {target for value in changes.values() for target in value["changed"]}
    require(set(reviewed) == expected, "Review changed targets, then pass exactly --reviewed-targets " + " ".join(sorted(expected)))
    revised = copy.deepcopy(profile)
    revised["baseline"] = current
    revised["revision"] += 1
    return validate(revised), report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "use", "list", "show", "status", "prompt", "check", "update", "sync"):
        command = commands.add_parser(name)
        if name in {"init", "use", "update", "sync"}:
            command.add_argument("user")
        elif name in {"show", "status", "prompt"}:
            command.add_argument("user", nargs="?")
        if name == "init":
            command.add_argument("--label", required=True)
        if name == "show":
            command.add_argument("--genre", choices=sorted(core.GENRES))
        if name in {"update", "sync"}:
            command.add_argument("--write", action="store_true", help="Save locally after inspection; never pushes baseline")
        if name == "update":
            command.add_argument("--input", default="-", help="JSON patch path or stdin")
        if name == "sync":
            command.add_argument("--reviewed-targets", nargs="*", default=[], help="Reviewed changed, still-active baseline rule IDs")
    args = parser.parse_args()
    current = baseline()
    if args.command in {"list", "check"}:
        entries = []
        for path in sorted(local_path("users").glob("*/profile.json")):
            profile = get(path.parent.name)
            entries.append({"user": profile["user"], "label": profile["label"], "revision": profile["revision"],
                            "baseline_changed": profile["baseline"]["fingerprint"] != current["fingerprint"]})
        active = selected()
        if active:
            get(active)
        emit({"valid": True, "baseline": metadata(current), "data_home": str(home()), "active_user": active, "users": entries})
        return
    if args.command == "init":
        emit(initialize(args.user, args.label, current))
        return
    if args.command == "use":
        emit({"active_user": activate(args.user)})
        return
    user = selected(args.user)
    profile = get(user) if user else None
    if args.command == "show":
        emit(effective(profile, current, args.genre))
    elif args.command == "status":
        emit(drift(profile, current))
    elif args.command == "prompt":
        path = local_path("users", user, "update-prompt.md") if user else ROOT / "prompts/update-starter.md"
        emit({"user": user, "prompt_path": str(path), "content": path.read_text(encoding="utf-8"),
              "editable_personal_copy": user is not None})
    else:
        require(profile is not None, "Choose a personal user; baseline maintenance uses profiles.py")
        if args.command == "update":
            delta = core.loads(sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8"))
            revised, demoted = revise(profile, delta, current)
            report = {"kept_as_candidate": demoted,
                      "added_sources": sorted(revised["sources"].keys() - profile["sources"].keys()),
                      "changed_rules": {key: displayed_rule(rule, current) for key, rule in revised["rules"].items()
                                        if rule != profile["rules"].get(key)},
                      "baseline_acknowledgment": "unchanged; use sync after reviewing baseline changes"}
        else:
            if not args.write:
                report = drift(profile, current)
                affected = report["affected_replacements"]
                emit({"saved": False, "user": user, "report": report,
                      "required_reviewed_targets": sorted({t for value in affected.values() for t in value["changed"]}),
                      "blocked_local_rules": sorted(key for key, value in affected.items()
                                                    if value["missing"] or value["inactive"])})
                return
            revised, report = sync(profile, current, args.reviewed_targets)
        if args.write:
            atomic_json(profile_path(user), revised, profile, current["fingerprint"])
        emit({"saved": args.write, "user": user, "revision": revised["revision"],
              "profile_path": str(profile_path(user)), "report": report})


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        sys.exit("Personal update failed: " + str(error))
