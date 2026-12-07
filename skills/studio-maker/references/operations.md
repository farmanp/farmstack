# Local session guide

Use Python 3.9+ and the standard library. Set M to the absolute studio-maker directory. Run from a writable workspace. Substitute your own paths and objective.

~~~sh
s="$M/scripts/studio.py"
python3 "$s" build "$M/examples/research.json" packages
python3 "$s" validate packages/research-studio/studio.json
python3 "$s" start work.json packages/research-studio/studio.json 'Which records resolve the discrepancy?'
python3 "$s" apply work.json <<'JSON'
{"action":"create","id":"q1","kind":"question","purpose":"Scope the discrepancy","snapshot":{"content":["Are both reports using calendar years?"],"sources":[],"links":[],"status":"working"}}
JSON
python3 "$s" view work.json q1
python3 "$s" show work.json q1
python3 "$s" show work.json
~~~

Use apply with one JSON object on stdin. An edit supplies a full new snapshot including retained sources and links. Use the zero-based view index printed by view and the current revision as base. Restore an older snapshot by resubmitting its fields without revision against the latest base. IDs are unique within a session. Each content entry is a text block or labeled row. Use linked items for independently evolving evidence.

~~~json
{"action":"edit","id":"q1","view":0,"base":1,"snapshot":{"content":["Which fiscal year does each report cover?"],"sources":[],"links":[],"status":"working"}}
~~~

Record a change with {"action":"note","field":"decisions","value":"Compare fiscal years"}. Other fields are objectives and issues. Append resolutions explicitly. Close with {"action":"complete","checks":["Evidence for criterion one"]} using one entry per criterion in order. Closure is read-only. Review sufficiency yourself. The runtime checks shape and count only.

The package contains SKILL.md for discovery, studio.json for launch and prompt.md for pasting into chat. Copy the generated folder into a project's .agents/skills directory for discovery in a fresh session. Keep Studio Maker installed for disk operations. Session files contain private plaintext and an embedded definition. Use one writer at a time. No automatic sync, database, API calls or global installation.

The interaction schema binds views to artifact kinds, resolved to an ID by view. Inspect reads the current snapshot. Edit replaces its content, links, sources and status in a new revision. No declared commands execute. The terminal adapter shows text and accepts JSON via apply. Chat translates ordinary language. Rich controls require a separate verified adapter. The original Data Storytelling editor uses its own format. Never open a Maker session as an editor file.
