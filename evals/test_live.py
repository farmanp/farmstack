import unittest
from copy import deepcopy
from live import revised


class RevisionTests(unittest.TestCase):
    def test_substitution_and_history_loss(self):
        old = {"items":[{"id":"a", "kind":"finding", "history":[{"content":["before"]}]}]}
        new = deepcopy(old)
        a = new["items"][0]
        a["history"].append({"content":["after"]})
        self.assertEqual(revised(old, new), ["a"])
        a["id"] = "b"
        self.assertFalse(revised(old, new))
        a["id"] = "a"
        a["history"].pop(0)
        self.assertFalse(revised(old, new))
