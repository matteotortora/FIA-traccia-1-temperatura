from datetime import datetime
from analysis import analizza_temperature
import csv

def leggi_dati(percorso_file):
    dati = []
    with open(percorso_file, "r", encoding="utf-8", newline="") as file:
        lettore = csv.DictReader(file)

        for riga in lettore:
            dati.append(riga)
    return dati
risultato = leggi_dati("data/test_small.csv")


def filtra_per_date(dati, data_inizio, data_fine):
    dati_filtrati = []

    for riga in dati:
        data = datetime.strptime(riga["date"], "%Y-%m-%d").date()

        if data_inizio is not None and data < data_inizio:
            continue

        if data_fine is not None and data > data_fine:
            continue

        dati_filtrati.append(riga)

    return dati_filtrati



def raggruppa_temperature(dati):
    temperature_per_stazione = {}

    for riga in dati:
        stazione = riga["station"]
        temperatura = float(riga["temperature"])

        if stazione not in temperature_per_stazione:
            temperature_per_stazione[stazione] = []

        temperature_per_stazione[stazione].append(temperatura)

    return temperature_per_stazione

def salva_risultati_csv(statistiche, percorso="risultati_temperature.csv"):
    with open(percorso, "w", encoding="utf-8", newline="") as file:
        scrittore = csv.writer(file)

        scrittore.writerow([
            "Stazione",
            "Temperatura media",
            "Escursione termica",
            "Temperature sopra la media",
            "Deviazione standard"
        ])

        for stazione, valori in statistiche.items():
            scrittore.writerow([
                stazione,
                round(valori["temperatura_media"], 2),
                round(valori["range_temperatura"], 2),
                valori["superiori"],
                round(valori["deviazione standard"], 2)
            ])

    print(f"\nRisultati salvati nel file: {percorso}")

def chiedi_date():
    inizio = input("Inserisci la data iniziale (YYYY-MM-DD): ")
    fine = input("Inserisci la data finale (YYYY-MM-DD): ")

    if inizio == "":
        inizio = None
    else:
        inizio = datetime.strptime(inizio, "%Y-%m-%d").date()

    if fine == "":
        fine = None
    else:
        fine = datetime.strptime(fine, "%Y-%m-%d").date()

    return inizio, fine

def chiedi_file():
    percorso = input("Inserisci il percorso del file CSV: ")

    return percorso

percorso = chiedi_file()
risultato = leggi_dati(percorso)
inizio, fine = chiedi_date()
filtrati = filtra_per_date(risultato, inizio, fine)
if not filtrati:
    print("Errore: nessuna misurazione trovata nel periodo selezionato.")

else:
    temperature = raggruppa_temperature(filtrati)

    statistiche, stazione_massima = analizza_temperature(temperature)

    print("\n========== RISULTATI ANALISI TEMPERATURE ==========")

    for stazione, valori in statistiche.items():
        print(f"\nStazione: {stazione}")
        print(f"Temperatura media: {valori['temperatura_media']:.2f} °C")
        print(f"Escursione termica: {valori['range_temperatura']:.2f} °C")
        print(f"Temperature sopra la media: {valori['superiori']}")
        print(f"Deviazione standard: {valori['deviazione standard']:.2f} °C")

    print("\n===================================================")
    print(f"Stazione con maggiore escursione: {stazione_massima}")
    salva_risultati_csv(statistiche)



