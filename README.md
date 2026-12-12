# zm

Two small skills for working with coding agents:

- **zm** puts the result first, asks only questions that affect the next step, and matches the language of your request.
- **smr** saves a concise Markdown handover for your next chat.

## Install

Clone the repository into the shared skills directory:

```sh
mkdir -p ~/.agents/skills ~/.claude/skills
git clone https://github.com/nokibuzz/zm.git ~/.agents/skills/zm
ln -s ~/.agents/skills/zm/skills/smr ~/.agents/skills/smr
ln -s ~/.agents/skills/zm ~/.claude/skills/zm
ln -s ~/.agents/skills/smr ~/.claude/skills/smr
```

Codex and Cursor read `~/.agents/skills/`. The Claude symlinks make both skills available to Claude Code. If a destination already exists, keep that copy instead of creating the link. Start a new agent session after installation.

In Codex, type `$zm` or `$smr`. In Claude Code and Cursor, invoke `/zm` or `/smr`. `smr` writes a handover under `~/.zm/handovers/` and gives you a prompt for the new chat.

To update: `git -C ~/.agents/skills/zm pull`.

Inspired by the clarity principles of ASD-STE100. This skill does not claim formal STE100 compliance.
