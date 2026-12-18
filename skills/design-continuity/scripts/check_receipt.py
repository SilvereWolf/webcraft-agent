#!/usr/bin/env python3
"""Check already-observed continuity receipts; no rendering, network, or writes."""
import json
import sys
from pathlib import Path


def check(plan, observed):
    errors = []
    if not isinstance(plan, dict) or not isinstance(observed, dict):
        return ["plan and observation must be objects"]
    if not isinstance(plan.get("reference"), str) or not plan["reference"].strip():
        errors.append("plan needs a pinned reference")
    if observed.get("reference") != plan.get("reference"):
        errors.append("reference differs")
    for key in ("tokens", "variants", "screens"):
        if not isinstance(plan.get(key), dict) or not plan[key]:
            return errors + [f"plan needs nonempty {key}"]
    if not isinstance(observed.get("screens"), dict):
        return errors + ["observation needs screens"]
    actual = observed["screens"]
    expected = plan["screens"]
    for screen in sorted(actual.keys() - expected.keys()):
        errors.append(f"{screen}: unexpected screen")
    for screen, variant in expected.items():
        spec = plan["variants"].get(variant) if isinstance(variant, str) else None
        if not isinstance(spec, dict) or not spec.get("shell") or not isinstance(spec.get("grid"), dict) or not spec["grid"]:
            errors.append(f"{screen}: invalid declared variant")
            continue
        row = actual.get(screen)
        if not isinstance(row, dict):
            errors.append(f"{screen}: missing observation")
            continue
        if row.get("variant") != variant:
            errors.append(f"{screen}: variant differs")
        if row.get("shell") != spec["shell"]:
            errors.append(f"{screen}: shell differs")
        for group, values in (("tokens", plan["tokens"]), ("grid", spec["grid"])):
            found = row.get(group)
            if not isinstance(found, dict):
                errors.append(f"{screen}: missing {group}")
                continue
            for key, value in values.items():
                if key not in found or type(found[key]) is not type(value) or found[key] != value:
                    errors.append(f"{screen}: {group}.{key} differs")
            for key in sorted(found.keys() - values.keys()):
                errors.append(f"{screen}: unexpected {group}.{key}")
    return errors


def main(args):
    if len(args) != 2:
        print("usage: check_receipt.py PLAN.json OBSERVED.json", file=sys.stderr)
        return 2
    try:
        problems = check(*(json.loads(Path(arg).read_text()) for arg in args))
    except (OSError, ValueError) as error:
        print(f"unreadable receipt: {error}", file=sys.stderr)
        return 2
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print("Continuity receipt matches the plan (visual inspection not performed).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
