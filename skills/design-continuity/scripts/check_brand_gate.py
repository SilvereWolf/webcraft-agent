#!/usr/bin/env python3
"""Check a pinned project brand before design and before UI handoff."""
import argparse
import json
from pathlib import Path
import sys

from check_receipt import check as check_continuity


def present(value):
    return isinstance(value, str) and bool(value.strip())


def check(expected_product, plan, observed=None, expected_candidate=None):
    if not isinstance(plan, dict):
        return ["brand plan must be an object"]
    errors = []
    if not present(expected_product) or plan.get("product") != expected_product:
        errors.append("brand plan does not match the target product")
    for key in ("reference", "approval_record"):
        if not present(plan.get(key)):
            errors.append(f"plan needs {key}")
    if errors:
        return errors

    # A synthetic match validates the declaration only, not the pixels.
    variants = plan.get("variants")
    screens = plan.get("screens")
    if not isinstance(variants, dict) or not isinstance(screens, dict):
        return ["plan needs variants and screen states"]
    declared = {}
    for screen, variant in screens.items():
        spec = variants.get(variant) if isinstance(variant, str) else None
        if not present(screen) or not present(variant) or not isinstance(spec, dict):
            return ["plan contains an invalid screen or variant"]
        declared[screen] = {"variant": variant, "shell": spec.get("shell"),
                            "grid": spec.get("grid"), "tokens": plan.get("tokens")}
    errors.extend(check_continuity(plan, {"reference": plan["reference"], "screens": declared}))
    if observed is None and expected_candidate is None:
        return errors
    if not present(expected_candidate):
        errors.append("handoff needs the exact candidate identity")
    if not isinstance(observed, dict):
        return errors + ["handoff needs rendered evidence"]
    for key, value in (("product", expected_product), ("approval_record", plan["approval_record"]),
                       ("kind", "rendered"), ("candidate", expected_candidate)):
        if observed.get(key) != value:
            errors.append(f"evidence {key} differs")
    review = observed.get("visual_review")
    if not isinstance(review, dict) or review.get("decision") != "pass" or not present(review.get("record")):
        errors.append("handoff needs a passed visual review record")
    rendered = observed.get("screens")
    if isinstance(rendered, dict):
        for screen in screens:
            row = rendered.get(screen)
            if not isinstance(row, dict) or not present(row.get("capture")):
                errors.append(f"{screen}: missing rendered capture")
    return errors + check_continuity(plan, observed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--product", required=True, help="target project identity, independent of the plan")
    parser.add_argument("plan", type=Path)
    parser.add_argument("--candidate", help="exact tested build or commit")
    parser.add_argument("--evidence", type=Path, help="render receipt for handoff")
    args = parser.parse_args()
    if (args.candidate is None) != (args.evidence is None):
        parser.error("--candidate and --evidence must be supplied together")
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        evidence = json.loads(args.evidence.read_text(encoding="utf-8")) if args.evidence else None
    except (OSError, ValueError) as error:
        print(f"unreadable brand receipt: {error}", file=sys.stderr)
        return 2
    errors = check(args.product, plan, evidence, args.candidate)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Brand handoff receipt matches; no independent visual inspection performed."
          if args.evidence else "Brand plan matches the target project; rendered review still required.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
