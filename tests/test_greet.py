import pytest

from projeto.greet import greet


def test_greet() -> None:
    assert greet("SicoloS") == "Olá, SicoloS!"


def test_greet_rejects_blank_name() -> None:
    with pytest.raises(ValueError, match="name must not be empty"):
        greet("   ")
