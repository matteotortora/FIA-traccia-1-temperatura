
# Funzione che raggruppa le temperature per stazione: {"S01": [20.0, 22.0, ...], ...}.
# Creo un Dizionario di liste (una per stazione)
def group_temperatures(records):
    groups = {}
    for record in records:
        station = record["station"]  # Identificativo stazione: 'station'
        if station not in groups:
            groups[station] = []  # creo una lista per i valori
        groups[station].append(record["temperature"])  # Inserisco i valori che trovo
    return groups


# Calcolare le statistiche per ogni stazione
# Calcola media, escursione e numero di valori sopra la media per ogni stazione

def compute_station_stats(records):
    stats = {}
    groups = group_temperatures(records)
    for station, temps in groups.items():
        mean = sum(temps) / len(temps)
        stats[station] = {
            "mean_temperature": mean,  # la media
            "temperature_range": max(temps) - min(temps),
            "above_mean": len([t for t in temps if t > mean]),
        }
    return stats



# Trovare la stazione con l'escursione massima. In caso di parità, la prima in ordine alfabetico

def station_with_max_range(stats):
    best = None
    for station in sorted(stats):
        # se best non è ancora assegnanta diventa lei, altrimeti fa il confronto
        if best is None or stats[station]["temperature_range"] > stats[best]["temperature_range"]:
            best = station
    return best