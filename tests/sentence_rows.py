import json
import os.path

import pytest

from ovos_yes_no import HeuristicYesNoEngine

ENGINE = HeuristicYesNoEngine()
EXPECTED = {"yes": True, "no": False, "null": None}


def sentence_rows(code: str, known_wrong: dict) -> list:
    """Every row of test_sentences_<code>.json as (key, sentence).

    known_wrong maps a (key, sentence) row to the wrong answer the engine gives; that row is a strict xfail.
    """
    with open(os.path.join(os.path.dirname(__file__), f"test_sentences_{code}.json"), encoding="utf-8") as f:
        data = json.load(f)
    rows = [(key, sentence) for key, sentences in data.items() for sentence in sentences]
    unknown = set(known_wrong) - set(rows)
    assert not unknown, f"known_wrong rows that are not in the data: {unknown}"
    return [pytest.param(key, sentence, marks=pytest.mark.xfail(
        strict=True, reason=f"{code}: the answer is {known_wrong[(key, sentence)]}, the row is a {key}"))
            if (key, sentence) in known_wrong else (key, sentence)
            for key, sentence in rows]
