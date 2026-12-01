"""Pide un número binario y lo muestra en decimal."""
from autor import firma
from conversion.funciones import binarioADecimal, esBinario


def main():
    print(firma("Tarea 2 - binario.py"))
    entrada = input("Introduce un número binario: ").strip()
    if esBinario(entrada):
        print(f"El número binario {entrada} en decimal es: {binarioADecimal(entrada)}")
    else:
        print("Error: el valor introducido no es un número binario válido.")


if __name__ == "__main__":
    main()
