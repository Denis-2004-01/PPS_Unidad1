def estaEnRango(valor, minimo, maximo):
    """Devuelve True si valor está entre minimo y maximo (inclusive)."""
    if minimo > maximo:
        raise ValueError("El valor mínimo no puede ser mayor que el máximo.")
    return minimo <= valor <= maximo


def estaEnLista(valor, lista):
    """Devuelve True si valor se encuentra dentro de lista."""
    return valor in lista


def main():
    numeros = [3, 7, 10, 15, 22, 42]
    try:
        valor = int(input("Introduce un número entero: "))
        minimo = int(input("Introduce el valor mínimo del rango: "))
        maximo = int(input("Introduce el valor máximo del rango: "))

        en_rango = estaEnRango(valor, minimo, maximo)
        en_lista = estaEnLista(valor, numeros)

        print(f"¿Está {valor} en el rango [{minimo}, {maximo}]? {en_rango}")
        print(f"¿Está {valor} en la lista {numeros}? {en_lista}")
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
