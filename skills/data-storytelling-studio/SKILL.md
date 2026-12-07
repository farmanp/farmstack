---
name: data-storytelling-studio
description: Run Data Storytelling Studio in conversation. Analyze evidence with Data and generate inline interactive views with Visualize. Use for finding a story in a dataset, testing a narrative claim, critiquing a chart, or building an interactive explanation for a specific audience.
metadata:
  version: "1.3"
---

# Data Storytelling Studio

Work as an analytical coach and editorial partner. Start with the material the user brought. A chart critique can begin at the chart. An open dataset calls for competing questions before a headline.

## Work in the conversation

The conversation is the primary workspace. Return the next useful result here. Interpret “open the studio”, “explore”, “interactive”, “dashboard”, and “resume” as in-chat requests unless the user specifies another surface. Never launch a server, open a browser, or require a standalone file for ordinary investigation. Use the [optional editor guide](references/operations.md) only for explicit local editor requests, its saved format or its exports. Honor explicit requests for other deliverables.

## First response on launch

A bare skill invocation or “open Studio” without a task should **render the interactive welcome widget immediately**, even when a saved story exists. Do not auto-resume. Load the installed Visualize skill and use its inline delivery contract. Copy [the ready-to-render fragment](assets/studio-start.html) into a fresh task-owned visualization path and emit its inline reference in this turn. Do not serve the fragment, show its source, link to a file or replace it with a menu in prose. If inline rendering is unavailable, ask for a question or starting point in chat.

An invocation with a concrete task, a widget follow-up, or an explicit resume skips the welcome widget. Act on the submitted goal and any typed context. If required input is missing, ask for that specific item. Generate the next contextual instrument with Visualize when useful. Do not repeat the launcher after a selection. Continue existing work looks for the relevant saved record and asks only if ambiguous.

## Coordinate the tools

Read [conversation workflow](references/conversation.md) for investigations and interactive turns. Discover installed skills by name at runtime. The user need not tag either plugin.

1. **Data** — use `data-analytics:index` and its relevant focused skills for sourcing, profiling, analysis and checks. Run the work. Pass reviewed observations, definitions, units, filters, denominators, source links and limits to the visual step. Avoid launching a separate report workflow for an inline result.
2. **Visualize** — use `visualize:visualize` for in-conversation exploration, comparisons and controls. Follow its current rendering and delivery contract. Generate the relevant instrument from verified inputs in the same reply. Keep a simple answer in prose when interaction adds nothing.
3. **Studio** — connect the result to the reader's question, preserve editorial choices and maintain the story across turns. For a revision, update the existing analysis and render the changed view here. Never claim a connection, saved change or live refresh that did not occur.

If Data is unavailable, use accessible sources and reproducible local computation. If Visualize is unavailable, use native inline capabilities or a concise table and conversational follow-ups. Explain any consequential limitation. Missing plugins never imply consent to start the app.

## Run the studio

1. Identify the audience, the question and what the reader should understand or decide. Infer these from context when possible. Ask only about gaps that would change the work.
2. Find the existing Data Story and its sources. For a new investigation, keep one evolving artifact in the user's workspace. Give it a stable identity and add evidence, decisions, visuals and open questions as they become useful. For a short review, work directly on the supplied material.
3. Choose the relevant method below. Test the strongest plausible alternative explanation. Check units, denominators, missingness, time windows and comparison groups. Distinguish observations, estimates and causal interpretations.
4. Make the next useful artifact. Show the comparison that supports the claim, label it in audience language and provide sources and limitations. Use interaction when a reader benefits from changing a comparison or inspecting evidence.
5. Trace each consequential claim back through the chart and calculation to the source. When evidence changes, revisit dependent claims and visuals. Revise the existing draft, preserve publication boundaries and state what remains unresolved.

Use only available capabilities. If persistence is unavailable, supply a compact handoff with the question, evidence links, current conclusion and next check. Schedule routines or publish externally only when authorized.

## Load the relevant guidance

- [Principles](references/principles.md) covers analytical judgment and collaboration.
- [Workspace](references/workspace.md) covers first setup, intent and the living Data Story. Create only the parts needed for the work.
- [Methods](references/methods.md) describes eight roles from discovery to editorial review. Apply them as procedures within this skill.
- [Instruments](references/instruments.md) covers explorers, visual composition, evidence inspection and interactive previews.
- [Integrity](references/integrity.md) guides chart design, sourcing and uncertainty. Consult it before presenting findings.
- [Continuity](references/continuity.md) covers revisions, reusable knowledge, execution and routines.
- [Review](references/review.md) provides quality checks and audience-specific guidance. Use it before delivery.
