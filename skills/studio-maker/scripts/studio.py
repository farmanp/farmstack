"""Local Studio package compiler and single-writer session adapter."""
import json
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)


def read(path):
    return json.loads(Path(path).read_text(encoding="utf8"))


def save(path, value):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf8") as f:
        f.write(dump(value) + "\n")
    os.replace(f.name, path)


# Closed subset of JSON Schema used by the bundled, trusted schemas only.
def validate(x, schema, at="$"):
    kind = schema["type"]
    types = dict(object=dict, array=list, string=str, integer=int)
    require(type(x) is types[kind], f"{at} expected {kind}")
    if "enum" in schema:
        require(x in schema["enum"], f"{at} unsupported value")
    if kind == "object":
        props = schema["properties"]
        require(set(schema["required"]) <= x.keys() <= props.keys(), f"{at} check fields {list(props)}")
        for k, v in x.items():
            validate(v, props[k], at + "." + k)
    elif kind == "array":
        require(len(x) >= schema.get("minItems", 0), at + " too short")
        for i, v in enumerate(x):
            validate(v, schema["items"], f"{at}[{i}]")
    elif kind == "string":
        require(x.strip() and re.search(schema.get("pattern", ""), x), at + " invalid string")
    else:
        require(x >= schema["minimum"], at + " invalid revision")


def check(x, name):
    validate(x, read(ROOT / "references" / (name + ".schema.json")))


def definition(d):
    check(d, "definition")
    require(len(d["id"]) <= 64 and len(d["mission"]) <= 1024, "skill metadata too long")
    kinds = d["artifacts"]
    require(len(set(kinds)) == len(kinds), "duplicate artifact type")
    for view in d["views"]:
        check(view, "interaction")
        require(view["binding"] in kinds, "unknown binding")
        require("inspect" in view["actions"], "views must permit inspection")
    require(set(kinds) == {v["binding"] for v in d["views"]}, "missing representation")
    return d


def package(source, target):
    d = definition(read(source))
    prompt = (ROOT / "references/principles.md").read_text() + "\n" + "\n\n".join(
        key.title() + "\n" + ("\n".join(v) if isinstance(v, list) else v)
        for key, v in d.items() if key not in ("id", "version", "schema", "views", "evaluation"))
    for v in d["views"]:
        prompt += f'\n\n{v["purpose"]} ({v["binding"]}, {v["component"]}). Allowed actions: {", ".join(v["actions"])}. If {v["requires"]} is unavailable, {v["fallback"]}'
    folder = Path(target) / d["id"]
    folder.mkdir(parents=True)
    save(folder / "studio.json", d)
    (folder / "prompt.md").write_text(prompt + "\n")
    header = f'---\nname: {d["id"]}\ndescription: {json.dumps(d["mission"])}\n---\n'
    (folder / "SKILL.md").write_text(header + """
Use the attached studio.json as the definition. For filesystem sessions use the
installed studio-maker skill's scripts/studio.py and references/operations.md.
Read current state before edits and show the resulting view. Without that skill
use the in-chat fallback below.
""" + prompt + "\n")
    return str(folder)


def verify(s):
    check(s, "session")
    d = definition(s["definition"])
    ids = [a["id"] for a in s["items"]]
    require(len(set(ids)) == len(ids), "duplicate id")
    for a in s["items"]:
        require(a["kind"] in d["artifacts"], "unknown kind")
        for i, r in enumerate(a["history"], 1):
            require(r["revision"] == i and set(r["links"]) <= set(ids) - {a["id"]}, "invalid revision or links")
    if s["completion"]:
        require(s["items"] and len(s["completion"]) == len(d["completion"]), "invalid closure")
    return s


def find(s, key):
    for a in s["items"]:
        if a["id"] == key:
            return a
    raise ValueError("unknown artifact")


def apply(s, event):
    op = event["action"]
    require(op in ("create", "edit", "note", "complete"), "unknown action")
    check(event, op)
    require(not s["completion"], "session complete")
    if op == "note":
        s[event["field"]].append(event["value"])
    elif op == "complete":
        require(s["items"] and len(event["checks"]) == len(s["definition"]["completion"]), "supply evidence per criterion")
        s["completion"] = event["checks"]
    else:
        if op == "create":
            a = dict(id=event["id"], kind=event["kind"], purpose=event["purpose"], history=[])
            s["items"].append(a)
        else:
            a = find(s, event["id"])
            require(event["base"] == len(a["history"]), "stale revision")
            v = s["definition"]["views"][event["view"]]
            require(v["binding"] == a["kind"] and op in v["actions"], "forbidden edit")
        a["history"].append(dict(event["snapshot"], revision=len(a["history"]) + 1))
    return verify(s)


def run(cmd, path, *args):
    p = Path(path)
    if cmd == "build":
        return package(p, *args)
    if cmd == "validate":
        return definition(read(p))["id"]
    if cmd == "start":
        s = verify(dict(definition=definition(read(args[0])), objectives=[args[1]],
                        decisions=[], issues=[], items=[], completion=[]))
        with p.open("x") as f:
            f.write(dump(s))
        return s["objectives"]
    s = verify(read(p))
    if cmd == "show":
        return find(s, args[0]) if args else s
    if cmd == "apply":
        event = json.loads(args[0]) if args else json.load(sys.stdin)
        require(isinstance(event, dict), "expected action object")
        save(p, apply(s, event))
        return "saved"
    require(cmd == "view", "unknown command")
    a = find(s, args[0])
    r = a["history"][-1]
    views = [(i, v) for i, v in enumerate(s["definition"]["views"]) if v["binding"] == a["kind"]]
    lines = [s["objectives"][-1], f'{a["id"]} · r{r["revision"]} · {r["status"]}', a["purpose"]]
    for i, v in views:
        lines.append(f'{i} {v["component"]} · {v["purpose"]} · {v["fallback"]} [{", ".join(v["actions"])}]')
    component = views[0][1]["component"]
    for i, block in enumerate(r["content"], 1):
        prefix = {"collection": "• ", "comparison": f"[{i}] ", "editor": f"{i}. ", "text": ""}
        lines.append(prefix[component] + block)
    lines.append("Sources: " + ", ".join(r["sources"]) + " | Links: " + ", ".join(r["links"]))
    return "\n".join(lines)


if __name__ == "__main__":
    try:
        result = run(*sys.argv[1:])
        print(result if isinstance(result, str) else dump(result))
    except (ValueError, OSError, IndexError, TypeError, AttributeError, KeyError) as error:
        sys.exit(f"Studio error: {error}")
