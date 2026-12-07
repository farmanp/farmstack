"""Offline, reviewer-mediated evaluation of real Studio conversations."""
import argparse
import json
from pathlib import Path

CASES = json.loads(Path(__file__).with_name("cases.json").read_text())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def score(record):
    case = CASES[record["case"]]
    replies = record["replies"]
    require(len(replies) == len(case["turns"]) and all(r.strip() for r in replies),
            "capture every turn before scoring")
    require(record["source"].strip(), "identify the run")
    marks = record["marks"]
    require(set(marks) == set(case["checks"]), "score each dimension exactly once")
    for key, mark in marks.items():
        require(mark["result"] in ("met", "missed", "unobserved"), key)
        i = mark["turn"]
        require(type(i) is int and 1 <= i <= len(replies), "invalid evidence turn")
        require(mark["quote"].strip() and mark["quote"] in replies[i-1],
                f"{key} needs an exact excerpt from turn {i}")
        require(mark["reason"].strip(), "explain the judgment")
    outcomes = [m["result"] for m in marks.values()]
    return "failed" if "missed" in outcomes else "incomplete" if "unobserved" in outcomes else "passed"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["list", "start", "next", "record", "review", "report"])
    parser.add_argument("path", nargs="?", type=Path)
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--source")
    parser.add_argument("--reply", type=Path)
    args = parser.parse_args()
    path = args.path
    if args.command == "list":
        for name, case in CASES.items():
            print(name, "reserved" if case.get("reserved") else "development")
        return
    require(path, "supply a run file")
    if args.command == "report":
        results = {}
        for file in sorted(path.glob("*.json")):
            record = json.loads(file.read_text())
            name = record["case"]
            result = score(record) if record["marks"] else "incomplete"
            results.setdefault(name, []).append(result)
            print(file.name, name, record["source"], result)
            for key, mark in record["marks"].items():
                print(" ", key, mark["result"], "turn", mark["turn"], mark["reason"])
        print("Not run:", ", ".join(sorted(set(CASES) - results.keys())) or "none")
        return int(any(r != "passed" for runs in results.values() for r in runs)
                   or set(CASES) != results.keys())
    if args.command == "start":
        require(args.case and args.source, "supply --case and --source")
        record = dict(case=args.case, source=args.source, replies=[], marks={})
        with path.open("x") as f:
            json.dump(record, f, indent=2)
    record = json.loads(path.read_text())
    case = CASES[record["case"]]
    replies = record["replies"]
    if args.command == "record":
        require(args.reply and len(replies) < len(case["turns"]), "need a pending turn and --reply")
        reply = args.reply.read_text().strip()
        require(reply, "empty reply")
        replies.append(reply)
        path.write_text(json.dumps(record, indent=2))
    if len(replies) < len(case["turns"]):
        print(case["turns"][len(replies)])
    elif args.command == "review":
        for key, rule in case["checks"].items():
            print(key, rule)
            record["marks"][key] = dict(result=input("met/missed/unobserved > "),
                turn=int(input("Turn number > ")), quote=input("Exact excerpt > "),
                reason=input("Reason and artifact evidence > "))
        print(score(record))
        path.write_text(json.dumps(record, indent=2))
    else:
        print("Ready for review")


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError, KeyError, TypeError) as error:
        raise SystemExit(f"Invalid evaluation: {error}")
