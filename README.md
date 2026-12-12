# Speedx

Speedx is a set of agent skills that makes human review less of a bottleneck. It shortens routine exchanges, keeps context between chats, and checks whether a task needs the selected model and reasoning effort.

| Skill | Purpose |
|---|---|
| [zm](SKILL.md) | Concise replies in the language of your request. |
| [smr](skills/smr/SKILL.md) | A Markdown handover for the next chat. |
| [wtu](skills/wtu/SKILL.md) | Model and reasoning preflight before task work. |

## Install on another computer

On macOS or Linux, with Git installed:

```sh
mkdir -p ~/.local/share
git clone https://github.com/nokibuzz/speedx.git ~/.local/share/speedx
sh ~/.local/share/speedx/scripts/install.sh
```

The installer links the skills for Codex, Claude Code, and Cursor. It also enables the short [always-on rule](defaults/always-on.md) for Codex and Claude Code. It keeps existing files untouched; if it reports a skipped `AGENTS.md` or `CLAUDE.md`, add the rule to that file manually. For Cursor, paste the rule into **Settings → Rules → User Rules**. Start a new chat after installation.

The always-on rule applies `zm` and `wtu` behavior to each new task. You can still call the full skills: `$zm`, `$smr`, `$wtu` in Codex or `/zm`, `/smr`, `/wtu` in Claude Code and Cursor. A skill cannot change the model used for its own first call.

Update with `git -C ~/.local/share/speedx pull`.

Inspired by the clarity principles of ASD-STE100; no formal compliance is claimed.
