# Optional standalone editor and saved comparison format

Use the conversation workflow by default. Reading a saved comparison or running a calculation does not require starting the editor.

Use Python 3.9+ and the standard library. Resolve S to the absolute installed skill directory, including when installed by symlink. Run from the user's workspace. Keep private data outside a public checkout. Prefer an existing story path from the conversation. Otherwise use a project-local directory such as stories/<slug>/ and a lowercase hyphenated JSON filename. Inspect the directory before creating anything. If the workspace is read-only, use a native editable artifact or provide a portable handoff.

## Start, continue, and revise

1. For a new investigation run `python3 "$S/scripts/studio.py" new airlines.json "Are schedules getting longer?"`. When resuming, read the current file, check revision, notes, next test and existing sources. Preserve edits. Never initialize over it.
2. Work on a copy of that JSON and run `python3 "$S/scripts/studio.py" import airlines.json proposed.json`. Preserve id and revision. Import checks links and snapshots the prior revision in .airlines-history. If stale, reload the current version and merge the intended change. Restore an earlier snapshot by copying its content into a proposed file with the current revision, then import. Do not edit the canonical file in place.
3. Only when the user requests the standalone editor, run `python3 "$S/scripts/studio.py" open airlines.json` and share the printed loopback URL. Leave the process available while the user edits. Save revision commits changes. Reload after programmatic changes. Use a single writer per story. A local-only server cannot serve a remote user. In that case provide a supported native experience or a reviewed reader edition.
4. Use Story for intention and unresolved tests, Evidence for sources and observations, Narrative for linked prose, Visuals for chart options, Data for sorting and filtering, Atlas to compare the first visual in three encodings, Chart Doctor for basic checks and Preview for reading. A saved draft can be incomplete. Review every dependent finding and visual after any change. An existing open tab must reload to see an imported revision.
5. Read integrity.md and review.md. Recompute the headline from raw inputs or a separately checked aggregate. Check the strongest competing explanation, small screens, labels, source links and disclosure risk. Run `python3 "$S/scripts/studio.py" check airlines.json`. After substantive editorial review, run the same command with approve then check. Approval records a content fingerprint. It does not verify facts or authorize sharing. Export with `python3 "$S/scripts/studio.py" export airlines.json reader.html` to a fresh path. Inspect the result. The reader includes linked evidence, limitations and sources. Keep private fields out of all published records. Never publish automatically.

## Data contract

A story stores id, revision, question, audience, headline, notes, next, labels (two comparison names) and four ordered lists. IDs are stable and unique across lists. Example records below are illustrative.

```json
{
  "sources":[{"id":"s1","title":"Transit log","url":"trips.csv"}],
  "evidence":[{"id":"e1","source":"s1","unit":"Mean minutes","method":"Completed weekday trips by line, arithmetic mean","limits":"Two weeks only","rows":[["North",8,10],["South",6,5]]}],
  "findings":[{"id":"f1","evidence":"e1","claim":"Travel times diverged by line.","alternative":"Service disruptions may differ."}],
  "views":[{"id":"v1","finding":"f1","title":"Change in minutes","type":"change","annotation":"North took two minutes longer."}]
}
```

Use paired, change or table. Changes in percentage levels are percentage points. Each finding links one evidence record. For joins document all inputs in method and cite a reproducible source manifest. Store analysis scripts, source dates, checksums, definitions, units, exclusion counts, uncertainty and sensitivity checks alongside the story. Record meaningful editorial decisions and outstanding work in notes and next. Keep raw identifiers and credentials out of the editor.

## Data preparation

Run `python3 "$S/scripts/analyze.py" trips.csv` for counts, missing values, top values and numeric summaries including ten equal-width bin counts (constant series use one). Keep profiles private. Inspect missing codes and numeric IDs before interpreting. For an aggregate run `python3 "$S/scripts/analyze.py" trips.csv --pair line year 2020 2025 minutes --metric median`. Check counts, unmatched groups, missing rows and excluded periods. Copy labels and rows to the story and document selection. Mean, median and sum operate on unweighted nonblank observations in memory. Never average rates with unequal denominators. Use a dedicated analysis script or Data for weighting, uncertainty, time series, causal inference, multi-source joins or large inputs. Keep missing distinct from zero.

## Beyond two groups

The bundled comparison editor is one instrument. Do not squeeze a distribution, map, long series or simulation into its two columns. For these use Visualize, a native Page or a separate reproducible rendering from the same evidence. Record the artifact path and revision in notes, include a checked comparison or exact table in the story where appropriate, and review external artifacts separately. Reader export covers the bundled views only. A conversation-only critique can stay in chat.

## Learning and follow-up

After a substantive correction record what changed, why, affected IDs and remaining uncertainty. For reusable lessons add a project-local knowledge note with context, source, limits and whether it is evidence, judgment or preference. Revisit it on related work. For explicitly authorized monitoring, record dataset, cadence, change threshold, affected stories and stopping condition in the host scheduler. Report material changes only.
