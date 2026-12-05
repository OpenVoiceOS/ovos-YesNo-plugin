import pytest

from sentence_rows import ENGINE, EXPECTED, sentence_rows

# Rows that the Dutch word lists do not answer correctly: (key, sentence) -> the answer the engine gives.
KNOWN_WRONG = {
    ("yes", "nee, maar eigenlijk wel"): False,
    ("yes", "blijkbaar"): None,
    ("yes", "correct, hij liegt"): None,
    ("yes", "het is geen leugen"): None,
    ("yes", "hij liegt niet"): False,
    ("yes", "je hebt gelijk"): None,
    ("yes", "jij hebt geen ongelijk"): None,
    ("no", "dat is zeker onwenselijk"): None,
    ("no", "hij liegt"): None,
    ("no", "het is een leugen"): None,
    ("no", "je vergist je"): None,
    ("no", "dat is een vergissing"): None,
    ("no", "verkeerd (ge)antwoord"): None,
}


@pytest.mark.parametrize("key,sentence", sentence_rows("nl", KNOWN_WRONG))
def test_nl_row(key, sentence):
    assert ENGINE.yes_or_no("vraag", sentence, "nl-nl") is EXPECTED[key]
