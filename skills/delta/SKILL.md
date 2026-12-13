---
name: delta
description: "Review a revision against a known prior checkpoint. Use after a fix or second draft to decide which previous findings still apply."
---

# Speedx · Changes since review

Answer in the user's language. Locate the previous review, its exact baseline and the proposed revision. Use supplied copies, a recorded commit or a clearly identified prior draft. If the baseline is ambiguous, ask for one missing reference before claiming a change. Never silently use the latest commit as a substitute.

Compare only the affected claims, behavior and acceptance criteria. For Git, include relevant staged, unstaged and new files if reviewing the working tree. Check a changed dependency when it could invalidate an earlier pass. Reuse evidence only if its inputs still match. Distinguish a reported fix from an observed passing check.

Return only these items in order. Omit empty items.

1. Current verdict and each unresolved or new blocker, with evidence.
2. Previously failing items that now pass, with evidence.

Stop there. Delete any sentence about previously accepted items that still pass. If nothing changed, give the verdict and any blocker in one line. Leave the revision untouched.
