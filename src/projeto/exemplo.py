"""Módulo de exemplo. Substitua pela lógica real do robô."""


def saudacao(nome: str) -> str:
    """Retorna uma saudação para ``nome``."""
    nome = nome.strip()
    if not nome:
        raise ValueError("nome não pode ser vazio")
    return f"Olá, {nome}!"
