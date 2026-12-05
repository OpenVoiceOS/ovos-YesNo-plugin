import glob
import json
import os.path
import re

import pytest

import ovos_yes_no
from sentence_rows import ENGINE

LOCALE = os.path.join(os.path.dirname(ovos_yes_no.__file__), "locale")
EXPECTED = {"yes": True, "neutral_yes": True, "no": False, "neutral_no": False}

with open(os.path.join(LOCALE, "kab-DZ", "yesno.json"), encoding="utf-8") as f:
    WORDS = json.load(f)


def test_kab_lists():
    assert set(WORDS) == set(EXPECTED)
    assert WORDS["yes"][:2] == ["ih", "wah"]
    assert WORDS["no"][:2] == ["ala", "mačči"]
    assert sum(len(words) for words in WORDS.values()) == 39


@pytest.mark.parametrize("key,entry", [(key, entry) for key, words in WORDS.items() for entry in words])
def test_kab_entry_answers_as_its_list(key, entry):
    assert ENGINE.yes_or_no("question", entry, "kab-DZ") is EXPECTED[key]


@pytest.mark.xfail(strict=True, reason="kab: the answer is True, 'qebleɣ' is a yes entry and this phrase is in no list")
def test_kab_negated_yes_word():
    assert ENGINE.yes_or_no("question", "ur qebleɣ ara", "kab-DZ") is False


def test_no_export_prefix_in_any_locale():
    """No locale entry carries a `<key>[<n>]:` export prefix."""
    files = sorted(glob.glob(os.path.join(LOCALE, "*", "yesno.json")))
    assert len(files) >= 22
    prefix = re.compile(r"^\w+\[\d+\]:")
    bad = {}
    for fname in files:
        with open(fname, encoding="utf-8") as f:
            for key, words in json.load(f).items():
                hits = [w for w in words if prefix.match(w)]
                if hits:
                    bad[(os.path.relpath(fname, LOCALE), key)] = hits
    assert bad == {}
