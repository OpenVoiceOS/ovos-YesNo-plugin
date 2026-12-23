import pytest

from ovos_yes_no import HeuristicYesNoEngine


def test_a_member_takes_its_macrolanguage():
    engine = HeuristicYesNoEngine()
    engine.resources = {"ar-SA": {}, "zh-CN": {}, "pt-BR": {}}
    assert engine._match_lang("arb") == "ar-SA"
    assert engine._match_lang("cmn") == "zh-CN"
    assert engine._match_lang("pt") == "pt-BR"
    with pytest.raises(ValueError):
        engine._match_lang("ja-JP")
