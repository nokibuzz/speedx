# zm

Three small skills for working with coding agents:

- **[zm](SKILL.md)** puts the result first, asks only questions that affect the next step, and matches the language of your request. This original skill lives at the repository root.
- **[smr](skills/smr/SKILL.md)** saves a concise Markdown handover for your next chat.
- **[wtu](skills/wtu/SKILL.md)** checks whether the selected model and reasoning effort fit the task before substantial work.

## Install

Clone the repository into the shared skills directory:

```sh
mkdir -p ~/.agents/skills ~/.claude/skills
git clone https://github.com/nokibuzz/zm.git ~/.agents/skills/zm
ln -s ~/.agents/skills/zm/skills/smr ~/.agents/skills/smr
ln -s ~/.agents/skills/zm/skills/wtu ~/.agents/skills/wtu
ln -s ~/.agents/skills/zm ~/.claude/skills/zm
ln -s ~/.agents/skills/smr ~/.claude/skills/smr
ln -s ~/.agents/skills/wtu ~/.claude/skills/wtu
```

Codex and Cursor read `~/.agents/skills/`. The Claude symlinks make all three skills available to Claude Code. If a destination already exists, keep that copy instead of creating the link. Start a new agent session after installation.

In Codex, type `$zm`, `$smr`, or `$wtu`. In Claude Code and Cursor, invoke `/zm`, `/smr`, or `/wtu`. `smr` writes a handover under `~/.zm/handovers/` and gives you a prompt for the new chat.

`wtu` pauses before the task when the selected model or effort clearly mismatches it. You can switch models or explicitly continue. A skill cannot change the model used for its own first call. Check your tool's current model picker and pricing before relying on a specific recommendation.

## Make zm and wtu automatic

Use the short [always-on rule](defaults/always-on.md) so you do not have to invoke both skills on every prompt. For Codex and Claude Code, link it to their user-level instruction files:

```sh
mkdir -p "${CODEX_HOME:-$HOME/.codex}" ~/.claude
ln -s ~/.agents/skills/zm/defaults/always-on.md "${CODEX_HOME:-$HOME/.codex}/AGENTS.md"
ln -s ~/.agents/skills/zm/defaults/always-on.md ~/.claude/CLAUDE.md
```

If either instruction file already exists, add the rule to that file instead of replacing it. In Cursor, paste the contents of `defaults/always-on.md` into **Cursor Settings → Rules → User Rules**. Start a new chat to test the defaults. The original skills remain available for explicit use.

To update: `git -C ~/.agents/skills/zm pull`.

Inspired by the clarity principles of ASD-STE100. This skill does not claim formal STE100 compliance.
