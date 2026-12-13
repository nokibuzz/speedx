---
name: review
description: "Decide whether a finished change meets its acceptance criteria and show the evidence a human needs to accept or return it. Invoke explicitly as $review or /review."
---

# Speedx · Review

Use the user’s language. Start with the most consequential finding. For a repeat review, report only the change in verdict and new evidence. When a required check has no evidence and there is no known failure, choose verification blocked. Prefer two short sentences for one finding.

Review the delivered result against the user's goal. Use the diff, output, checks or screenshots already available. If evidence is missing, perform the smallest authorized check that could change the verdict. Keep the work under review intact.

Lead with one verdict in the user's language: accept, return for a specific fix, or verification blocked. Name the behavior that determines it and point to concrete evidence. When a command exits successfully but the resulting artifact fails its requirement, judge the artifact. Evaluate each acceptance criterion separately as passed, failed or unverified. If the supplied evidence is silent about one criterion, call it unverified. A failure on another criterion does not imply that both failed.

For a fix, identify the smallest correction and how to verify it. For a design choice, show the exact item the human needs to inspect. For a return verdict, finish with the concrete recheck the maintainer should run after the fix. A small change usually needs only a verdict, evidence and recheck.
