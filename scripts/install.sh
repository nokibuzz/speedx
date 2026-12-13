#!/bin/sh
set -eu

repo_dir=$(CDPATH= cd "$(dirname "$0")/.." && pwd -P)
install_home=${SPEEDX_INSTALL_HOME:-$HOME}
codex_dir=${SPEEDX_CODEX_DIR:-${CODEX_HOME:-"$install_home/.codex"}}
shared="$install_home/.agents/skills"
claude="$install_home/.claude/skills"
for catalog in "$shared" "$claude"; do
  if [ ! -L "$catalog/zm" ] && [ "$catalog/zm" -ef "$repo_dir" ]; then
    printf 'Move the legacy checkout outside %s and rerun this installer.\n' "$catalog" >&2
    exit 1
  fi
done
mkdir -p "$shared" "$claude" "$codex_dir"

link_if_free() {
  if [ -e "$2" ] || [ -L "$2" ]; then
    if [ "$2" -ef "$1" ]; then
      printf 'Already installed: %s\n' "$2"
    else
      printf 'Skipped existing file: %s\n' "$2"
    fi
    return
  fi
  ln -s "$1" "$2"
  printf 'Installed: %s\n' "$2"
}

# Early versions linked zm to the checkout and other skills through zm.
# Move dependent links first. Only change links that resolve to this checkout.
for catalog in "$shared" "$claude"; do
  for path in "$repo_dir"/skills/*/SKILL.md; do
    source_dir=${path%/*}
    name=${source_dir##*/}
    target="$catalog/$name"
    if [ -L "$target" ] && [ "$target" -ef "$source_dir" ]; then
      case "$(readlink "$target")" in
        */zm/skills/*) unlink "$target" ;;
      esac
    fi
  done
done

for catalog in "$shared" "$claude"; do
  if [ -L "$catalog/zm" ] && [ "$catalog/zm" -ef "$repo_dir" ]; then
    unlink "$catalog/zm"
  fi
  for path in "$repo_dir"/skills/*/SKILL.md; do
    source_dir=${path%/*}
    name=${source_dir##*/}
    target="$catalog/$name"
    if [ "$target" -ef "$repo_dir" ]; then
      printf 'Move the legacy checkout outside %s and rerun this installer.\n' "$catalog" >&2
      exit 1
    fi
    link_if_free "$source_dir" "$target"
    if [ ! -f "$target/SKILL.md" ] || [ ! -r "$target/SKILL.md" ]; then
      printf 'Incomplete installation: missing or unreadable %s/SKILL.md. Resolve the conflict and retry.\n' "$target" >&2
      exit 1
    fi
    if ! cmp -s "$source_dir/SKILL.md" "$target/SKILL.md" ||
       ! cmp -s "$source_dir/agents/openai.yaml" "$target/agents/openai.yaml" ||
       { [ -f "$source_dir/scripts/read_handles.py" ] &&
         ! cmp -s "$source_dir/scripts/read_handles.py" "$target/scripts/read_handles.py"; }; then
      printf 'Different skill at %s. Keep it or move it before retrying.\n' "$target" >&2
      exit 1
    fi
  done
done

link_if_free "$repo_dir/defaults/always-on.md" "$codex_dir/AGENTS.md"
link_if_free "$repo_dir/defaults/always-on.md" "$install_home/.claude/CLAUDE.md"
printf '\nCursor: paste %s into Settings > Rules > User Rules.\n' "$repo_dir/defaults/always-on.md"
printf 'Start new agent sessions after installation.\n'
