# Set up Speedx in one prompt

For manual commands across projects, use the [single terminal command](README.md#install-once-for-all-three-clients) and stop there. Use the steps below only for a separate project install with automatic rules.

Open the project root in **one** of Codex, Claude Code or Cursor. Paste this once. Use a disposable project for a first trial.

```text
Install Speedx in this project for Codex, Claude Code and Cursor.
Use a reviewed local copy of https://github.com/nokibuzz/speedx if available.
Otherwise clone it into a separate temporary directory if allowed.
From this root run one command, python3 <copy>/scripts/setup.py --project .
Use the local Python 3 launcher and substitute the actual path.
If a sandbox blocks writing, stop and give me that exact terminal command.
Stop on conflicts. Preserve existing rules. Do not install global tools,
commit files, connect accounts or send project data. Report the count
and any limitation in two lines.
```

The command checks for conflicts before writing and reads the installed files back. Agents may ask for permission to run it. In a restricted Codex session, `.agents` can be protected even when ordinary project files are writable. A restricted Claude Code session can also deny shell commands. In that case, use the exact command in an approved terminal if your policy permits it. Keep sandbox and company protections enabled.

Start a new session in each client. The setup check confirms file contents. Run a task in each client to check actual discovery.

## Company laptop

Use only tools, repositories, connectors and models approved by your organization. For an offline install, bring a reviewed copy of this repository through the approved channel. The installer uses the Python 3 standard library. It makes no network requests, changes no accounts and needs no symlinks or administrator permissions. The agent itself may still send its context to its configured provider.

From the **target** root, replace the example path with the path to the reviewed checkout.

```sh
python3 /path/to/speedx/scripts/setup.py --project . --dry-run
python3 /path/to/speedx/scripts/setup.py --project .
python3 /path/to/speedx/scripts/setup.py --project . --check
```

On Windows with the Python launcher, use `py -3 "C:\tools\speedx\scripts\setup.py" --project .` and the same options. Use a local workspace, not a synced production folder. Keep the original copy for removal.

- The project installer copies the skills to [Codex](https://developers.openai.com/codex/skills/) and [Cursor](https://cursor.com/docs/context/skills) in `.agents/skills` and [Claude Code](https://code.claude.com/docs/en/skills) in `.claude/skills`.
- A short block in `AGENTS.md` routes tasks in [Codex](https://developers.openai.com/codex/guides/agents-md/) and [Cursor](https://cursor.com/docs/context/rules). [Claude Code](https://code.claude.com/docs/en/memory) gets `.claude/rules/speedx.md`. The installer keeps a checksum record in `.speedx/install.json`. Existing team instructions stay in place. A masking override, link or conflicting skill stops setup.
- These are visible project files. Review `git status` and keep them out of commits unless your team wants to share them. Avoid stacking a project install with a global install. Local copies work without the source checkout.
- Re-run setup from a reviewed newer version to update. For removal, run `python3 /path/to/speedx/scripts/setup.py --project . --remove`. Modified managed files block removal. Keep personal edits separately before restoring the installed versions. A saved service map is user content and survives removal.

## First test without Jira

Open a new chat. Use the example below in each client in the test project. No credentials are needed.

```text
$ticket DEMO-1 is assigned to me. The story says to include shipping in
refunds. The acceptance criteria exclude it. Brainstorm only.
```

Expect a short product question and no edits. In Claude Code or Cursor select the Ticket skill from the command menu if necessary. If you see two copies, check both project and home skill catalogs. If a host skips project rules, open the workspace at its root and check its local trust settings with your administrator.

A key alone needs an authorized tracker or a local snapshot. For a synthetic Git workspace with a stale service map, run this command in the Speedx checkout with an authenticated Codex CLI. It starts one model session and writes private results to a fresh directory outside the checkout.

```sh
python3 -B evals/run.py --case ticket-auto --effort medium --output ../speedx-trial-01
```

## Public distribution

The [public catalog](https://www.skills.sh/nokibuzz/speedx) is built from installs of the public repository through the [skills CLI](https://www.skills.sh/docs/cli). See the [indexing FAQ](https://www.skills.sh/docs/faq) and [grouping rules](https://www.skills.sh/docs/customize). Each skill lives under `skills/<name>/SKILL.md`. The root `skills.sh.json` groups them on the catalog page. Indexing and page caches can lag behind GitHub.

For an install without project defaults use the registry command in the [README](README.md). The CLI uses telemetry by default. Prefer the offline installer for an internal trial. Never add private issue snapshots, service maps, transcripts or company templates to the public repository.
