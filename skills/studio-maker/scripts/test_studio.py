import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from studio import ROOT, definition, read, run


class StudioTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)
        self.file = self.out / "session.json"
        self.source = ROOT / "examples/data.json"
        run("start", self.file, self.source, "Explain ridership")
        self.snap = dict(content=["Estimate"], links=[], sources=[], status="working")
        self.create = dict(action="create", id="lead", kind="story", purpose="Brief", snapshot=self.snap)
        self.send(self.create)

    def send(self, event):
        return run("apply", self.file, json.dumps(event))

    def test_packages(self):
        for source in (ROOT / "examples").glob("*.json"):
            folder = Path(run("build", source, self.out))
            self.assertEqual(read(source), read(folder / "studio.json"))
            self.assertIn(read(source)["mission"], (folder / "prompt.md").read_text())
            self.assertTrue((folder / "SKILL.md").is_file())
            with self.assertRaises(FileExistsError):
                run("build", source, self.out)

    def test_invalid_views(self):
        for change in [dict(component="script"), dict(binding="../file"),
                       dict(actions=["shell"]), dict(command="touch x")]:
            d = read(self.source)
            d["views"][0].update(change)
            with self.assertRaises(ValueError):
                definition(d)

    def test_refusal_preserves_state(self):
        before = self.file.read_bytes()
        edit = dict(action="edit", view=0, base=1, id="lead", snapshot=self.snap)
        for event in [self.create, dict(edit, base=2), dict(edit, view=1),
                      dict(edit, view=-1), dict(edit, action="run"), dict(edit, tool="shell"),
                      dict(edit, snapshot=dict(self.snap, links=["missing"])),
                      dict(action="complete", checks=["insufficient"])]:
            with self.assertRaises(ValueError):
                self.send(event)
            self.assertEqual(before, self.file.read_bytes())

    def test_recovery(self):
        subprocess.run(["sh", ROOT / "scripts/data-demo.sh", self.out], check=True, capture_output=True)
        s = run("show", self.out / "transit.json")
        self.assertEqual(["counts", "lead"], [a["id"] for a in s["items"]])
        first, last = s["items"][1]["history"]
        self.assertEqual((1, 2), (first["revision"], last["revision"]))
        self.assertNotEqual(first["content"], last["content"])
        self.assertEqual(["counts"], last["links"])
        self.assertTrue(s["completion"])
        with self.assertRaises(ValueError):
            run("apply", self.out / "transit.json", json.dumps(self.create | {"id":"other"}))

    def test_reuse_across_projects(self):
        import sys
        subprocess.run([sys.executable, ROOT / "scripts/demo.py", self.out],
                       check=True, capture_output=True)
        package = self.out / "experimentation-studio"
        original = {p: p.read_bytes() for p in package.iterdir()}
        files = [self.out / (slug + ".json") for slug in ("signup", "build-time", "interviews")]
        sessions = [run("show", f) for f in files]
        for session in sessions:
            self.assertEqual(session["definition"], read(package / "studio.json"))
            self.assertTrue(session["completion"])
            self.assertNotIn(session["objectives"][0], (package / "prompt.md").read_text())
        self.assertEqual(len({s["objectives"][0] for s in sessions}), 3)
        saved = [f.read_bytes() for f in files]
        new = self.out / "replication.json"
        run("start", new, package / "studio.json", "Repeat with reversed order")
        self.assertEqual(run("show", new)["items"], [])
        run("apply", new, json.dumps(dict(action="create", id="observations",
            kind="observations", purpose="Time trials", snapshot=self.snap)))
        run("apply", new, json.dumps(dict(action="edit", id="observations", base=1,
            view=2, snapshot=dict(self.snap, content=["Corrected timing 42s"]))))
        self.assertEqual(len(run("show", new, "observations")["history"]), 2)
        self.assertEqual(saved, [f.read_bytes() for f in files])
        self.assertEqual(original, {p: p.read_bytes() for p in package.iterdir()})

    def test_goal_history(self):
        self.send(dict(action="note", field="objectives", value="Compare routes"))
        self.assertEqual(run("show", self.file)["objectives"], ["Explain ridership", "Compare routes"])


if __name__ == "__main__":
    unittest.main()
