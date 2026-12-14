#!/bin/sh
# Run from a Speedx checkout. Both configuration roots are temporary.
set -eu
root=$(pwd -P)
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
mkdir -p "$scratch/user/.claude"
printf 'existing rules\n' > "$scratch/user/.claude/CLAUDE.md"
# Simulate the old root skill and its dependent links.
mkdir -p "$scratch/user/.agents/skills" "$scratch/user/.claude/skills"
ln -s "$root" "$scratch/user/.agents/skills/zm"
ln -s "$scratch/user/.agents/skills/zm/skills/smr" "$scratch/user/.agents/skills/smr"
ln -s "$scratch/user/.agents/skills/zm" "$scratch/user/.claude/skills/zm"
ln -s "$scratch/user/.agents/skills/smr" "$scratch/user/.claude/skills/smr"
for pass in 1 2; do
  SPEEDX_INSTALL_HOME="$scratch/user" SPEEDX_CODEX_DIR="$scratch/codex" sh scripts/install.sh >/dev/null
  for catalog in .agents .claude; do
    for skill in zm smr wtu review brief harness decide replay speedx delta analyze ticket service-map tech-debt; do
      source_dir="$root/skills/$skill"
      installed="$scratch/user/$catalog/skills/$skill"
      test -d "$installed" && cmp "$installed/SKILL.md" "$source_dir/SKILL.md"
      cmp "$installed/agents/openai.yaml" "$source_dir/agents/openai.yaml"
    done
  done
  cmp "$scratch/user/.agents/skills/brief/scripts/read_handles.py" "$root/skills/brief/scripts/read_handles.py"
  cmp "$scratch/user/.agents/skills/ticket/scripts/locate.py" "$root/skills/ticket/scripts/locate.py"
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
# Do not change an unrelated symlink, even if it points to another valid skill.
mkdir -p "$scratch/other/.agents/skills"
ln -s "$root/skills/smr" "$scratch/other/.agents/skills/zm"
if SPEEDX_INSTALL_HOME="$scratch/other" SPEEDX_CODEX_DIR="$scratch/other-codex" sh scripts/install.sh >"$scratch/log" 2>&1; then
  exit 1
fi
test "$(readlink "$scratch/other/.agents/skills/zm")" = "$root/skills/smr"
grep -q 'Different skill' "$scratch/log"
printf 'Verified fourteen skills in both catalogs across two installs. Existing Claude rules preserved.\n'
