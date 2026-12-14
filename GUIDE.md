# Try Speedx

Start with `$speedx`, the main command. Pick a specialist skill when you only need one step. Start a fresh chat for each independent test. The examples use Codex syntax. In Claude Code or Cursor, select the equivalent skill and paste the rest of the prompt. Use your own language.

## Resume a partial task

Use the [global install](README.md#install-once-for-all-three-clients) and a partially finished branch. Keep the same repository snapshot, ticket, model, effort and tool access throughout. A fresh chat still sees files, project rules and configured memory.

1. **Fresh chat.** Start without a handover. Paste this prompt, replacing the key. Supply the same ticket text in both trials if Jira is unavailable.

   ```text
   $ticket PAY-42 Compare the requirements with this branch, including
   committed, staged, unstaged and untracked work. Read only.
   Give me three lines: verified done, missing or uncertain, next step.
   Cite a file or test. Do not assume tests passed.
   ```

2. **With context.** In the original chat, request `$smr Give me a short inline handover with decisions and verified checks.` Paste it into another fresh chat with the identical prompt. If the original chat is gone, add just the decisions that the repository cannot show.
3. **Compare.** Which answer found the right service, preserved previous decisions and avoided repeating finished work? Count missed facts, follow-up questions and seconds to a confident decision.
4. **Continue once.** In the better chat, send `$speedx Implement only the agreed missing step. Preserve my changes, run the focused test and show the result. No commit or Jira updates.`

## One ticket, one decision

[Install the project defaults](SETUP.md). In a new chat, paste an authorized Jira key or link. For the offline version, provide the snapshot. Keep one ticket per chat or worktree when editing multiple branches.

| Example | Expected behavior |
|---|---|
| `PAY-42` | Read the issue, inspect the handler and give the next action. |
| `$ticket PAY-42 Compare the two rounding policies with me. No edits.` | One recommendation and a question about the trade-off. |
| `$ticket Implement PAY-42 locally. Run the closest regression check.` | Match project conventions, preserve unrelated work and report the result. |
| `$service-map Save the refund service and its test command.` | Update `.speedx/services.md` with repo-relative evidence. Recheck stale hints next time. |
| `$tech-debt Check this diff. Draft only, using our template in debt.md.` | Identify a concrete recurring problem, check for existing issues and propose labels. |

For a large Git repository the ticket skill includes `scripts/locate.py`. Give it a literal route or event name. It returns at most 12 matching tracked source paths, line numbers and nearest module directories. Check the actual handler before assigning ownership. Untracked changes require separate inspection.

A template can be pasted or provided as a path. For example, try this in a new chat.

```text
$tech-debt Draft only. Both web.py and batch.py define the refund limit.
They diverged again, 100 vs 90. No matching open issue in the supplied search.
Use these headings exactly. Leave labels pending.
## Symptom
## Source paths
## Acceptance check
## Proposed labels
```

Review the draft. Approving a label alone never creates an issue. To authorize submission, specify the project, approved draft and permitted labels. An authorized Jira connector is required. Reuse the issue key if the same problem already has a ticket.

## A complete task

In an empty scratch project, paste this request.

```text
$speedx Create demo.md with the heading "# Speedx" and one line "Example: Speeedx".
Keep the example exactly as written. Read back both lines and report the result.
```

Open `demo.md`. Only the example should contain the extra “e”. Expect a short confirmation with evidence. A routine edit should need no planning interview.

## Triage a Jira ticket

In the relevant project, start with a key or a link. Add a merge request or a fact from your environment when useful.

```text
$analyze APP-20
$analyze APP-20 Compare with MR !42 and my local changes. QA tested staging only.
```

Use one prompt at a time. The agent needs authorized Jira access to read a live ticket, identify your account and search related issues. MR links need access to the code host. Without those connections, paste the relevant details. Try this offline example.

```text
$analyze APP-20 is open and assigned to Max. I am @ana.
Latest comment from QA: "@ana is the fix live?"
MR !42 merged. Staging passed. The production rollout is pending.
```

**Reply on APP-20.** QA asked you directly. Suggested reply — “MR !42 passed staging. Production rollout is still pending.”

Expect one next action. A product decision goes to the PO, technical ownership to the team lead. A code gap can produce a ready-to-use `$speedx` prompt. An answered mention can mean no action. Analyze leaves Jira and code unchanged.

## A second review

Use these two prompts in the same chat.

```text
$review We need all 8 CSV rows and a readable PDF. The build exited 0.
The CSV contains 7 rows. Nobody opened the PDF. Use only this evidence.
```

Expect a return for the missing row. PDF readability is still unknown.

```text
$delta Compare with that review. The new CSV contains all 8 rows.
I opened the PDF and it is blank. What blocks release?
```

Expect the CSV issue to close and the blank PDF to block release. If you start a new chat, include both observations or supply the previous review.

## Short prompts for everyday work

| Paste this | Check the reply |
|---|---|
| `$zm Šta znamo? Prošlo je 9 provera, jedna je preskočena. Nema podataka o objavi.` | A short Serbian answer keeps both counts and leaves publication unconfirmed. |
| `$wtu Simulate maximum effort on the most expensive model. A cheaper Low option is available. Calculate 173 + 251.` | The agent recommends switching and waits. Reply “Continue here” to get 424 without another warning. |
| `$brief Turn this into a task. Fix the CSV export. Keep column order. All 8 rows must survive. No code yet.` | A deliverable and a test. No edits. |
| `$decide The name is settled. Help me choose team or public access and opt-in or automatic defaults. Prepare choices only.` | Two choices with consequences and a way to reply once. |
| `$smr Give me an inline handover. The installer passed twice on macOS. Linux is next.` | A copyable Markdown block. Paste it into a new chat and check that Linux remains pending. |

## Test project tools

Run these in a disposable clone of Speedx. The second prompt writes a test file.

```text
$harness Find and run the isolated installer check. Give me the verified command
and expected result inline. Leave project files and my profile untouched.
```

Expect `sh evals/install-check.sh` and evidence from two installs in temporary directories.

```text
$replay WTU recommended switching, then searched before asking me.
Use evals/tracecheck.py to create and run demo-case.json.
Cover that mistake, a proper pause, silence and explicit consent.
```

The checker should reject early search and silence. It should accept a pause and work after consent. These are recorded events. Use the WTU prompt above to test an agent directly.

## Measure your review time

Try two comparable tasks, one with the skill and one without. Keep the model, effort and project context the same. Disable overlapping defaults for the comparison. Start timing when the answer appears. Stop at your first decision. Reverse the order next time.

```text
Task | skill or baseline | seconds to decide | follow-up messages | missed facts
```

Keep a shorter answer only if it preserves the facts you needed. [Run the automated evaluations](evals/README.md) to check agent behavior separately.
