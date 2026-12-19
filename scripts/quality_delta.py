"""Read two Lighthouse JSON files, returning compact, attributable lab changes."""

import hashlib
import json
import math
import sys
from pathlib import Path
from urllib.parse import urlsplit


LIMIT = 24 * 1024 * 1024
CATEGORIES = ("performance", "accessibility", "best-practices", "seo")
AUDITS = {"lcpMs": "largest-contentful-paint", "cls": "cumulative-layout-shift",
          "transferBytes": "total-byte-weight"}


def read_report(path):
    if not Path(path).is_file():
        raise ValueError("expected a regular file")
    with Path(path).open("rb") as stream:
        raw = stream.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise ValueError("input too large")
    report = json.loads(raw)
    if not isinstance(report, dict) or report.get("runtimeError"):
        raise ValueError("unusable report")
    return report, {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def scope(report):
    # Compare exact destinations locally. Do not emit URLs, headers or query strings.
    url = report.get("finalDisplayedUrl") or report.get("finalUrl")
    if not isinstance(url, str) or urlsplit(url).scheme not in {"https", "http"} or not urlsplit(url).hostname:
        raise ValueError("missing destination")
    settings = report.get("configSettings")
    version = report.get("lighthouseVersion")
    if not isinstance(settings, dict) or not isinstance(version, str) or not version.strip():
        raise ValueError("missing profile")
    if settings.get("formFactor") not in ("desktop", "mobile") or settings.get("throttlingMethod") not in (
        "simulate", "devtools", "provided"
    ):
        raise ValueError("invalid test profile")
    profile = {key: settings.get(key) for key in (
        "formFactor", "throttlingMethod", "throttling", "screenEmulation", "emulatedUserAgent",
        "disableStorageReset", "locale", "extraHeaders"
    )}
    return url, version, profile


def measurements(report):
    values = {}
    for key in (*CATEGORIES, *AUDITS):
        category = key in CATEGORIES
        group = report.get("categories" if category else "audits")
        node = group.get(AUDITS.get(key, key)) if isinstance(group, dict) else None
        value = node.get("score" if category else "numericValue") if isinstance(node, dict) else None
        if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
            continue
        if category and value > 1:
            continue
        if key == "transferBytes" and int(value) != value:
            continue
        values[key] = value * 100 if category else value
    return values


def compare(before, after):
    result = {"source": {}, "gaps": [], "changes": {}}
    profiles = []
    values = []
    for side, path in (("before", before), ("after", after)):
        try:
            report, source = read_report(path)
            result["source"][side] = source
            profiles.append(scope(report))
            values.append(measurements(report))
        except (OSError, ValueError, RecursionError, OverflowError):
            result["gaps"].append(side + ": unreadable, oversized or invalid report/profile")
    if result["gaps"]:
        return result
    if profiles[0] != profiles[1]:
        result["gaps"].append("Destination, Lighthouse version or test settings differ")
        return result
    result["formFactor"] = profiles[0][2]["formFactor"]
    for key in (*CATEGORIES, *AUDITS):
        if any(key not in item for item in values):
            missing = [side for side, item in zip(("before", "after"), values) if key not in item]
            result["gaps"].append(key + " unavailable in " + " and ".join(missing))
            continue
        a, b = [item[key] for item in values]
        result["changes"][key] = {"before": a, "after": b, "delta": round(b - a, 6)}
    return result


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python3 scripts/quality_delta.py BEFORE.json AFTER.json")
    output = compare(*sys.argv[1:])
    print(json.dumps(output, allow_nan=False, separators=(",", ":")))
    sys.exit(1 if output["gaps"] else 0)
