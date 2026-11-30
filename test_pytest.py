import pytest
from binario import esBinario
from lista import estaEnRango, estaEnLista


# --- Tests para esBinario ---
@pytest.mark.parametrize("cadena", ["1001", "0", "1", "00001111"])
def test_esBinario_validos(cadena):
    assert esBinario(cadena) is True


@pytest.mark.parametrize("entrada", ["Hola", "102", "10 01", "-101", "", None, 1001, ["1", "0"]])
def test_esBinario_invalidos(entrada):
    assert esBinario(entrada) is False


# --- Tests para estaEnRango ---
@pytest.mark.parametrize("valor, minimo, maximo, esperado", [
    (5, 1, 10, True),
    (1, 1, 10, True),
    (10, 1, 10, True),
    (-5, -10, 0, True),
    (0, 1, 10, False),
    (11, 1, 10, False),
])
def test_estaEnRango_casos(valor, minimo, maximo, esperado):
    assert estaEnRango(valor, minimo, maximo) is esperado


def test_estaEnRango_excepciones():
    with pytest.raises(ValueError):
        estaEnRango(5, 10, 1)
    with pytest.raises(TypeError):
        estaEnRango("5", 1, 10)


# --- Tests para estaEnLista ---
def test_estaEnLista():
    assert estaEnLista(10, [3, 7, 10, 15]) is True
    assert estaEnLista(99, [3, 7, 10, 15]) is False
    assert estaEnLista(10, []) is False
    assert estaEnLista("10", [10, 20]) is False
