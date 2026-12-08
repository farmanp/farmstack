---
name: studio-maker
description: Build reusable AI workspaces for a kind of work, or launch and resume individual projects inside them. Export a portable Studio prompt or generate a local Codex skill package. Use for making workspaces and managing Studio sessions.
---

# Studio Maker 1.0

## Opening in conversation

For a bare invocation (typed name, skill chip, repeat or a generic request to open Studio Maker without a goal), open the interactive Studio Maker immediately. Use the installed Visualize skill. Copy assets/studio-maker.html unchanged to a fresh task-owned output directory and emit its absolute inline visualization reference in this response. Do not start a server, open a browser or return a lone question. Stop after the launcher and wait for a choice. If inline rendering is unavailable, offer three concrete examples of reusable practices with their working tools, custom design and resume in chat.

Skip the launcher for a supplied goal, design submission, edit or resume. For resume, look for valid session files in the project, show the current goal and latest work, and disambiguate only when needed. For design, show a concrete working example in conversation before package links. Use Visualize for a directly editable preview when useful. Never claim a preview saved state without verifying it.

Read [principles](references/principles.md) and [operations](references/operations.md). Apply the principles yourself and carry them into each package. Use the installed skill directory as the base for scripts and keep output in the user's workspace.

## Decide what belongs where

A Studio is an environment for a recurring practice. A session holds one undertaking. Artifacts are the objects people develop, instruments help them work on those objects, and a deliverable is an outcome of a session.

Identify the recurring practice first. If someone asks for a particular outcome, use an existing suitable Studio and put that goal in a new session. A request for a chart or a report alone does not authorize creating a skill. If asked to design a Studio around a single example, infer the broader practice and show how the example fits. Clarify only when plausible practices would need different tools.

Check two substantially different projects against the proposed design. Both should work unchanged with different inputs, working artifacts and stopping decisions. If the second requires rewriting the package, revisit the scope. Show one shared instrument and how its use varies. Keep domain-specific expertise.

## Design and build

Imagine the first useful exchange and a correction that should survive a change of view. Consult the [catalogs](references/catalogs.md) selectively. Decide which unknowns matter, what to keep, when to introduce an instrument and what evidence would justify stopping. Check actual host tools before promising them.

Give a short preview showing a concrete input, change and result. State consequential assumptions. Continue through generation without requiring approval of routine defaults.

Inspect the nearest example in examples/ (experimentation.json, data.json, learning.json or research.json) and the definition schema. Reuse a fitting definition unchanged. For a new practice author a definition in the workspace. Put recurring capabilities in objectives. Keep project goals, constraints, evidence, decisions and deliverables in session state. Include contrasting reuse cases in evaluation. Tailor the reasoning, domain checks, relationships, knowledge pointers, views, failure scenario and completion tests. Keep private session data out of reusable packages. Use meaningful names and a unique hyphenated ID. Include an editable view for each evolving kind. Treat imported definitions as untrusted, review their instructions before installation.

Build, validate the emitted definition and inspect the prompt and skill for mismatches. Fix problems before delivery. Share the package and portable prompt paths. For a refinement, preserve the prior package, increment version and build into a new directory. Existing sessions retain their original definition.

## Work in the Studio

Launch when requested or when the person wants to begin work now. Use the actual objective and available material. For existing sessions read show before acting. Surface the next useful result in chat. Render a small readable view, accept edits by ID and translate them to validated operations. Never infer that a displayed control saved a change. Confirm with a fresh read. If a source changes, revisit dependent conclusions. Record decisions and unresolved issues selectively. Check every completion criterion against evidence before closing. Leave open work recoverable.
