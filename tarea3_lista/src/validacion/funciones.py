"""Funciones de comprobación de rango y pertenencia a una lista."""


def estaEnRango(valor, minimo, maximo):
    """Devuelve True si valor está entre minimo y maximo (inclusive)."""
    if minimo > maximo:
        raise ValueError("El valor mínimo no puede ser mayor que el máximo.")
    return minimo <= valor <= maximo


def estaEnLista(valor, lista):
    """Devuelve True si valor se encuentra dentro de lista."""
    return valor in lista
