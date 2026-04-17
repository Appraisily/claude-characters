#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
CODEX_HOME="${CODEX_HOME:-${HOME}/.codex}"
DEST_DIR="${CODEX_HOME}/skills/claude-characters"

mkdir -p "${CODEX_HOME}/skills"
mkdir -p "${DEST_DIR}"

rsync -a --delete \
  --exclude '.git/' \
  --exclude '.DS_Store' \
  "${SKILL_DIR}/" "${DEST_DIR}/"

printf 'Installed claude-characters to %s\n' "${DEST_DIR}"
