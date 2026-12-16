from datetime import date

def calcula_racha_maxima(fechas: list[date]) -> int:
    '''
    Dada una lista de fechas, calcula la racha máxima de días consecutivos.
    
    La lista de fechas puede no estar ordenadas y puede contener duplicados, los cuáles
    no serán tenidos en cuenta para el cálculo de las rachas.

    Parámetros:
    fechas (list[date]): Lista de fechas.

    Devuelve:
    int: La racha máxima de días consecutivos.  
    '''
    racha_actual = 1    
    racha_maxima = 1
    copia_fechas = fechas[:]
    
    if len(copia_fechas) == 0:
        return 0

    lista_ordenada = sorted(set(copia_fechas))

    for fecha1, fecha2 in zip(lista_ordenada, lista_ordenada[1:]):

        if (fecha2 - fecha1).days == 1:
            racha_actual += 1

        else:
            racha_actual = 1

        if racha_actual > racha_maxima:
            racha_maxima = racha_actual
    return racha_maxima
    