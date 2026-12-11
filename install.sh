#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_NAME="webcraft-agent"

TARGET="all"
MODE="symlink"
INSTALL_CLI=false
FORCE=false
UNINSTALL=false
DRY_RUN=false

usage() {
  cat <<'EOF'
Usage: ./install.sh [OPTIONS]

Install or uninstall webcraft-agent across Antigravity, Claude Code, and ~/.agents.

Options:
  --target <all|antigravity|claude|agents>  Install target (default: all)
  --mode <symlink|copy>                     Install mode (default: symlink)
  --install-cli                             Install lightweight remove-ai-watermarks[visible] CLI
  --force                                   Replace existing destination files or skills
  --uninstall                               Remove installed webcraft-agent files/links
  --dry-run                                 Print actions without modifying the filesystem
  -h, --help                                Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      TARGET="${2:-}"
      shift 2
      ;;
    --mode)
      MODE="${2:-}"
      shift 2
      ;;
    --install-cli)
      INSTALL_CLI=true
      shift
      ;;
    --force)
      FORCE=true
      shift
      ;;
    --uninstall)
      UNINSTALL=true
      shift
      ;;
    --dry-run)
      DRY_RUN=true
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

case "$TARGET" in
  all|antigravity|claude|agents) ;;
  *)
    echo "Invalid --target '$TARGET'. Expected all|antigravity|claude|agents." >&2
    exit 1
    ;;
esac

case "$MODE" in
  symlink|copy) ;;
  *)
    echo "Invalid --mode '$MODE'. Expected symlink|copy." >&2
    exit 1
    ;;
esac

log() {
  echo "[webcraft-install] $*"
}

run_cmd() {
  if [[ "$DRY_RUN" == true ]]; then
    echo "[dry-run] $*"
  else
    "$@"
  fi
}

install_item() {
  local src="$1"
  local dst="$2"
  local label="$3"

  if [[ -e "$dst" || -L "$dst" ]]; then
    if [[ "$FORCE" == true ]]; then
      run_cmd rm -rf "$dst"
    else
      log "Skipped $label (already exists at $dst; pass --force to replace)"
      return 0
    fi
  fi

  run_cmd mkdir -p "$(dirname "$dst")"
  if [[ "$MODE" == "symlink" ]]; then
    run_cmd ln -s "$src" "$dst"
    log "Linked $label -> $dst"
  else
    if [[ -d "$src" ]]; then
      run_cmd mkdir -p "$dst"
      if command -v rsync >/dev/null 2>&1; then
        run_cmd rsync -a --exclude='.git' --exclude='__pycache__' --exclude='.pytest_cache' --exclude='.DS_Store' "$src/" "$dst/"
      else
        run_cmd cp -R "$src/." "$dst/"
        run_cmd rm -rf "$dst/.git" "$dst/.DS_Store"
      fi
    else
      run_cmd cp "$src" "$dst"
    fi
    log "Copied $label -> $dst"
  fi
}

remove_item() {
  local dst="$1"
  local expected_prefix="$2"
  local label="$3"

  if [[ -L "$dst" ]]; then
    local target_path
    target_path="$(readlink "$dst")"
    if [[ "$FORCE" == true || "$target_path" == "$expected_prefix"* || "$dst" == *"/$PLUGIN_NAME"* ]]; then
      run_cmd rm -f "$dst"
      log "Removed symlink $label ($dst)"
    else
      log "Left untouched $label ($dst points elsewhere: $target_path)"
    fi
  elif [[ -e "$dst" ]]; then
    if [[ "$FORCE" == true || "$dst" == *"/$PLUGIN_NAME"* ]]; then
      run_cmd rm -rf "$dst"
      log "Removed $label ($dst)"
    else
      log "Left untouched $label ($dst is a user-managed path; pass --force to remove)"
    fi
  fi
}

install_antigravity() {
  local dst="$HOME/.gemini/config/plugins/$PLUGIN_NAME"
  if [[ "$UNINSTALL" == true ]]; then
    remove_item "$dst" "$SCRIPT_DIR" "Antigravity plugin"
  else
    install_item "$PLUGIN_NAME_SRC" "$dst" "Antigravity plugin"
  fi
}

install_claude() {
  local agent_dst="$HOME/.claude/agents/$PLUGIN_NAME.md"
  local skills_dir="$HOME/.claude/skills"

  if [[ "$UNINSTALL" == true ]]; then
    remove_item "$agent_dst" "$SCRIPT_DIR" "Claude Code agent"
    for skill_path in "$SCRIPT_DIR"/skills/*; do
      local skill_name
      skill_name="$(basename "$skill_path")"
      remove_item "$skills_dir/$skill_name" "$SCRIPT_DIR" "Claude skill ($skill_name)"
    done
  else
    install_item "$SCRIPT_DIR/adapters/claude-code/$PLUGIN_NAME.md" "$agent_dst" "Claude Code agent"
    for skill_path in "$SCRIPT_DIR"/skills/*; do
      local skill_name
      skill_name="$(basename "$skill_path")"
      install_item "$skill_path" "$skills_dir/$skill_name" "Claude skill ($skill_name)"
    done
  fi
}

install_agents_global() {
  local skills_dir="$HOME/.agents/skills"
  if [[ "$UNINSTALL" == true ]]; then
    for skill_path in "$SCRIPT_DIR"/skills/*; do
      local skill_name
      skill_name="$(basename "$skill_path")"
      remove_item "$skills_dir/$skill_name" "$SCRIPT_DIR" ".agents skill ($skill_name)"
    done
  else
    for skill_path in "$SCRIPT_DIR"/skills/*; do
      local skill_name
      skill_name="$(basename "$skill_path")"
      install_item "$skill_path" "$skills_dir/$skill_name" ".agents skill ($skill_name)"
    done
  fi
}

install_watermark_cli() {
  if command -v uv >/dev/null 2>&1; then
    log "Installing lightweight remove-ai-watermarks[visible] CLI with uv..."
    if [[ "$DRY_RUN" == true ]]; then
      echo "[dry-run] uv tool install --force \"remove-ai-watermarks[visible]\""
    else
      if ! uv tool install --force "remove-ai-watermarks[visible]"; then
        log "Retrying with Python 3.12 via uv..."
        uv tool install --force --python 3.12 "remove-ai-watermarks[visible]"
      fi
    fi
  elif command -v pipx >/dev/null 2>&1; then
    run_cmd pipx install --force "remove-ai-watermarks[visible]"
  elif command -v python3 >/dev/null 2>&1; then
    run_cmd python3 -m pip install --upgrade "remove-ai-watermarks[visible]"
  else
    echo "Error: need uv, pipx, or python3 to install remove-ai-watermarks." >&2
    exit 1
  fi
}

PLUGIN_NAME_SRC="$SCRIPT_DIR"

if [[ "$TARGET" == "all" || "$TARGET" == "antigravity" ]]; then
  install_antigravity
fi

if [[ "$TARGET" == "all" || "$TARGET" == "claude" ]]; then
  install_claude
fi

if [[ "$TARGET" == "all" || "$TARGET" == "agents" ]]; then
  install_agents_global
fi

if [[ "$INSTALL_CLI" == true && "$UNINSTALL" == false ]]; then
  install_watermark_cli
fi

log "Done."
