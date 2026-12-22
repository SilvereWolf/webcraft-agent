"""Estimate first. Reserve an exclusive receipt before any billable request."""
import argparse
import json
import math
import shutil
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["probe", "estimate", "submit"])
    parser.add_argument("--model", default="seedance_2_0")
    parser.add_argument("--prompt")
    parser.add_argument("--reference", help="Previously uploaded reference UUID")
    parser.add_argument("--approved", action="store_true")
    parser.add_argument("--budget", type=float)
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args()
    cli = shutil.which("higgsfield")
    if not cli:
        parser.error("Install the Higgsfield CLI first")
    if args.action == "probe":
        subprocess.run([cli, "--version"], check=True)
        subprocess.run([cli, "account", "status"], stdout=subprocess.DEVNULL, check=True)
        print("Authenticated workspace available")
        return
    if not args.prompt or args.model.startswith("-"):
        parser.error("Provide a model ID and --prompt")
    params = [args.model, "--prompt", args.prompt]
    if args.model == "auto":
        params.extend(["--type", "video"])
    if args.reference:
        from uuid import UUID
        params.extend(["--image", str(UUID(args.reference))])
    if args.action == "submit":
        if not (args.approved and args.receipt and args.budget and math.isfinite(args.budget) and args.budget > 0):
            parser.error("Submission needs --approved, --budget and --receipt")
        if args.receipt.exists():
            parser.error("Receipt already exists. Reconcile this attempt before retrying.")
    quote = json.loads(subprocess.check_output([cli, "generate", "cost", *params, "--json"]))
    credits = float(quote["credits"])
    if not math.isfinite(credits) or credits < 0:
        parser.error("Invalid credit estimate")
    print(json.dumps({"model": args.model, "credits": credits}), flush=True)
    if args.action == "estimate":
        return
    if credits > args.budget:
        parser.error("Quote exceeds the remaining approved budget")
    with args.receipt.open("x") as receipt:
        print(json.dumps({"model": args.model, "quoted_credits": credits}), file=receipt, flush=True)
        subprocess.run([cli, "generate", "create", *params, "--wait", "--json"],
                       stdout=receipt, check=True)
    print("Inspect the private provider response in", args.receipt)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        raise SystemExit(f"Higgsfield exited with status {error.returncode}") from None
