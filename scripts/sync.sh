#!/usr/bin/env bash
# Sync skills and shared tools from this repo to local agent directories.
# Usage: ./scripts/sync.sh [--dry-run]
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DRY_RUN=0
if [[ "${1:-}" == "--dry-run" ]]; then
  DRY_RUN=1
fi

sync_dir() {
  local src="$1"
  local dst="$2"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[dry-run] sync $src -> $dst"
    return
  fi
  mkdir -p "$dst"
  rsync -a --delete --exclude '__pycache__' --exclude '.pytest_cache' "$src/" "$dst/"
  echo "synced: $dst"
}

for skill in ambition blind-council; do
  src="$ROOT/skills/$skill"
  sync_dir "$src" "$HOME/.claude/skills/$skill"
  if [[ -d "$HOME/.codex/skills" ]]; then
    sync_dir "$src" "$HOME/.codex/skills/$skill"
  fi
  if [[ -d "$HOME/.gemini/config/plugins/migrated-settings/skills" ]]; then
    sync_dir "$src" "$HOME/.gemini/config/plugins/migrated-settings/skills/$skill"
  fi
done

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "[dry-run] copy $ROOT/shared/briefs/ambition-lens.md -> $HOME/.claude/brif/ambition-mercek.md"
  echo "[dry-run] copy $ROOT/shared/learning/ogren.py -> $HOME/.claude/ogrenme/ogren.py"
else
  mkdir -p "$HOME/.claude/brif" "$HOME/.claude/ogrenme"
  cp "$ROOT/shared/briefs/ambition-lens.md" "$HOME/.claude/brif/ambition-mercek.md"
  cp "$ROOT/shared/learning/ogren.py" "$HOME/.claude/ogrenme/ogren.py"
  cp "$ROOT/shared/learning/test_ogren.py" "$HOME/.claude/ogrenme/test_ogren.py"
  chmod +x "$HOME/.claude/ogrenme/ogren.py"
  if [[ ! -f "$HOME/.claude/ogrenme/ogrenme.toml" ]]; then
    cp "$ROOT/shared/learning/ogrenme.example.toml" "$HOME/.claude/ogrenme/ogrenme.toml"
    echo "initialized: $HOME/.claude/ogrenme/ogrenme.toml"
  fi
  echo "synced shared brief & learning script."
fi
