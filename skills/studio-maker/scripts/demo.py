"""Build once, then exercise three independent projects with synthetic evidence."""
import sys
import tempfile
from pathlib import Path

from studio import ROOT, dump, run


def demo(out):
    package = Path(run("build", ROOT / "examples/experimentation.json", out))
    print(package)
    projects = [
        ("signup", "Should we shorten signup?", "Randomized pilot, compare completion rates.",
         ["Original 40/100", "Short 90/200"],
         "Short gained 5 percentage points. Sampling uncertainty could explain the gap.",
         "Keep the original pending a sufficiently powered test."),
        ("build-time", "Should we enable caching?", "Compare the same commits, always uncached first.",
         ["Commit A: 50s versus 30s", "Commit B: 60s versus 45s"],
         "Savings were 20s and 15s, but warm-up may explain both.",
         "Counterbalance the order before enabling caching."),
        ("interviews", "Is the new label understandable?", "Ask readers to paraphrase the label.",
         ["Reader A understood it", "Reader B interpreted it as deletion"],
         "The deletion interpretation exposes ambiguity. Two readers cannot establish prevalence.",
         "Revise the label before testing it again.")
    ]
    for slug, goal, plan, rows, finding, decision in projects:
        path = Path(out) / (slug + ".json")
        run("start", path, package / "studio.json", goal)
        for kind, content, links, status in [
            ("protocol", [plan], [], "working"),
            ("observations", rows, ["protocol"], "evidence"),
            ("decision", [finding, decision], ["observations"], "final")
        ]:
            snapshot = dict(content=content, links=links, sources=["Synthetic demo"], status=status)
            run("apply", path, dump(dict(action="create", id=kind, kind=kind,
                                         purpose=goal, snapshot=snapshot)))
        print(run("view", path, "observations"))
        print(run("view", path, "decision"))
        run("apply", path, dump(dict(action="complete", checks=[finding, decision])))


if __name__ == "__main__":
    demo(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp())
