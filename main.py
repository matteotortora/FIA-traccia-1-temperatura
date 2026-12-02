from analysis import compute_station_stats, station_with_max_range
import csv

def leggi_csv(percorso):
    records = []
    with open(percorso, newline="", encoding="utf-8") as f:
        for riga in csv.DictReader(f):
            records.append({
                "date": riga["date"],
                "station": riga["station"],
                "temperature": float(riga["temperature"]),
            })
    return records


def filtra_per_data(records, inizio, fine):
    filtrati = []
    for r in records:
        if inizio and r["date"] < inizio:
            continue
        if fine and r["date"] > fine:
            continue
        filtrati.append({"station": r["station"], "temperature": r["temperature"]})
    return filtrati

percorso = input("Percorso del file CSV: ").strip()
inizio = input("Data iniziale (YYYY-MM-DD, invio per nessuna): ").strip()
fine = input("Data finale (YYYY-MM-DD, invio per nessuna): ").strip()

dati = leggi_csv(percorso)
filtrati = filtra_per_data(dati, inizio, fine)
print(len(dati), "righe lette,", len(filtrati), "nel periodo")

if not filtrati:
    print("Nessuna misurazione nell'intervallo selezionato.")
    raise SystemExit

stats = compute_station_stats(filtrati)
for stazione, s in stats.items():
    print(f"{stazione}: media {s['mean_temperature']:.2f}, "
          f"escursione {s['temperature_range']:.2f}, "
          f"sopra la media {s['above_mean']}")
print("Stazione con escursione maggiore:", station_with_max_range(stats))

uscita = input("Percorso del file di output: ").strip()
with open(uscita, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["station", "mean_temperature", "temperature_range", "above_mean"])
    for stazione, s in stats.items():
        writer.writerow([stazione,
                         f"{s['mean_temperature']:.2f}",
                         f"{s['temperature_range']:.2f}",
                         s["above_mean"]])
print("Statistiche salvate in", uscita)