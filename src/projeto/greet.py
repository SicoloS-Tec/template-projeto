"""Example module. Replace with the real robot or service logic."""


def greet(name: str) -> str:
    """Return a greeting for ``name``.

    Args:
        name: Person or system name.

    Returns:
        A greeting in Portuguese.

    Raises:
        ValueError: If ``name`` is empty or only whitespace.
    """
    name = name.strip()
    if not name:
        raise ValueError("name must not be empty")
    return f"Olá, {name}!"
