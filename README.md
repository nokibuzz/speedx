# zm

A small skill for faster conversations with coding agents. It puts the result first, asks only questions that affect the next step, and matches the language of your request.

## Install

Clone the repository into the shared skills directory:

```sh
mkdir -p ~/.agents/skills ~/.claude/skills
git clone https://github.com/nokibuzz/zm.git ~/.agents/skills/zm
ln -s ~/.agents/skills/zm ~/.claude/skills/zm
```

Codex and Cursor read `~/.agents/skills/zm`. The symlink makes the same skill available to Claude Code. If the Claude path already exists, use that copy instead of creating the link. Start a new agent session after installation.

In Codex, type `$zm` with your request. In Claude Code and Cursor, invoke `/zm`. You can put `$zm` in a message there, but their native skill command is `/zm`.

To update: `git -C ~/.agents/skills/zm pull`.

Inspired by the clarity principles of ASD-STE100. This skill does not claim formal STE100 compliance.
