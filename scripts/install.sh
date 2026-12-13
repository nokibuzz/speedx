#!/bin/sh
set -eu

repo_dir=$(CDPATH= cd "$(dirname "$0")/.." && pwd)
install_home=${SPEEDX_INSTALL_HOME:-$HOME}
codex_dir=${SPEEDX_CODEX_DIR:-${CODEX_HOME:-"$install_home/.codex"}}

link_if_free() {
  source_path=$1
  target_path=$2
  if [ -e "$target_path" ] || [ -L "$target_path" ]; then
    if [ "$target_path" -ef "$source_path" ]; then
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

for skill in zm smr wtu review brief harness decide replay; do
  skill_dir="$repo_dir/skills/$skill"
  if [ "$skill" = zm ]; then skill_dir="$repo_dir"; fi
  for catalog in .agents .claude; do
    destination="$install_home/$catalog/skills/$skill"
    link_if_free "$skill_dir" "$destination"
    if [ ! -f "$destination/SKILL.md" ] || [ ! -r "$destination/SKILL.md" ]; then
      printf 'Incomplete installation: missing or unreadable %s/SKILL.md. Resolve the conflict and retry.\n' "$destination" >&2
      exit 1
    fi
  done
done
link_if_free "$repo_dir/defaults/always-on.md" "$codex_dir/AGENTS.md"
link_if_free "$repo_dir/defaults/always-on.md" "$install_home/.claude/CLAUDE.md"

printf '\nCursor: paste %s into Settings > Rules > User Rules.\n' "$repo_dir/defaults/always-on.md"
printf 'Start new agent sessions after installation.\n'
