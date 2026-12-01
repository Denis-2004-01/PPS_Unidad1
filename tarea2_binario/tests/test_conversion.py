import unittest

from conversion.funciones import esBinario


class TestEjemplosEnunciado(unittest.TestCase):
    def test_ejemplos(self):
        self.assertTrue(esBinario("1001"))
        self.assertFalse(esBinario("Hola"))


if __name__ == "__main__":
    unittest.main()
