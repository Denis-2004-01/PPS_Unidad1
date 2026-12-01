"""Funciones para validar y convertir números binarios."""


def esBinario(strbinario):
    """Devuelve True si strbinario es una cadena no vacía de '0' y '1'."""
    if not isinstance(strbinario, str) or len(strbinario) == 0:
        return False
    return all(caracter in ("0", "1") for caracter in strbinario)


def binarioADecimal(strbinario):
    """Convierte una cadena binaria válida a entero decimal."""
    if not esBinario(strbinario):
        raise ValueError("La cadena introducida no es un número binario válido.")
    return int(strbinario, 2)
