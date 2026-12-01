import pytest

from validacion.funciones import estaEnLista, estaEnRango


@pytest.mark.parametrize("valor, minimo, maximo, esperado", [
    (5, 1, 10, True),
    (1, 1, 10, True),
    (10, 1, 10, True),
    (-5, -10, 0, True),
    (5, 5, 5, True),
    (2.5, 1, 3, True),
    (0, 1, 10, False),
    (11, 1, 10, False),
    (-15, -10, 0, False),
    (10.001, 1, 10, False),
])
def test_estaEnRango(valor, minimo, maximo, esperado):
    assert estaEnRango(valor, minimo, maximo) is esperado


def test_estaEnRango_invertido():
    with pytest.raises(ValueError, match="mínimo"):
        estaEnRango(5, 10, 1)


@pytest.mark.parametrize("valor, minimo, maximo", [
    ("5", 1, 10), (None, 1, 10), (5, None, 10), (5, 1, "10"),
])
def test_estaEnRango_tipos_incompatibles(valor, minimo, maximo):
    with pytest.raises(TypeError):
        estaEnRango(valor, minimo, maximo)


@pytest.mark.parametrize("valor, lista, esperado", [
    (10, [3, 7, 10, 15], True),
    ("a", ["a", "b"], True),
    (None, [None], True),
    (99, [3, 7, 10], False),
    (10, [], False),
    ("10", [10, 20], False),
    (1, [[1]], False),
])
def test_estaEnLista(valor, lista, esperado):
    assert estaEnLista(valor, lista) is esperado


@pytest.mark.parametrize("no_lista", [None, 5])
def test_estaEnLista_no_es_una_lista(no_lista):
    with pytest.raises(TypeError):
        estaEnLista(1, no_lista)
