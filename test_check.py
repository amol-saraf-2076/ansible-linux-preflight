import json
import unittest
from pathlib import Path
from check import assess


class Maintenance(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("facts.json").read_text())

    def test_healthy(self):
        self.assertFalse(assess(self.data))

    def test_full(self):
        self.data["mounts"][0]["size_available"] = 1000
        self.assertTrue(assess(self.data))

    def test_incomplete(self):
        self.data["mounts"] = []
        self.assertTrue(assess(self.data))
