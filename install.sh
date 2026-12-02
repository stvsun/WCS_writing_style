#!/usr/bin/env bash
# Install or update both `waiching-sun-writing` and `cmame-manuscript-critic` globally for:
#   1. Google Antigravity (~/.gemini/config/plugins/waiching-sun-writing)
#   2. Claude Code        (~/.claude/skills/)
#   3. OpenAI Codex       (~/.codex/skills/)

set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS=("waiching-sun-writing" "cmame-manuscript-critic")

AGY_PLUGIN_DIR="${HOME}/.gemini/config/plugins/waiching-sun-writing"
AGY_LEGACY_SKILL="${HOME}/.gemini/config/skills/waiching-sun-writing"

# Purge any stale Python bytecode before syncing
find "${REPO_DIR}/skills" -type d -name '__pycache__' -exec rm -rf {} + 2>/dev/null || true
find "${REPO_DIR}/skills" -type f \( -name '*.pyc' -o -name '*.pyo' \) -delete 2>/dev/null || true

chmod +x "${REPO_DIR}/skills/waiching-sun-writing/scripts/"*.py

echo "==> [1/3] Installing plugin for Google Antigravity (${AGY_PLUGIN_DIR})..."
if [ -L "${AGY_LEGACY_SKILL}" ] || [ -e "${AGY_LEGACY_SKILL}" ]; then
  rm -rf "${AGY_LEGACY_SKILL}"
fi
mkdir -p "${AGY_PLUGIN_DIR}"
rsync -a --delete \
  --exclude '.git' \
  --exclude '.agents' \
  --exclude '__pycache__' \
  --exclude '*.pyc' \
  "${REPO_DIR}/plugin.json" \
  "${REPO_DIR}/README.md" \
  "${REPO_DIR}/LICENSE" \
  "${REPO_DIR}/assets" \
  "${REPO_DIR}/agents" \
  "${REPO_DIR}/skills" \
  "${AGY_PLUGIN_DIR}/"
find "${AGY_PLUGIN_DIR}" -type d -name '__pycache__' -exec rm -rf {} + 2>/dev/null || true

for SKILL_NAME in "${SKILLS[@]}"; do
  SRC="${REPO_DIR}/skills/${SKILL_NAME}"
  CLAUDE_DST="${HOME}/.claude/skills/${SKILL_NAME}"
  CODEX_DST="${HOME}/.codex/skills/${SKILL_NAME}"

  echo "==> [2/3] Installing '${SKILL_NAME}' for Claude Code (${CLAUDE_DST})..."
  mkdir -p "${HOME}/.claude/skills"
  [ -L "${CLAUDE_DST}" ] && rm -f "${CLAUDE_DST}"
  mkdir -p "${CLAUDE_DST}"
  rsync -a --delete --exclude '__pycache__' --exclude '*.pyc' "${SRC}/" "${CLAUDE_DST}/"

  echo "==> [3/3] Installing '${SKILL_NAME}' for OpenAI Codex (${CODEX_DST})..."
  mkdir -p "${HOME}/.codex/skills"
  [ -L "${CODEX_DST}" ] && rm -f "${CODEX_DST}"
  mkdir -p "${CODEX_DST}"
  rsync -a --delete --exclude '__pycache__' --exclude '*.pyc' "${SRC}/" "${CODEX_DST}/"
done

echo ""
echo "Success! Installed 'waiching-sun-writing' and 'cmame-manuscript-critic' globally for Antigravity, Claude Code, and Codex."
