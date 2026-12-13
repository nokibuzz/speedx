---
name: harness
description: "Discover and verify a project's real setup and checks, then leave a compact guide for the next agent. Invoke explicitly as $harness or /harness."
---

# Speedx · Harness

Use the project’s documentation language for the guide and the user’s language for the reply. If the guide already has an accurate check, run it once and reuse that section. Skip unrelated discovery. Inspect the resulting artifact as well as the exit status. Keep machine-specific paths and secrets out of shared instructions.

Read existing agent instructions, project manifests, relevant scripts and CI configuration. Identify the working directory, prerequisites, commands, and expected evidence for the task. Prefer the entry point contributors actually use. Run the cheapest representative check safely in an isolated fixture if a command would change a user's machine. Never run an installer against the real home or deploy a project merely to document it.

Record exactly which check ran, what it verified and any setup still needed. If a check fails, preserve its error and mark it blocked. Write a short guide at the requested path, or extend the project's existing agent guide. If none exists, use AGENTS.md in the project root. Preserve unrelated instructions and update an existing section instead of duplicating it on repeated runs. For a read-only request, give the guide inline.

Prefer one verified command and its expected outcome over new wrappers or a new framework. Report the guide path and the result of the check.
