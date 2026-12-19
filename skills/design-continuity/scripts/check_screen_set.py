#!/usr/bin/env python3
"""Verify flow coverage, navigation and visual review receipts. Does not render a UI."""
import argparse
import json
from pathlib import Path
import re
import sys

from check_brand_gate import check as check_brand, present


def artifact(root, name, image=False):
    """Only nonempty, project-supplied local artifacts inside the receipt folder."""
    if not present(name) or Path(name).is_absolute():
        return None
    try:
        path = (root / name).resolve()
        path.relative_to(root.resolve())
        if not path.is_file() or path.stat().st_size == 0:
            return None
        if image:
            with path.open("rb") as stream:
                header = stream.read(8)
            if not (header == b"\x89PNG\r\n\x1a\n" or header.startswith(b"\xff\xd8\xff")):
                return None
        return path
    except (OSError, ValueError, RuntimeError):
        return None


def verify(product, inventory, plan, pre_id, pre, pre_root, final_id=None,
           final=None, final_root=None):
    if not isinstance(inventory, dict) or inventory.get("product") != product:
        return ["approved flow inventory does not match target product"]
    if any(not present(inventory.get(k)) for k in ("source", "approval_record", "theme", "components")):
        return ["inventory needs flow revision, approval, shared theme and component-source identifiers"]
    rows = inventory.get("rows")
    if not isinstance(rows, list) or not rows:
        return ["inventory needs expected states derived from the approved flow"]
    expected = set()
    for row in rows:
        if not isinstance(row, dict):
            return ["expected row must be an object"]
        parts = [row.get(k) for k in ("screen", "state", "size", "role")]
        if not all(isinstance(x, str) and re.fullmatch(r"[a-z0-9][a-z0-9._-]*", x) for x in parts):
            return ["expected row needs separate screen, state, size and role slugs"]
        key = "/".join(parts)
        if key in expected:
            return [f"{key}: duplicate inventory row"]
        expected.add(key)
    if not isinstance(plan, dict) or not isinstance(plan.get("screens"), dict):
        return ["invalid brand plan"]
    if set(plan["screens"]) != expected:
        delta = sorted(set(plan["screens"]) ^ expected)
        return ["brand plan differs from approved flow inventory: " + ", ".join(delta)]

    def phase(stage, candidate, receipt, root):
        if not isinstance(receipt, dict) or root is None or not present(candidate):
            return [f"{stage}: exact candidate and review evidence are required"], set()
        errors = check_brand(product, plan, receipt, candidate)
        if receipt.get("phase") != stage:
            errors.append(f"{stage}: wrong receipt stage")
        for field, inv in (("flow_source", "source"), ("flow_approval", "approval_record")):
            if receipt.get(field) != inventory[inv]:
                errors.append(f"{stage}: {field} differs from approved flow")
        paths = set()
        trace = artifact(root, receipt.get("navigation_trace"))
        if trace is None:
            errors.append(f"{stage}: missing navigation trace")
        else:
            paths.add(trace)
        observed = receipt.get("screens")
        if not isinstance(observed, dict):
            return errors, paths
        for key in sorted(expected):
            row = observed.get(key)
            if not isinstance(row, dict):
                continue  # check_brand already reported the absent row
            if row.get("reached") is not True or row.get("render_status") != "pass":
                errors.append(f"{stage}: {key} not reached and successfully rendered")
            if any(row.get(k) != inventory[k] for k in ("theme", "components")):
                errors.append(f"{stage}: {key} shared theme or component source differs")
            capture = artifact(root, row.get("capture"), image=True)
            if capture is None or capture in paths:
                errors.append(f"{stage}: {key} needs a distinct rendered PNG or JPEG")
            else:
                paths.add(capture)
        return errors, paths

    errors, pre_paths = phase("prewire", pre_id, pre, pre_root)
    if final_id is None and final is None and final_root is None:
        return errors
    issues, final_paths = phase("final", final_id, final, final_root)
    errors.extend(issues)
    if pre_id == final_id or pre_paths & final_paths:
        errors.append("final review must use a distinct exact build and freshly captured artifacts")
    if isinstance(pre, dict) and isinstance(final, dict):
        a, b = pre.get("visual_review"), final.get("visual_review")
        if isinstance(a, dict) and isinstance(b, dict) and a.get("record") == b.get("record"):
            errors.append("final candidate needs its own visual review")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--product", required=True)
    parser.add_argument("--inventory", required=True, type=Path)
    parser.add_argument("--plan", required=True, type=Path)
    for stage in ("prewire", "final"):
        parser.add_argument(f"--{stage}-id", required=stage == "prewire")
        parser.add_argument(f"--{stage}", type=Path, required=stage == "prewire")
    args = parser.parse_args()
    if (args.final is None) != (args.final_id is None):
        parser.error("--final-id and --final must appear together")
    def load(path):
        return json.loads(path.read_text(encoding="utf-8"))
    try:
        errors = verify(args.product, load(args.inventory), load(args.plan),
                        args.prewire_id, load(args.prewire), args.prewire.parent,
                        args.final_id, load(args.final) if args.final else None,
                        args.final.parent if args.final else None)
    except (OSError, ValueError) as error:
        print(f"unreadable visual review: {error}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(("Final" if args.final else "Prewire") + " receipt matches. Not independent pixel or approval proof.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
