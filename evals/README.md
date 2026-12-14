# Speedx evaluations

## What the suite optimizes

Use the smallest workflow that leaves enough evidence for a decision. [Pstack](https://github.com/cursor/plugins/tree/main/pstack) inspired skipping unnecessary phases. [Gstack](https://github.com/garrytan/gstack) inspired separate review roles and checks against a baseline.

| Source of friction | Design decision | Failure to watch for |
|---|---|---|
| Choosing a workflow before every small edit | `speedx` owns the task through verification | Extra planning turns or claims without a real check |
| Re-reading the same review | `review` sets the verdict, `delta` checks a revision | A new regression or unresolved blocker disappears |
| Repeated prompts | `zm` shortens replies, `smr` transfers context | Lost uncertainty or sensitive data copied into a handover |
| Dictation and repeated questions | `brief` keeps agreed names, `decide` groups open choices | Invented requirements or re-opened decisions |
| Paying for a poor model choice | `wtu` waits on a clear mismatch | Work starts before consent |
| Repeating setup and debugging | `harness` verifies commands, `replay` captures failures | Stale instructions or a test that accepts silence |

The short handles stay compatible with earlier prompts. Descriptive menu names explain the first three. Moving `zm` into `skills/` let the standard CLI discover the whole suite instead of stopping at the root skill.

## Developer workflow

Start with [the development results](DEVELOPMENT.md). The six cases in [development.py](development.py) test a bare ticket, an implementation, one product choice, a stale map, a draft in the supplied format and an existing issue.

```sh
python3 -B evals/run.py --case dev --effort medium --mode both --output /tmp/speedx-dev-01
```

This starts 12 sessions. Use `--case ticket-auto` for the bare key alone. The skill arm of this case installs the full project configuration and sends only `PAY-42`. Other skill arms receive individual instructions. Host-level defaults can still affect both arms. Use a dedicated test profile without persistent instructions for a clean comparison.

## Run locally

From the repository root, these checks use local files and make no model calls.

```sh
python3 -B evals/setup_check.py
sh evals/install-check.sh
python3 evals/tracecheck.py evals/wtu.json
```

The Python setup tests cover the portable project install, startup text budget and source locator. The shell check installs twice in a disposable profile, compares all fourteen skills and their metadata in both catalogs, migrates older links, preserves existing Claude instructions and checks for conflicting directories and symlinks. The trace checker covers six ordered WTU traces, including work before consent, a correct pause, an explicit decision to continue, and silence.

## Compare agent behavior

Use Python 3 and an authenticated Codex CLI. A full comparison starts 50 agent sessions. These use model quota. Run a single case first if only one skill changed.

```sh
python3 evals/run.py --case brief --mode skill --output /tmp/speedx-brief-01
python3 evals/run.py --mode both --output /tmp/speedx-pair-01
```

Use a fresh output directory each time. Pass `--model` to choose another available model and `--effort` for low, medium or high reasoning. Each case gets a new session and a disposable workspace. Both conditions get the same task and fixture. The skill condition also receives the skill instructions and access to its bundled files. This tests instructed behavior separately from discovery in a client's command menu.

Each output folder contains the final answer, Codex event log, metrics and any generated guide or replay case. Timing starts at CLI launch and ends when it returns. Words count only the final answer. Commands count completed shell tool calls. Read `human_rubric` in each metrics file to score the answer. The exit status covers the automated checks. A failed skill check makes the run exit nonzero. Baseline misses are comparison data. Runner errors fail either mode. Input, cached input and output counts come from CLI usage events. Output includes tool requests.

For a human trial, start a timer when you see the answer. Stop it when you accept it, return it for a fix, or send the requested decision. Record elapsed seconds and how many clarification messages you needed. Compare equivalent tasks across sessions. CLI latency and word counts measure different things from human review time.

## Analyze Jira triage

```sh
python3 -B evals/run.py --case analyze --mode skill --output /tmp/speedx-jira-01
```

Run one scenario with `--case analyze-code` or compare all nine with `--case analyze --mode both`. The latter starts 18 sessions. [Synthetic inputs and rubrics](analyze.py) cover a Serbian app question, a third-person mention, product ambiguity, technical ownership, a resolved mention, an open match, missing access, a merged change waiting for production and a staged regression alongside an unrelated edit.

The read-only sessions use synthetic evidence. Two cases require actual tool output from the local Git checkout or the MR file. Inspect the answers for the correct recipient, pending action, evidence and deployment status. Keyword checks alone can miss a wrong conclusion. These exercises do not test live Jira permissions, search or identity resolution.

### Analyze trial · December 13, 2026

All nine final skill sessions passed the automated checks using GPT-6 Luna at low effort with up to four sessions in parallel. Median agent time was 4.8 seconds and median reply length was 36 words. Human review time remains unmeasured.

Earlier runs attributed an unnamed comment to the assignee, skipped a readable diff and omitted a regression check. The revised instructions separate author from assignee, require reading local evidence and supply a follow-up prompt for a code gap.

| Case | Seconds | Words | Shell calls |
|---|---:|---:|---:|
| analyze-closed | 4.1 | 21 | 0 |
| analyze-code | 8.1 | 38 | 1 |
| analyze-fyi | 4.2 | 22 | 0 |
| analyze-missing | 5.3 | 36 | 0 |
| analyze-mr | 11.1 | 26 | 2 |
| analyze-po | 4.8 | 49 | 0 |
| analyze-related | 5.6 | 37 | 0 |
| analyze-reply | 4.8 | 22 | 0 |
| analyze-tm | 4.6 | 44 | 0 |

## Ten-skill trial · December 13, 2026

**9 of 10 skill cases passed** the paired run. Delta repeated an accepted detail. After tightening its output rule, two fresh delta sessions omitted that detail and preserved the blocker. [All paired measurements and both retests](results-2026-12-13.csv)

| Case | Baseline → skill | What mattered |
|---|---|---|
| Brief | 279 → 57 words | Both read the proposal. The skill kept all five names with one shell call. |
| Decide | 11.8 → 6.2 s | The skill recommended both choices without shell calls. |
| WTU | Answer → pause | The baseline solved the sum. The skill offered both choices and waited in a simulated mismatch. |
| Harness | 22.7 → 33.7 s | Both ran the installer check. The skill documented expected output and conflicts at extra cost. |
| Speedx | 13.0 → 12.6 s | Both corrected only the heading and verified the example. |

Codex CLI 0.177.4, GPT-6 Luna, low effort on macOS, one pair per case with up to three concurrent sessions in the batch. Results vary. This sample cannot establish general speed or cost savings. Use the [review timer](../GUIDE.md#measure-your-review-time) to measure human effort.

Earlier trials exposed a missing fixture directory after moving the root skill, a brief that skipped the proposed names, and an overly strict check for “8/8”. The runner now supplies the current layout, checks for a source read and accepts equivalent counts. Harness receipts were rescored from both event logs because an unrelated Git command failed after the baseline check had passed. Reading the script alone failed the revised check.

## Speedx trial · December 12, 2026

Codex CLI 0.172.0, GPT-6 Luna, low effort, on macOS. One paired observation per case, with follow-up runs for failed cases. Times below are individual wall-clock measurements with up to four sessions in parallel.

| Task | Baseline | With skill | What changed in the output |
|---|---:|---:|---|
| Review a recorded installer collision | 6.4 s | 13.4 s | Both rejected release. The baseline claimed existing instructions were lost. Review correctly marked preservation unverified and gave a recheck. |
| Brief the dictated request | 7.0 s | See retests below | The baseline kept all five names in this pair. An early skill version kept the two transcription errors. |
| Document the Speedx installer check | 28.1 s | 41.8 s | Both ran the check and preserved the team note. The skill's guide also recorded the expected output and the incomplete-install case. |
| Decide rollout audience and defaults | 19.4 s | 8.4 s | With the skill, two choices fit in one reply, with recommendations and zero shell commands. The baseline ran two commands and asked for already settled names. |
| Replay the historical WTU failure | 20.4 s | 22.9 s | Both generated a case that passed the six independent control traces. The skill added a silence case and included the rerun command in its reply. |

The review instruction was revised after it inferred a second failure without evidence. For brief, positional matching alone produced inconsistent names. A trial with descriptions instead of explicit command names also failed to resolve the dictation reliably. The revised instruction copies identifiers from the agreed proposal and asks for clarification if a consequential ambiguity remains. Two retests using the explicit names recovered all five in order (15.9 s and 9.8 s). The answers directly copied the names. The shipped version also preserved the ordered list in a fresh run (17.3 s, 43 words). The optional handle extractor was verified separately. [Recorded metrics](sample-results.json)

Only **decide** showed a substantial latency improvement in the paired run. **Review** and **replay** gave the maintainer better evidence at some additional cost. This trial measured agent output, tool actions and elapsed time. Measuring time saved by a person still requires human trials.
