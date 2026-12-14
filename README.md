# Speedx

**14 skills for Codex, Claude Code and Cursor.** Start with a Jira key, find the service that owns the behavior and review one next action. Use `$speedx` to implement and verify a change.

## Install once for all three clients

On a fresh machine with Node.js and Git, run this in a terminal.

```sh
npx -y skills add nokibuzz/speedx -g -a codex claude-code cursor -s "*" -y
```

This installs all 14 skills for your user across projects. It skips confirmation. If you already have matching skill names, use `npx skills add nokibuzz/speedx` to review the choices first. The [CLI uses telemetry](https://www.skills.sh/docs/cli). For a company device, use approved tools or the [offline option](SETUP.md#company-laptop).

Open a new chat. Use `$ticket PAY-42` in Codex or select Ticket in Claude Code or Cursor. Paste the ticket text if Jira is unavailable.

[Resume a partial task](GUIDE.md#resume-a-partial-task) · [Skills catalog](https://www.skills.sh/nokibuzz/speedx) · [Evaluations](evals/README.md)

## Try the workflow

For bare keys like `PAY-42`, choose [project setup with automatic rules](SETUP.md) **instead of** the global install. Both methods need authorized Jira access to fetch a live ticket.

| You send | The agent should do |
|---|---|
| `$ticket PAY-42` | Trace the route to the owning handler and suggest a next step without edits. |
| `$speedx Implement PAY-42 locally` | Reuse the service’s validation helper and test the boundary. |
| `$tech-debt Draft the follow-up using debt.md` | Check for duplicates and propose labels for approval. |

The default rules stay short. Only load the skill needed for the task. The installer leaves existing project guidance in place and supports removal.

## Skills

Use `$name` in Codex or the skill menu in your client. If a command conflicts with a built-in, select the Speedx entry or reference its file.

| When you need to… | Use |
|---|---|
| Finish a task and verify the result | [speedx](skills/speedx/SKILL.md) |
| Route a ticket to the right service and follow local conventions | [ticket](skills/ticket/SKILL.md) |
| Locate a handler and save verified service hints | [service-map](skills/service-map/SKILL.md) |
| Propose debt, labels and a template-based issue | [tech-debt](skills/tech-debt/SKILL.md) |
| Check mentions, comments and MR status read-only | [analyze](skills/analyze/SKILL.md) |
| Get a short answer in your language | [zm](skills/zm/SKILL.md) |
| Check model choice and effort before work | [wtu](skills/wtu/SKILL.md) |
| Turn dictation into a testable request | [brief](skills/brief/SKILL.md) |
| Answer several decisions in one turn | [decide](skills/decide/SKILL.md) |
| Accept a result or return it for a fix | [review](skills/review/SKILL.md) |
| Recheck a revision against earlier evidence | [delta](skills/delta/SKILL.md) |
| Leave verified project instructions | [harness](skills/harness/SKILL.md) |
| Turn a mistake into a regression test | [replay](skills/replay/SKILL.md) |
| Resume work in another chat | [smr](skills/smr/SKILL.md) |

## Alternative user install with linked defaults

For macOS or Linux, choose this alternative to enable short replies and a model check on every task.

```sh
mkdir -p ~/.local/share
git clone https://github.com/nokibuzz/speedx.git ~/.local/share/speedx
sh ~/.local/share/speedx/scripts/install.sh
```

The installer links the skills and [defaults](defaults/always-on.md). If Codex or Claude Code already has an instructions file, merge the defaults manually. For Cursor, paste them into **Settings → Rules → User Rules**. Start a new chat. You control the model picker. The first call already uses your selected model.

To upgrade a linked install, run `git -C ~/.local/share/speedx pull --ff-only` and rerun the installer. Use your actual checkout path. If the entire repository lives inside a skill catalog, move it outside the catalog first.

[Tests and measured results](evals/README.md) · [License](LICENSE)
