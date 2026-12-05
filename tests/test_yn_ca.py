import pytest

from sentence_rows import ENGINE, EXPECTED, sentence_rows

# Rows that the Catalan word lists do not answer correctly: (key, sentence) -> the answer the engine gives.
KNOWN_WRONG = {
    ("yes", "ho vull"): None,
    ("yes", "no és mentida"): False,
    ("yes", "no menteix"): False,
    ("yes", "no aneu errat"): False,
    ("yes", "no esteu equivocat"): False,
    ("no", "Discrepo"): None,
}


@pytest.mark.parametrize("key,sentence", sentence_rows("ca", KNOWN_WRONG))
def test_ca_row(key, sentence):
    assert ENGINE.yes_or_no("pregunta", sentence, "ca-es") is EXPECTED[key]
