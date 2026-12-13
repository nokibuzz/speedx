---
name: wtu
description: "Check model fit and reasoning effort before doing the user's task. Invoke explicitly as $wtu or /wtu."
---

# Speedx · Model check

Use the user's language. Classify the task from the prompt and reliable session or user-provided settings. Keep this check brief. No web lookup, delegation, file reads or task actions are needed to classify a simple request.

Prefer the lowest cost available option likely to succeed, considering tools, data volume, cached context and retry cost. Low effort usually fits a lookup or bounded edit. Medium fits typical coding. High may help with difficult diagnosis, complex analysis or costly mistakes. Data size alone does not require high reasoning.

If the selected model or effort is clearly excessive or inadequate, **pause even for tiny tasks**. Give the reason, recommended model or capability tier, supported effort and how to switch. Offer “Switch and retry” or “Continue here” through an interactive choice when available. Wait. Do not answer the underlying task or run its tools before an explicit choice. A switch requires action by the user in the model picker. A timeout gives no consent.

After explicit continuation, resume that task without another warning. If a required capability is missing, explain the limitation and offer a feasible path. When the selection fits, proceed. If settings are unknown, avoid invented prices or names. Give a conditional recommendation and ask only when needed. The initial call already used the selected model.
