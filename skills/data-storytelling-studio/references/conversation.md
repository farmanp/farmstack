# Conversation workflow

Use the user's words as the controls. Begin from the latest question, active evidence and existing choices. Generate only the instrument that advances this turn. Do not make the user navigate a dashboard to get an answer.

## Choose the next instrument

| Intent | Analytical work | In-chat experience |
| --- | --- | --- |
| Find a story | Check source access, dates, grain and competing hypotheses | Offer distinct questions with a revealing comparison and a way each could be wrong. Where useful, let readers choose a candidate to investigate. |
| Select a candidate | Retrieve records, check coverage and run a first test | Show the actual result, counterexample and most useful comparison. |
| Explore data | Profile missingness, types, duplicates and distributions | Filter, sort or drill into groups. Show the visible denominator and empty states. |
| Compare designs | Hold observations, units and domain assumptions fixed | Switch between appropriate encodings. Explain which reader task each favors. |
| Improve a chart | Inspect the original, verify values and identify the main risk | Show the correction alongside the original when available. Preserve annotations and edits. |
| Challenge a claim | Recompute the measure, test a rival explanation and check sensitivity | Let the reader inspect evidence, assumptions, exclusions and changes in the conclusion. |
| Compose or revise | Match every consequential claim to reviewed evidence | Write the story directly in chat with inline figures at the relevant passages. Carry forward accepted wording. |
| Resume | Read the current record, compare source versions and identify unfinished tests | Continue at the next decision. Recreate a relevant view from saved evidence when useful. |

## Hand off reviewed results

Keep the analytical source of truth outside the visual. Use Data to produce a compact set of rows plus the population, period, units, grouping, sample sizes, method, uncertainty and source references. Distinguish observations from modeled scenarios. Calculate sensitivity variants before embedding them, or use checked arithmetic over the embedded rows. Never manufacture data to populate a control. Suppress sensitive fields and avoid exposing raw data in the visual.

Use Visualize's installed instructions for controls, state, accessibility and output. Verify the initial state, an alternate selection, extremes and missing groups against the analysis. Label the units and show whether a change is percent or percentage points. Keep sources and consequential caveats near the result, respecting the rendering contract. Avoid fictitious ChatKit payloads and nonfunctional buttons.

Presentation-only changes such as sorting or highlighting stay local. For a new query or deeper investigation, use the supported follow-up action with the selected context if available, otherwise accept the next chat message. A local control cannot silently run Data, modify a file or publish. Restore meaningful selections only when actually supplied by the host or user. If the choice is absent and essential, ask for it.

## Keep one living record

For substantive investigations, look in the current project for a matching story and analysis before creating anything. Reuse an existing JSON story, project document or native artifact. For an existing comparison JSON, read operations.md and use its revision-safe import without opening the editor. Preserve IDs, prior decisions and source provenance. Keep other views beside the record with their references. Do not force multi-period data into paired columns.

For a new investigation without an existing format use a project-local stories/<slug>/story.md outside the installed skill and public checkout. Keep a stable ID, revision, audience, question, source versions, analysis path, evidence IDs, findings, chart choices, limitations, decisions and next test as they arise. Keep raw inputs private. Snapshot the previous revision before meaningful edits, reread before saving and reconcile concurrent changes. A short question or one-off critique needs no files. If persistence is unavailable, leave a brief handoff in chat.

A changed source invalidates dependent numbers, visual inputs and narrative claims. Rerun the affected analysis, revise the story and render the current view in the new reply. Earlier messages may retain old values. Treat visual state as a convenience, never as durable storage. Keep drafts private until sharing is requested.

## Regression scenarios

- “Open Studio” shows the inline question field and eight actions even with a saved investigation. “Continue existing work” resumes it in chat without a port, link or editor.
- “Show the same flights under the earlier schedule” holds observed flight records fixed, labels the simulated benchmark and shows the matched count. A route switch updates every dependent figure.
- “Only include mornings” recomputes the sample from source records if the stored aggregates lack departure times. Never relabel a full-day result.
- “Rewrite the headline” preserves the evidence and updates the saved wording without generating unnecessary controls.
- “Launch the standalone editor” uses the optional guide. “Back to chat” resumes from saved revisions.
- With neither plugin available the investigation still returns a supported comparison in chat and discloses unavailable interaction.
