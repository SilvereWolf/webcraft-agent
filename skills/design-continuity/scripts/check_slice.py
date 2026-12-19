#!/usr/bin/env python3
"""Check an acceptance receipt against a separately approved slice. No code is run."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


class GateError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise GateError(message)


def named(value):
    return isinstance(value, str) and bool(value.strip())


def artifact(root, name):
    require(named(name), "missing artifact path")
    path = Path(name)
    require(not path.is_absolute() and ".." not in path.parts, "artifact outside evidence root")
    path = (root / path).resolve()
    require(root in path.parents and path.is_file() and path.stat().st_size, "missing or invalid artifact")
    return path


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def indexed(rows):
    require(isinstance(rows, list) and rows, "empty acceptance list")
    result = {}
    for row in rows:
        require(isinstance(row, dict), "invalid acceptance row")
        key = row.get("id")
        require(named(key) and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", key), "invalid criterion ID")
        require(key not in result, "duplicate criterion: " + key)
        result[key] = row
    return result


def check(spec, receipt, root, revision):
    require(isinstance(spec,dict) and isinstance(receipt,dict), "spec and receipt must be objects")
    require(all(named(spec.get(k)) for k in ("slice","goal","approval")), "missing slice, goal or approval reference")
    require(isinstance(spec.get("non_goals"),list) and all(named(t) for t in spec["non_goals"]), "declare non-goals")
    require(receipt.get("slice")==spec["slice"] and named(revision) and receipt.get("revision")==revision,
            "wrong slice or candidate revision")
    d = spec.get("decision")
    flags = ("costly_to_reverse","surprising","real_tradeoff")
    require(isinstance(d,dict) and all(isinstance(d.get(f),bool) for f in flags) and named(d.get("reason")),
            "record the architecture decision triage and why")
    if all(d[f] for f in flags) or "adr" in d or "adr_sha256" in d:
        adr = artifact(root, d.get("adr"))
        require(adr.suffix.lower() == ".md", "reference a Markdown decision record")
        require(d.get("adr_sha256") == digest(adr), "ADR missing digest or changed since approval")
    actual = indexed(receipt.get("results"))
    planned = indexed(spec.get("criteria"))
    require(planned.keys()==actual.keys(), "result IDs differ from approved scope")
    for key, criterion in planned.items():
        row = actual[key]
        require(named(criterion.get("expect")) and named(criterion.get("method")), key+": missing observation or method")
        require(row.get("method")==criterion["method"], key+": evidence method differs")
        require(row.get("outcome")=="pass", key+": not passed")
        path = artifact(root, row.get("artifact"))
        require(row.get("sha256")==digest(path), key+": artifact digest differs")


def distinct_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key: " + key)
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("evidence_root", type=Path)
    parser.add_argument("--approved-spec-sha256",required=True)
    parser.add_argument("--revision",required=True)
    args = parser.parse_args()
    try:
        # Hash and parse the same bytes; get the expected digest from the approval, not the receipt.
        raw = args.spec.read_bytes()
        pin = hashlib.sha256(raw).hexdigest()
        require(pin == args.approved_spec_sha256, "spec differs from approved revision")
        receipt = json.loads(args.receipt.read_bytes(), object_pairs_hook=distinct_keys)
        require(isinstance(receipt,dict) and receipt.get("spec_sha256")==pin, "receipt refers to a different spec")
        check(json.loads(raw, object_pairs_hook=distinct_keys),receipt,args.evidence_root.resolve(),args.revision)
    except (ValueError, OSError, RuntimeError) as e:
        print("BLOCKED:",e,file=sys.stderr)
        return 1
    print("Trace complete. Review evidence content before handoff; not a release approval.")
    return 0


if __name__=="__main__":
    sys.exit(main())
