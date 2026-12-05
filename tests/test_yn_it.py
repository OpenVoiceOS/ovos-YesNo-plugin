import pytest

from sentence_rows import ENGINE, EXPECTED, sentence_rows

# Rows that the Italian word lists do not answer correctly: (key, sentence) -> the answer the engine gives.
KNOWN_WRONG = {
    ("yes", "concordato"): None,
    ("yes", "Infatti"): None,
    ("yes", "non è una bugia"): False,
    ("yes", "non sta mentendo"): None,
    ("yes", "non ti sbagli"): None,
    ("yes", "non è sbagliato"): False,
    ("no", "non c'è modo"): None,
    ("no", "non credo proprio"): None,
    ("no", "Non credo"): None,
    ("no", "per favore non farlo"): True,
    ("no", "non era d'accordo"): None,
    ("no", "sì, non lo voglio di sicuro"): True,
    ("no", "questo è certamente indesiderabile"): True,
    ("no", "sta mentendo"): None,
    ("no", "ti sbagli"): None,
    ("no", "risposta sbagliata"): None,
}


@pytest.mark.parametrize("key,sentence", sentence_rows("it", KNOWN_WRONG))
def test_it_row(key, sentence):
    assert ENGINE.yes_or_no("domanda", sentence, "it-it") is EXPECTED[key]
