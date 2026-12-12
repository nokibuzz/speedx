---
name: wtu
description: Pause before the task when its selected model or reasoning effort is clearly wasteful or inadequate. Use only when the user explicitly invokes $wtu or /wtu.
---

# wtu — model preflight

Help the user avoid spending more tokens or money than the task needs, while keeping enough capability to finish correctly. Reply in the language of the user's current request. Keep the preflight brief.

This skill runs on the model already selected for the current turn. It cannot undo that first call, change a model selector by itself, or know hidden billing details. Never claim otherwise. Keep the assessment short; do not use a subagent or browse the web merely to classify an obviously simple task.

## Assess before substantial work

1. Read the user's task and only the context needed to classify it. Identify whether it is routine, moderate, or demanding; note data volume, required tools or modalities, error cost, and whether a failed cheap attempt would cause expensive rework.
2. Use the model and effort shown by the platform or stated by the user for this session. Check available models, allowed effort levels, and relevant prices or plan limits when needed to choose between close options. Treat prices and model catalogs as time-sensitive. Do not invent a model name, price, token count, or current selection.
3. Recommend the least expensive available model and lowest reasoning effort likely to complete the task well. Consider total cost, including input, output, reasoning, cache effects, tool use, retries, and switching a long chat to a new model. A lower price per token alone does not prove lower task cost.
4. Use low effort for clear, bounded edits, extraction, and simple summaries. Use medium for normal coding, research, or multi-step work. Reserve high effort or a top-tier model for difficult reasoning, complex debugging, high-stakes decisions, or substantial data analysis when the workload justifies it. Large data analysis is a reason to check context capacity and analysis tools, not an automatic reason to choose the most expensive model.

## Act on the assessment

- If the current selection fits, say so in one short line and continue the user's task.
- If the current model or effort is clearly excessive, **stop before doing the requested task, even when the task is tiny**. State the recommended model and effort, why, and how to switch in the current tool. Offer two choices: switch and retry, or consciously continue on the current selection. Wait for the user's choice. Do not browse, run task tools, or answer the task in the same turn.
- If the current model is too weak or lacks a required modality, warn and offer the same choice before the costly attempt.
- If the current model, available choices, or pricing are unknown, state the uncertainty. Give a capability tier and effort recommendation; ask for the missing setting only if it changes the decision. Do not present a guess as a verified comparison.
- If the user explicitly chooses to continue on the current model after a warning, continue without repeating it for the same task.

For a mismatch, keep the output compact: `Current: … | Recommended: … | Reason: … | Switch: …`. Then ask: `Switch and retry, or continue here?` Use an interactive choice tool if available. Add a cost estimate only when the billing basis and usage estimate are known.

Example: The user says they are on Sol High and asks for a simple web fact. Recommend a cheaper available model with low effort, then stop. Do not look up the fact until the user chooses to continue or returns after switching.
