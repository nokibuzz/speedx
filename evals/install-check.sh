#!/bin/sh
# Run from a Speedx checkout. Both configuration roots are temporary.
set -eu
root=$(pwd -P)
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
mkdir -p "$scratch/user/.claude"
printf 'existing rules\n' > "$scratch/user/.claude/CLAUDE.md"
for pass in 1 2; do
  SPEEDX_INSTALL_HOME="$scratch/user" SPEEDX_CODEX_DIR="$scratch/codex" sh scripts/install.sh >/dev/null
  for catalog in .agents .claude; do
    for skill in zm smr wtu review brief harness decide replay; do
      source_dir="$root/skills/$skill"
      if [ "$skill" = zm ]; then source_dir=$root; fi
      installed="$scratch/user/$catalog/skills/$skill"
      test -d "$installed" && cmp "$installed/SKILL.md" "$source_dir/SKILL.md"
      cmp "$installed/agents/openai.yaml" "$source_dir/agents/openai.yaml"
    done
  done
  cmp "$scratch/codex/AGENTS.md" defaults/always-on.md
  test "$(cat "$scratch/user/.claude/CLAUDE.md")" = "existing rules"
done
# An existing, unrelated directory must survive and make an incomplete install fail.
mkdir -p "$scratch/collision/.agents/skills/wtu"
touch "$scratch/collision/.agents/skills/wtu/keep"
if SPEEDX_INSTALL_HOME="$scratch/collision" SPEEDX_CODEX_DIR="$scratch/collision-codex" sh scripts/install.sh >"$scratch/log" 2>&1; then
  exit 1
fi
test -f "$scratch/collision/.agents/skills/wtu/keep"
grep -q 'wtu/SKILL.md' "$scratch/log"
printf 'Verified eight skills in both catalogs across two installs. Existing Claude rules preserved.\n'
