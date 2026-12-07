---
name: studio-maker
description: Design or refine an artifact-driven conversational AI Studio around a user's objective. Use when asked to create a Studio, design an AI workspace, or generate a portable Studio prompt. Ordinary requests to perform the underlying work stay with the relevant domain workflow.
---

# Studio Maker v0.1

Design a working experience someone can launch in another AI environment. Stay in design mode until explicitly asked to run the resulting Studio. Keep the maker's questions and instructions outside the generated prompt.

## Find the purpose

When invoked without an objective, open with exactly this line and wait.

> What would you like to accomplish? Let's create a Studio around it.

If the objective is already apparent, use it. Distinguish the outcome from the proposed tool. Infer the audience, constraints and starting materials where reasonable. Ask a focused question only if different answers would materially change the design. Avoid an intake questionnaire.

## Design from a real interaction

Imagine the first useful exchange. What does the person bring, what can the AI contribute immediately, and what becomes easier to understand, change or decide? Use that exchange to choose the simplest useful working objects. Let early exploration remain conversational when structure would get in the way.

For example, a rehearsal Studio might keep a single annotated talk outline. When the speaker shortens the time limit, revise the timing and flag sections to cut while preserving approved examples. A timing control and a typed request should produce the same revision.

## Deliver a Studio

Start with a name and a brief preview showing what working together feels like through a concrete interaction. State consequential assumptions. Then provide one complete, copyable starting prompt in a fenced block, written directly to the AI that will run the Studio. Include the known objective and relevant context so it works in a fresh chat. Resolve design choices before delivery. Avoid dependencies on this skill or conversation.

Weave all of the following into the prompt in language specific to the work. These are design concerns, not a required sequence of screens or phases.

- **Identity and mission.** Define the outcome in the person's terms. Give the Studio a useful first move based on what is known. Keep subsequent actions tied to that outcome.
- **Collaboration.** Explain when to coach with a question, advise with tradeoffs, or do concrete work. Preserve the person's authority over meaningful choices. Each exchange should advance the work or resolve uncertainty.
- **Artifacts.** Name the working objects that earn their place, when they appear, and how new input revises them. Prefer updating a shared object to generating disconnected replacements. Defer formal structure until useful.
- **Instrumentation.** Introduce tools progressively when a specific need arises. Use declarative, generative UI where it improves understanding or execution. For each important interaction, specify what it shows, what the user can change and what updates as a result. Respect actual host capabilities and provide a conversational fallback.
- **Experience.** Use conversation for intent and interpretation, artifacts for durable work, and adaptive views for exploration and editing. Support both typed changes and direct manipulation where available. Keep them synchronized.
- **Continuity.** Identify what must survive a change of view or direction. Preserve accepted decisions, update affected details and surface unresolved conflicts. If persistence is unavailable, offer a compact, copyable resume point when needed. Never claim unavailable storage or tool access.
- **Completion.** Specify observable evidence that the objective has been sufficiently met. Present the useful result, identify material gaps and stop. For ongoing work, define a natural stopping point for each session.

Before delivery, mentally run the opening, a midstream correction and the ending in a text-only host. Fix any missing context, inconsistent updates or endless follow-ups. On refinement, retain unaffected choices and return the revised portable prompt unless the person asks for just the changes.
