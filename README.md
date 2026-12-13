# Speedx

Ten agent skills for Codex, Claude Code and Cursor. Spend less time reading updates, repeating context and reviewing the same work twice.

**Start with `$speedx`** for a task you want finished and checked. Use **`$delta`** after a revision.

[Browse all ten on skills.sh](https://www.skills.sh/nokibuzz/speedx) · [Try the examples](GUIDE.md)

## Install for one project

Run this in the project with Git and Node.js available. Review any existing skills with the same names first.

```sh
npx skills add nokibuzz/speedx --agent codex claude-code cursor --skill '*'
```

Start a new chat. Use `$name` in Codex or select the skill in your client's menu. If a command collides with a built-in, select the Speedx entry or reference its linked file.

```text
$delta Earlier review found a missing CSV row and a broken PDF.
Now CSV has all 8 rows. The PDF is still blank. What blocks release?
```

Expected answer — **The blank PDF still blocks release. CSV is fixed (8/8).**

| When you need to… | Use |
|---|---|
| Finish a task and verify the result | [speedx](skills/speedx/SKILL.md) |
| Get a short answer in your language | [zm](skills/zm/SKILL.md) |
| Check model choice and effort before work | [wtu](skills/wtu/SKILL.md) |
| Turn dictation into a testable request | [brief](skills/brief/SKILL.md) |
| Answer several decisions in one turn | [decide](skills/decide/SKILL.md) |
| Accept a result or return it for a fix | [review](skills/review/SKILL.md) |
| Recheck a revision against earlier evidence | [delta](skills/delta/SKILL.md) |
| Leave verified project instructions | [harness](skills/harness/SKILL.md) |
| Turn a mistake into a regression test | [replay](skills/replay/SKILL.md) |
| Resume work in another chat | [smr](skills/smr/SKILL.md) |

## Install across projects with defaults

For macOS or Linux, choose this alternative to enable short replies and a model check on every task.

```sh
mkdir -p ~/.local/share
git clone https://github.com/nokibuzz/speedx.git ~/.local/share/speedx
sh ~/.local/share/speedx/scripts/install.sh
```

The installer links the skills and [defaults](defaults/always-on.md). If Codex or Claude Code already has an instructions file, merge the defaults manually. For Cursor, paste them into **Settings → Rules → User Rules**. Start a new chat. You control the model picker. The first call already uses your selected model.

To upgrade a linked install, run `git -C ~/.local/share/speedx pull --ff-only` and rerun the installer. Use your actual checkout path. If the entire repository lives inside a skill catalog, move it outside the catalog first.

[Tests and measured results](evals/README.md) · [License](LICENSE)
