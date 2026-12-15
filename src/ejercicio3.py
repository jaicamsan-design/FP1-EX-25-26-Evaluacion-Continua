def mayor_area(alturas: list[int]) -> int:
    '''
    Dada una lista de alturas que representan paredes verticales en un plano cartesiano,
    encuentra la mayor área que se puede formar entre dos paredes y el eje x. Téngase
    en cuenta que el área está limitada por la pared más baja de las dos escogidas.
    
    Parámetros:
    alturas (list[int]): Lista de alturas de las paredes.

    Devuelve:
    int: La mayor área posible entre dos paredes.
    '''
    indice_primera = 0
    primera = alturas[indice_primera]

    indice_ultima = len(alturas) - 1
    ultima = alturas[indice_ultima]

    while primera != ultima:
        area = min(primera, ultima) * (indice_ultima - indice_primera)

        maxima_area = None
        if maxima_area == None or area > maxima_area:
            maxima_area = area

        if primera < ultima:
            indice_primera += 1

        else:
            indice_ultima += 1

    return maxima_area

def mayor_area(alturas: list[int]) -> int:
    izq = 0
    der = len(alturas) - 1
    maxima_area = 0

    while izq < der:
        ancho = der - izq
        alto = min(alturas[izq], alturas[der])
        maxima_area = max(maxima_area, ancho * alto)

        if alturas[izq] < alturas[der]:
            izq += 1
        else:
            der -= 1

    return maxima_area