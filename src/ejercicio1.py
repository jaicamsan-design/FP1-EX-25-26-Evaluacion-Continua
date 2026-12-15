def convierte_binario_a_decimal(binario: str) -> int:
    """
    Convierte un número binario (representado como cadena) a su 
    representación decimal (como número entero).
    
    Por ejemplo, "1010" se convierte a 10.

    Parámetros:
    binario (str): Número binario como cadena.

    Devuelve:
    int: El número decimal correspondiente.
    """
    resultado = 0

    for pos, i in enumerate(reversed(binario)):
        if i == "1":
            resultado += 2**pos

    return resultado

        