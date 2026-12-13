---
name: brief
description: "Turn an informal request into a short, actionable brief with observable completion criteria. Invoke explicitly as $brief or /brief."
---

# brief

When the user refers to an earlier plan, treat its identifiers as source data. If dictation differs and the user has requested the same ordered plan:

1. Copy the earlier explicit command list verbatim into the Deliverables line. When the names are scattered through prose, you can extract them with `scripts/read_handles.py` in this skill directory. Pass the agreed proposal on stdin and use its ordered output.
2. When names were only described in prose and a discrepancy would create a different deliverable, state the intended mapping or ask one focused question. A deliberate rename from the user takes precedence.
3. Write a Done when line with observable checks. Avoid repeating the list or transcribed misspellings in that line.

Write the brief in the user's language. State what someone can inspect or run to demonstrate completion. Preserve scope exclusions, named artifacts and the user's definition of success. Avoid adding features, deadlines, numeric targets or technologies the user did not request.

Ask one focused question only if two plausible interpretations would materially change the work and existing context cannot resolve them. Otherwise deliver a ready-to-use brief. A request for a brief alone ends with the brief. If the user also requested execution, use it to guide the authorized work.
