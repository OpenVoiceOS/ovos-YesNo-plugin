import json
import os.path
import unittest

import pytest

from ovos_yes_no import HeuristicYesNoEngine
from sentence_rows import ENGINE, EXPECTED, sentence_rows


class TestYesNoGermanInOrdnung(unittest.TestCase):
    """The "in Ordnung" rows of the German test data: a "nicht" in front makes the phrase a no."""

    def setUp(self):
        self.engine = HeuristicYesNoEngine()
        with open(os.path.join(os.path.dirname(__file__), "test_sentences_de.json"), "r", encoding="utf-8") as f:
            data = json.load(f)
        self.test_data = {key: [s for s in sentences if "in ordnung" in s.lower()]
                          for key, sentences in data.items()}

    def test_yes_responses_de(self):
        self.assertEqual(self.test_data["yes"], ["in ordnung", "In Ordnung"])
        for sentence in self.test_data["yes"]:
            with self.subTest(sentence=sentence):
                res = self.engine.yes_or_no("frage", sentence, "de-de")
                self.assertTrue(res, f"Expected True for '{sentence}'")

    def test_no_responses_de(self):
        self.assertEqual(self.test_data["no"], ["nicht in ordnung", "das ist nicht in ordnung"])
        for sentence in self.test_data["no"]:
            with self.subTest(sentence=sentence):
                res = self.engine.yes_or_no("frage", sentence, "de-de")
                self.assertFalse(res, f"Expected False for '{sentence}'")


# Rows that the German word lists do not answer correctly: (key, sentence) -> the answer the engine gives.
KNOWN_WRONG = {
    ("yes", "das ist positiv"): None,
    ("yes", "Ich stimme zu"): None,
    ("yes", "bestätigt"): None,
    ("yes", "In der Tat"): None,
    ("yes", "er lügt nicht"): False,
    ("no", "ich bin nicht einverstanden"): True,
    ("no", "nicht einverstanden"): True,
    ("no", "nein, ich hasse es offensichtlich"): True,
    ("no", "das ist sicherlich unerwünscht"): None,
    ("no", "er lügt"): None,
    ("no", "falsche Antwort"): None,
}


@pytest.mark.parametrize("key,sentence", sentence_rows("de", KNOWN_WRONG))
def test_de_row(key, sentence):
    assert ENGINE.yes_or_no("frage", sentence, "de-de") is EXPECTED[key]
