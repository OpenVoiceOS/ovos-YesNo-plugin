import glob
import json
import os.path
import re
import unittest

import ovos_yes_no
from ovos_yes_no import HeuristicYesNoEngine

LOCALE = os.path.join(os.path.dirname(ovos_yes_no.__file__), "locale")


class TestYesNoKab(unittest.TestCase):
    """The kab-DZ word lists answer for their own entries."""

    def setUp(self):
        self.engine = HeuristicYesNoEngine()
        with open(os.path.join(LOCALE, "kab-DZ", "yesno.json"), encoding="utf-8") as f:
            self.words = json.load(f)

    def test_first_yes_entries(self):
        for word in self.words["yes"][:2]:
            with self.subTest(word=word):
                self.assertIs(self.engine.yes_or_no("question", word, "kab-DZ"), True)
        self.assertEqual(self.words["yes"][:2], ["ih", "wah"])

    def test_first_no_entries(self):
        for word in self.words["no"][:2]:
            with self.subTest(word=word):
                self.assertIs(self.engine.yes_or_no("question", word, "kab-DZ"), False)
        self.assertEqual(self.words["no"][:2], ["ala", "mačči"])


class TestNoExportPrefix(unittest.TestCase):
    """No locale entry carries a `<key>[<n>]:` export prefix."""

    def test_all_locales(self):
        files = sorted(glob.glob(os.path.join(LOCALE, "*", "yesno.json")))
        self.assertGreaterEqual(len(files), 22)
        prefix = re.compile(r"^\w+\[\d+\]:")
        for fname in files:
            with open(fname, encoding="utf-8") as f:
                resources = json.load(f)
            for key, words in resources.items():
                bad = [w for w in words if prefix.match(w)]
                with self.subTest(file=os.path.relpath(fname, LOCALE), key=key):
                    self.assertEqual(bad, [])
