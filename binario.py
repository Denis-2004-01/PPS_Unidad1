def esBinario(strbinario):
    """Devuelve True si strbinario es una cadena binaria no vacía ('0' y '1')."""
    if not isinstance(strbinario, str) or len(strbinario) == 0:
        return False
    return all(caracter in ("0", "1") for caracter in strbinario)


def binarioADecimal(strbinario):
    """Convierte una cadena binaria válida a entero decimal."""
    if not esBinario(strbinario):
        raise ValueError("La cadena introducida no es un número binario válido.")
    return int(strbinario, 2)


def main():
    entrada = input("Introduce un número binario: ").strip()
    if esBinario(entrada):
        decimal = binarioADecimal(entrada)
        print(f"El número binario {entrada} en decimal es: {decimal}")
    else:
        print("Error: el valor introducido no es un número binario válido.")


if __name__ == "__main__":
    main()
