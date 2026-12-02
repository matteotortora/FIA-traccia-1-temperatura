from statistics import pstdev


def analizza_temperature(temperature_per_stazione):
    statistiche = {}

    for stazione, temperature in temperature_per_stazione.items():
        media = sum(temperature) / len(temperature)
        escursione = max(temperature) - min(temperature)
        deviazione_standard = pstdev(temperature)

        lista_superiori = []
        for element in temperature:
            if element > media:
                lista_superiori.append(element)

        conteggio_superiori = len(lista_superiori)

        statistiche[stazione] = {
            "temperatura_media": media, "range_temperatura": escursione, "superiori": conteggio_superiori,
            "deviazione standard": deviazione_standard}

    stazione_massima = None
    for stazione in sorted(statistiche):
        if stazione_massima is None:
            stazione_massima = stazione
        elif statistiche[stazione]["range_temperatura"] > statistiche[stazione_massima]["range_temperatura"]:
            stazione_massima = stazione

    return statistiche, stazione_massima