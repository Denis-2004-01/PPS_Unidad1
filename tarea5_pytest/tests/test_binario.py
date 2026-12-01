import pytest

from conversion.funciones import esBinario


@pytest.mark.parametrize("cadena", ["1001", "0", "1", "00001111", "1" * 1000],
                         ids=["1001", "cero", "uno", "ceros-izquierda", "muy-larga"])
def test_esBinario_validos(cadena):
    assert esBinario(cadena) is True


@pytest.mark.parametrize("cadena", [
    "Hola", "102", "10 01", " 1001", "1001\n", "-101", "+1",
    "10.1", "0b101", "1_0", "\uff11\uff10", "", " ",
])
def test_esBinario_cadenas_invalidas(cadena):
    assert esBinario(cadena) is False


@pytest.mark.parametrize("valor", [None, 1001, 1.0, True, b"1001", ["1", "0"]])
def test_esBinario_tipos_no_deseados(valor):
    assert esBinario(valor) is False
