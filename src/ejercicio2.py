def divide_cadena(texto: str) -> tuple[str, str]:
    """
    Divide la cadena en dos, una fomada por los caracteres
    pares y otra por los impares.

    Parámetros:
    texto (str): El texto original.

    Devuelve:
    tuple[str, str]: Una tupla con dos cadenas, la primera con los caracteres en posiciones pares
                     y la segunda con los caracteres en posiciones impares.
    """
    cadena_par = ""
    cadena_impar = ""

    for pos, letra in enumerate(texto):
        if pos % 2 == 0:
            cadena_par += letra

        else:
            cadena_impar += letra

    return (cadena_par, cadena_impar)