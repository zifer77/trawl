#!/bin/sh
# Install one repo into every supported tool (symlinks, so updating is just `git pull`).
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
for d in "$HOME/.claude/skills" "$HOME/.config/opencode/skill" "$HOME/.agents/skills"; do
  mkdir -p "$d" && ln -sfn "$SRC" "$d/trawl" && echo "linked: $d/trawl"
done
pip install -r "$SRC/requirements.txt" || echo "some dependencies failed; install them manually"
command -v playwright >/dev/null && playwright install chromium || true
echo "Other tools (Cursor/Gemini/Copilot/Codex/Aider): open this repo; AGENTS.md / GEMINI.md / .cursorrules are picked up automatically."
