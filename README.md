# Traccia 1 - Variabilità delle temperature

Scrivere un programma Python per l'analisi dei dati di monitoraggio ambientale.

Il file di input è un CSV contenente misurazioni giornaliere relative a diverse stazioni di monitoraggio ambientale. I dati sono sintetici.

Ciascuna riga contiene le seguenti informazioni:

| Campo | Descrizione |
|---|---|
| `date` | Data (`YYYY-MM-DD`) |
| `station` | Identificativo della stazione |
| `temperature` | Temperatura (°C), una cifra decimale |
| `humidity` | Umidità relativa (%), intero |
| `pm10` | Concentrazione di PM10 (µg/m³), intero |
| `rainfall` | Precipitazioni giornaliere (mm), una cifra decimale |

Per ogni coppia stazione-data è presente una sola misurazione. Non vi sono dati mancanti. Nella cartella `data` sono disponibili tre file di test, con rispettivamente 15, 300 e 36.500 misurazioni (intestazione esclusa).

## Elaborazioni richieste

Per ciascuna stazione calcolare:

1. La temperatura media.
2. L'escursione termica nel periodo selezionato (temperatura massima meno temperatura minima).
3. Il numero di misurazioni con temperatura strettamente superiore alla media della stazione.

Individuare inoltre la stazione con la maggiore escursione termica.

## Interfaccia utente

Il programma deve:

- Richiedere il percorso del file di input e leggere i dati.
- Consentire di specificare una data iniziale e una data finale (formato `YYYY-MM-DD`). Entrambi gli estremi sono inclusi. Se una data non viene specificata, non applicare il relativo limite; se entrambe sono omesse, analizzare tutti i dati.
- Visualizzare a terminale le statistiche e il risultato globale richiesto dalla traccia.
- Richiedere il percorso del file di output e salvare le statistiche in formato CSV, con intestazione e una riga per stazione. Il risultato globale deve essere visualizzato a terminale e non va inserito nel CSV.

Se non vi sono misurazioni nell'intervallo selezionato, segnalarlo e terminare senza errori, senza scrivere il file di output. Si assumano input validi (compresi i percorsi e le date specificate). In caso di parità tra stazioni, scegliere quella con identificativo alfabeticamente precedente. Riportare i valori decimali con due cifre decimali in output; non arrotondare le statistiche intermedie. I risultati possono essere riportati in qualsiasi ordine.

## Linee guida per lo svolgimento

- Uno studente sviluppa l'interfaccia utente (`main.py`), inclusa la lettura, la selezione dei dati e la scrittura dei risultati. L'altro sviluppa le funzioni di elaborazione (`analysis.py`). Quest'ultimo modulo non deve interagire con l'utente né leggere o scrivere file.
- Prima di iniziare, concordare le funzioni, i parametri, le strutture dati e i valori restituiti. Riportare brevemente l'interfaccia concordata nel README del fork (un solo studente si occupi della modifica).
- Utilizzare esclusivamente Python e la sua libreria standard. Non è consentito utilizzare NumPy, Pandas, Matplotlib o altre librerie esterne.
- Effettuare un fork per coppia, aggiungere il secondo studente come collaboratore e clonare il fork su entrambi i computer. Sviluppare su due branch distinti, `interface` e `computation`, effettuando commit e push progressivi da parte di entrambi.
- Verificare separatamente le due componenti, anche con semplici dati di prova. Integrare i branch in `main`, verificare il programma completo e fare il push di `main`.
- Al termine delle due ore, aprire una pull request dal `main` del fork verso il `main` del repository del docente. Non effettuare il merge della pull request. Non modificare il branch consegnato dopo la scadenza.

È preferibile consegnare un programma eseguibile che implementa solo parte delle funzionalità richieste, piuttosto che un programma completo ma non funzionante.

## Esempio di risultato

Analizzando l’intero file `data/test_small.csv`, il file di output deve contenere le seguenti informazioni (l’ordine delle righe non è vincolante):

```csv
station,mean_temperature,temperature_range,above_mean
S01,20.00,4.00,2
S02,20.00,6.00,2
S03,20.80,5.00,3
```

Risultato globale a terminale: **Stazione con maggiore escursione termica: S02**.

## Estensione facoltativa

Calcolare anche la deviazione standard della popolazione delle temperature per ciascuna stazione.

## Organizzazione del lavoro e l'interfaccia concordata 

- Alessandro Cangianiello sviluppa main.py sul branch 'interface'
- Lorenzo Giuseri sviluppa 'analysis.py' sul branch 'computation'

Lo studente Alessandro filtrerà le righe per la data e richiamerà la funzione 'analizza_temperature(temperature_per_stazione)' definita dallo studente Lorenzo. 'temperature_per_stazione' è un dizionario che associa ad ogni stazione alla lista di tutte le sue temperature. La funzione restituirà, nell'ordine, un dizionario con le statistiche di ogni stazione e la stazione con la maggiore escursione termica.
