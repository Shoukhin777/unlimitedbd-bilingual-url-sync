# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_mapping(self):
        self.assertEqual(run(E)["mappings"][0]["en"],"/en/new")
    def test_redirect(self):
        self.assertEqual(len(run(E)["redirects"]),2)
    def test_incomplete(self):
        self.assertFalse(run(E)["safe"])
    def test_duplicate(self):
        d=copy.deepcopy(E);d["pages"].append(d["pages"][0]);self.assertEqual(run(d)["mappings"],[])
    def test_traversal(self):
        d=copy.deepcopy(E);d["pages"][0]["path"]="/bn/%2e%2e/bad";self.assertRaises(ValueError,run,d)
    def test_external(self):
        d=copy.deepcopy(E);d["pages"][0]["path"]="//example.test/a";self.assertRaises(ValueError,run,d)
