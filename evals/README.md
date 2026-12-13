# Speedx evaluations

## Run locally

From the repository root, these checks use local files and make no model calls.

```sh
sh evals/install-check.sh
python3 evals/tracecheck.py evals/wtu.json
```

The first check installs twice in a disposable profile, compares all eight skills and their metadata in both catalogs, preserves existing Claude instructions and checks that an incomplete conflicting installation fails. The second checks six ordered WTU traces, including work before consent, a correct pause, an explicit decision to continue, and silence.

## Compare agent behavior

Use Python 3 and an authenticated Codex CLI. A full pair of runs makes ten model calls. Run a single case first if only one skill changed.

```sh
python3 evals/run.py --case brief --mode skill --output /tmp/speedx-brief-01
python3 evals/run.py --mode both --output /tmp/speedx-pair-01
```

Use a fresh output directory each time. Pass `--model` to choose another available model supporting low reasoning effort. Each case gets a new session and a disposable workspace. Both conditions get the same task and fixture. The skill condition also receives the skill instructions and access to its bundled files. This tests instructed behavior separately from discovery in a client's command menu.

Each output folder contains the final answer, Codex event log, metrics and any generated guide or replay case. Timing starts at CLI launch and ends when it returns. Words count only the final answer. Commands count completed shell tool calls. Read `human_rubric` in each metrics file to score the answer. The exit status covers the automated checks. A missing identifier, missing artifact or unexpected action can make a baseline run exit nonzero.

For a human trial, start a timer when you see the answer. Stop it when you accept it, return it for a fix, or send the requested decision. Record elapsed seconds and how many clarification messages you needed. Compare equivalent tasks across sessions. CLI latency and word counts measure different things from human review time.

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
