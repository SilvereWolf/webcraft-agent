#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "[sync-upstream] Fetching latest upstream snapshots into $TMP_DIR..."

clone_full() {
  local name="$1"
  local url="$2"
  git clone --depth 1 --quiet "$url" "$TMP_DIR/$name"
}

clone_full "jsmastery-skills" "https://github.com/jsmastery-pro/skills.git"
clone_full "no-ai-slop" "https://github.com/petergyang/no-ai-slop.git"
clone_full "stop-slop" "https://github.com/hardikpandya/stop-slop.git"
clone_full "skill-router" "https://github.com/Liber1917/skill-router.git"
clone_full "web-quality-skills" "https://github.com/addyosmani/web-quality-skills.git"
clone_full "senior-backend-dev" "https://github.com/codewithowais/senior-backend-dev.git"

# Sparse checkout avoids multi-MB binary calibration datasets and promo videos.
git clone --depth 1 --filter=blob:none --sparse --quiet \
  "https://github.com/wiltodelta/remove-ai-watermarks.git" \
  "$TMP_DIR/remove-ai-watermarks"
git -C "$TMP_DIR/remove-ai-watermarks" sparse-checkout set skills/remove-ai-watermarks

git clone --depth 1 --filter=blob:none --sparse --quiet \
  "https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library.git" \
  "$TMP_DIR/nano-banana-3-skills"
git -C "$TMP_DIR/nano-banana-3-skills" sparse-checkout set skills/nano-banana-parallax skills/nano-banana-live2d

# Refresh 9 JSMastery workflow skills
for s in scope audit architect develop check test document sync debug; do
  rm -rf "$SCRIPT_DIR/skills/$s"
  cp -R "$TMP_DIR/jsmastery-skills/skills/$s" "$SCRIPT_DIR/skills/$s"
done

# Refresh no-ai-slop
rm -rf "$SCRIPT_DIR/skills/no-ai-slop"
cp -R "$TMP_DIR/no-ai-slop/skills/no-ai-slop" "$SCRIPT_DIR/skills/no-ai-slop"

# Refresh stop-slop
rm -rf "$SCRIPT_DIR/skills/stop-slop"
mkdir -p "$SCRIPT_DIR/skills/stop-slop"
cp "$TMP_DIR/stop-slop/SKILL.md" "$SCRIPT_DIR/skills/stop-slop/SKILL.md"
cp -R "$TMP_DIR/stop-slop/references" "$SCRIPT_DIR/skills/stop-slop/references"

# Refresh remove-ai-watermarks skill
rm -rf "$SCRIPT_DIR/skills/remove-ai-watermarks"
cp -R "$TMP_DIR/remove-ai-watermarks/skills/remove-ai-watermarks" "$SCRIPT_DIR/skills/remove-ai-watermarks"

# Refresh 6 web-quality-skills
for s in accessibility best-practices core-web-vitals performance seo web-quality-audit; do
  rm -rf "$SCRIPT_DIR/skills/$s"
  cp -R "$TMP_DIR/web-quality-skills/skills/$s" "$SCRIPT_DIR/skills/$s"
done
if [[ -f "$SCRIPT_DIR/skills/web-quality-audit/scripts/analyze.sh" ]]; then
  chmod +x "$SCRIPT_DIR/skills/web-quality-audit/scripts/analyze.sh"
fi

# Refresh senior-backend-dev
rm -rf "$SCRIPT_DIR/skills/senior-backend-dev"
mkdir -p "$SCRIPT_DIR/skills/senior-backend-dev"
cp "$TMP_DIR/senior-backend-dev/SKILL.md" "$SCRIPT_DIR/skills/senior-backend-dev/SKILL.md"
cp -R "$TMP_DIR/senior-backend-dev/references" "$SCRIPT_DIR/skills/senior-backend-dev/references"
cp -R "$TMP_DIR/senior-backend-dev/templates" "$SCRIPT_DIR/skills/senior-backend-dev/templates"

# Note: skills/nano-banana-parallax and skills/nano-banana-live2d carry local
# zero-key adaptations (backdrop_key.mjs, clean-rgba --key-bg, manifest/uncrop),
# so like skill-router they are preserved rather than overwritten blindly.

# Update UPSTREAM_LOCK.json and warn if Liber1917/skill-router moved
python3 - "$SCRIPT_DIR" "$TMP_DIR" <<'PYEOF'
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

repo_root = Path(sys.argv[1])
tmp_root = Path(sys.argv[2])
lock_path = repo_root / "UPSTREAM_LOCK.json"
lock_data = json.loads(lock_path.read_text(encoding="utf-8"))

for entry in lock_data["upstreams"]:
    clone_dir = tmp_root / entry["id"]
    new_sha = subprocess.check_output(
        ["git", "-C", str(clone_dir), "rev-parse", "HEAD"], text=True
    ).strip()
    new_date = subprocess.check_output(
        ["git", "-C", str(clone_dir), "show", "-s", "--format=%cI", "HEAD"], text=True
    ).strip()
    old_sha = entry["commit"]
    if entry["id"] in ("skill-router", "nano-banana-3-skills") and new_sha != old_sha:
        print(
            f"[sync-upstream] NOTICE: {entry['repo']} changed "
            f"({old_sha[:12]} -> {new_sha[:12]}). "
            f"Adapted skills ({', '.join(entry['bundledSkills'])}) were preserved; review upstream changes manually."
        )
    elif new_sha != old_sha:
        print(f"[sync-upstream] Updated {entry['repo']}: {old_sha[:12]} -> {new_sha[:12]}")
    else:
        print(f"[sync-upstream] Unchanged {entry['repo']} ({new_sha[:12]})")
    entry["commit"] = new_sha
    entry["commitDate"] = new_date

lock_data["generatedAt"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
lock_path.write_text(json.dumps(lock_data, indent=2) + "\n", encoding="utf-8")
PYEOF

echo "[sync-upstream] Done. Review git diff before committing."
