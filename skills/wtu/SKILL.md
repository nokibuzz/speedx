---
name: wtu
description: Check model and reasoning effort against the user's task before substantial work. Use only when the user explicitly invokes $wtu or /wtu.
---

# wtu — model preflight

Help the user avoid spending more tokens or money than the task needs, while keeping enough capability to finish correctly. Reply in the language of the user's current request. Keep the preflight brief.

This skill runs on the model already selected for the current turn. It cannot undo that first call, change a model selector by itself, or know hidden billing details. Never claim otherwise. If the platform exposes a cheaper subagent for a small, bounded assessment, you may use it when the delegation overhead is likely lower than doing the assessment here. Do not send large context merely to route a task.

## Assess before substantial work

1. Read the user's task and only the context needed to classify it. Identify whether it is routine, moderate, or demanding; note data volume, required tools or modalities, error cost, and whether a failed cheap attempt would cause expensive rework.
2. Identify the current model and reasoning effort only from reliable session information. Check available models, allowed effort levels, and relevant prices or plan limits from the platform when available. Treat prices and model catalogs as time-sensitive. Do not invent a model name, price, token count, or current selection.
3. Recommend the least expensive available model and lowest reasoning effort likely to complete the task well. Consider total cost, including input, output, reasoning, cache effects, tool use, retries, and switching a long chat to a new model. A lower price per token alone does not prove lower task cost.
4. Use low effort for clear, bounded edits, extraction, and simple summaries. Use medium for normal coding, research, or multi-step work. Reserve high effort or a top-tier model for difficult reasoning, complex debugging, high-stakes decisions, or substantial data analysis when the workload justifies it. Large data analysis is a reason to check context capacity and analysis tools, not an automatic reason to choose the most expensive model.

## Act on the assessment

- If the current selection fits, say so in one short line and continue the user's task.
- If a costly model or effort is clearly excessive for substantial upcoming work, warn before reading large inputs or starting expensive actions. State the recommended model and effort, why, and how to switch in the current tool. Pause for the user's choice. If the work is tiny, avoid a pause that costs more than the likely saving.
- If the current model is too weak or lacks a required modality, warn and recommend an adequate option before the costly attempt.
- If the current model, available choices, or pricing are unknown, state the uncertainty. Give a capability tier and effort recommendation; ask for the missing setting only if it changes the decision. Do not present a guess as a verified comparison.
- If the user explicitly chooses to continue on the current model after a warning, continue without repeating it for the same task.

Use this compact output when a change is needed: `Current: … | Recommended: … | Reason: … | Switch: …`. Add a cost estimate only when the billing basis and usage estimate are known. Do not let the preflight replace the task the user asked you to complete.
