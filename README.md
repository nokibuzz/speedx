# zm

Three small skills for working with coding agents:

- **zm** puts the result first, asks only questions that affect the next step, and matches the language of your request.
- **smr** saves a concise Markdown handover for your next chat.
- **wtu** checks whether the selected model and reasoning effort fit the task before substantial work.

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

`wtu` can warn and recommend a switch, but a skill cannot change the model used for its own first call. For a truly cheap first assessment, select a low-cost model before invoking it or use an external model router. Check your tool's current model picker and pricing before relying on a specific recommendation.

To update: `git -C ~/.agents/skills/zm pull`.

Inspired by the clarity principles of ASD-STE100. This skill does not claim formal STE100 compliance.
