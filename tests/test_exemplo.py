import pytest

from projeto.exemplo import saudacao


def test_saudacao():
    assert saudacao("SicoloS") == "Olá, SicoloS!"


def test_saudacao_nome_vazio():
    with pytest.raises(ValueError):
        saudacao("   ")
