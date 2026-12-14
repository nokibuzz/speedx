# Ticket workflow trial

**A single Jira key was enough to identify the right service in a synthetic project.** In a separate implementation task, the agent reused the existing validation helper and added a regression test. In an earlier low-effort trial, it reported an edit that did not exist. Check the artifact before accepting a result.

## What ran

Codex CLI 0.177.4 on macOS, GPT-6 Luna, December 14, 2026. Each of six tasks ran once in each condition at medium effort. Up to three sessions ran concurrently. We compared a reference session without the individual skill to a session with it. The host had Speedx defaults, so the reference could also attempt to locate a skill. These observations do not isolate the effect of the skill from caching, shared instructions or run-to-run variation.

| Measure across six tasks | Reference | With skills |
|---|---:|---:|
| Cases passing automated checks after receipt review | 4/6 | 6/6 |
| Input tokens including cached input | 443,890 | 403,197 |
| Cached input tokens | 398,352 | 364,806 |
| Output tokens including tool requests | 4,188 | 3,741 |
| Final answer words | 292 | 228 |
| Shell calls | 22 | 16 |

[Measurements, misses and retests](dev-results.csv) · [Inputs and scoring](development.py)

The template and existing-issue tasks used fewer output tokens with the skill. Implementation used more and produced an extra boundary test. Token counts do not establish cost savings or time saved by a person. Separately, the UTF-8 size of the default rules plus the skill description lines fell from 2,664 bytes at `e036bdc` to 1,952 bytes across 14 skills. This is a text budget, not a tokenizer measurement.

## Findings and repairs

- **Bare key.** The CLI received only `PAY-42`. A local tracker file stood in for Jira. The stale map claimed a retired service. The agent traced the route through the gateway to the ledger. A separate Claude Code smoke test also found the ledger with read-only tools. Cursor discovery and live Jira permissions still need device testing.
- **Implementation.** The reference ran two existing tests. The skill added a third. The original scorer missed the passing test receipt because a subsequent Git command exited nonzero. The updated scorer checks the unittest summary. The fixture now initializes a Git repository for writable cases. Fresh runs of the bare key, code and map cases passed after fixture updates.
- **Decision.** The user got one question about where to round an invoice. There were no edits.
- **Service map.** The skill corrected a stale hint, kept a team note and documented a focused test command.
- **Debt.** The agent used the template headings in order and marked the label as pending. An existing issue prevented a duplicate draft. No live label, issue submission or account was used.
- **Effort.** An initial low-effort skill run passed four of six checks. A later low-effort run passed two. Failures included stopping before the handler, repeating the decision question and claiming a missing code edit. For service discovery and implementation, start at medium effort and verify an actual test receipt. The suite does not change the selected model.

## Setup smoke tests

A fresh project install via the public skills CLI matched all 14 source directories in both catalogs. The separate Python installer set up 63 files in a disposable workspace and a second check changed zero files. A Claude Code session with an approved local copy and permission for the exact installer command completed the one-prompt setup. A restricted Codex session blocked writes to `.agents`. Running the same command in a normal terminal worked. The [setup guide](../SETUP.md) includes this fallback.

The [CI workflow](https://github.com/nokibuzz/speedx/actions/workflows/setup.yml) tests local file operations and recorded traces on Windows, macOS and Linux. It does not sign in to an agent or Jira.

## Reproduce

Use a fresh profile and a new report directory. The paired run starts 12 agent sessions.

```sh
python3 -B evals/run.py --case dev --mode both --effort medium --jobs 3 --output ../speedx-dev-trial
```

To exercise a company laptop without a model, run `python3 -B evals/setup_check.py` in a reviewed checkout. For client-specific verification, follow the [pilot guide](../SETUP.md). Keep generated transcripts outside any public repository.
