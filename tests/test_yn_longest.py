import json
import os.path
import tempfile
import unittest
from unittest.mock import patch

import ovos_yes_no
from ovos_yes_no import HeuristicYesNoEngine


class TestLongestEntryDecides(unittest.TestCase):
    """A yes entry inside a no phrase is not a yes, wherever the no phrase is in its list."""

    def test_dutch_no_phrase_after_its_prefix(self):
        # nl-NL lists "niet" before "niet mee eens", and "mee eens" is a yes entry
        engine = HeuristicYesNoEngine()
        for sentence in ("niet mee eens", "ik ben het er niet mee eens"):
            with self.subTest(sentence=sentence):
                self.assertIs(engine.yes_or_no("vraag", sentence, "nl-nl"), False)

    def test_entry_order_does_not_change_the_answer(self):
        with open(os.path.join(os.path.dirname(ovos_yes_no.__file__), "locale", "de-DE", "yesno.json"),
                  encoding="utf-8") as f:
            data = json.load(f)
        self.assertLess(data["no"].index("nicht in ordnung"), data["no"].index("nicht"))
        data["no"].remove("nicht in ordnung")
        data["no"].append("nicht in ordnung")
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "locale", "de-DE"))
            with open(os.path.join(tmp, "locale", "de-DE", "yesno.json"), "w", encoding="utf-8") as f:
                json.dump(data, f)
            with patch.object(ovos_yes_no, "__file__", os.path.join(tmp, "__init__.py")):
                moved = HeuristicYesNoEngine()
        shipped = HeuristicYesNoEngine()
        for sentence, expected in (("nicht in ordnung", False), ("das ist nicht in ordnung", False),
                                   ("in ordnung", True), ("nicht", False)):
            with self.subTest(sentence=sentence):
                self.assertIs(shipped.yes_or_no("frage", sentence, "de-de"), expected)
                self.assertIs(moved.yes_or_no("frage", sentence, "de-de"), expected)

    def test_neutral_no_word_after_a_no_phrase_stays_no(self):
        # the double-negative check reads the no entry in file order, not the longest one
        engine = HeuristicYesNoEngine()
        for sentence, lang in (("non estou de acordo é mentira", "gl-es"),
                               ("non estou de acordo, erro", "gl-es"),
                               ("non estou dacordo está errado", "gl-es"),
                               ("non estou de acordo é incorrecto", "gl-es"),
                               ("niet waar, fout", "nl-nl")):
            with self.subTest(sentence=sentence):
                self.assertIs(engine.yes_or_no("question", sentence, lang), False)
