#!/bin/sh
set -eu

repo_dir=$(CDPATH= cd "$(dirname "$0")/.." && pwd)
install_home=${SPEEDX_INSTALL_HOME:-$HOME}
codex_dir=${SPEEDX_CODEX_DIR:-${CODEX_HOME:-"$install_home/.codex"}}

link_if_free() {
  source_path=$1
  target_path=$2
  if [ -e "$target_path" ] || [ -L "$target_path" ]; then
    if [ -L "$target_path" ] && [ "$(readlink "$target_path")" = "$source_path" ]; then
      printf 'Already installed: %s\n' "$target_path"
    else
      printf 'Skipped existing file: %s\n' "$target_path"
    fi
    return
  fi
  ln -s "$source_path" "$target_path"
  printf 'Installed: %s\n' "$target_path"
}

mkdir -p "$install_home/.agents/skills" "$install_home/.claude/skills" "$codex_dir"

link_if_free "$repo_dir" "$install_home/.agents/skills/zm"
link_if_free "$repo_dir/skills/smr" "$install_home/.agents/skills/smr"
link_if_free "$repo_dir/skills/wtu" "$install_home/.agents/skills/wtu"
link_if_free "$repo_dir" "$install_home/.claude/skills/zm"
link_if_free "$repo_dir/skills/smr" "$install_home/.claude/skills/smr"
link_if_free "$repo_dir/skills/wtu" "$install_home/.claude/skills/wtu"
link_if_free "$repo_dir/defaults/always-on.md" "$codex_dir/AGENTS.md"
link_if_free "$repo_dir/defaults/always-on.md" "$install_home/.claude/CLAUDE.md"

printf '\nCursor: paste %s into Settings > Rules > User Rules.\n' "$repo_dir/defaults/always-on.md"
printf 'Start new agent sessions after installation.\n'
