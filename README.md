# Quanta elettricità di Favignana può arrivare dai tetti?

**Pagina interattiva, con tabelle e fonti: https://giuliopons.github.io/Tetti-di-Favignana/**

L'obiettivo è capire quanta parte dei consumi elettrici dell'isola potrebbe venire da un fotovoltaico diffuso sui tetti delle case. È uno scenario ipotetico, costruito su documenti pubblici. Il cursore accende i tetti uno a uno sulla mappa e aggiorna i risultati.

È la pagina gemella di [Il sole di Calagrande](https://giuliopons.github.io/Sole-di-Calagrande/), sul nuovo impianto agrovoltaico.

## Il risultato

Con i pannelli su tutti i tetti considerati, la quota di elettricità coperta dal sole dipende molto dalle ipotesi. La pagina propone tre scenari, tutti con 14,6 GWh di consumi l'anno e 1,5 kWh di batterie condivise per ogni kW di pannelli.

| Scenario | Potenza sui tetti | Centrale a gasolio | Coperto dal sole | Energia dei tetti non usata |
|---|---|---|---|---|
| Prudente | 6 MW (Politecnico di Milano, 2026) | sempre accesa, almeno 500 kW | 46% | 24% |
| Intermedio | 9,5 MW (dalla stima SEA, 2016) | può spegnersi | 70% | 27% |
| Favorevole | 15,3 MW (dallo studio Energies, 2022), resa più alta | può spegnersi | 87% | 47% |

Gli scenari non sono un margine di errore e non sono previsioni: mostrano quanto il risultato dipende dalle ipotesi. Tutti i parametri si possono cambiare nella pagina.

Le ultime due colonne misurano cose diverse e non sommano a 100. La prima è la quota dei consumi dell'isola, la seconda è la quota di quanto producono i tetti.

"Tutti i tetti" vuol dire qualche pannello su ogni tetto, non tetti coperti per intero: i pannelli occuperebbero circa l'11, il 17 e il 28% della superficie nei tre scenari.

## Perché non si arriva al 100%, se c'è energia non usata

Perché l'energia avanza nei momenti sbagliati. A mezzogiorno se ne produce troppa, la notte manca. Le batterie spostano energia dal giorno alla sera, ma non dalla primavera all'estate: nello scenario intermedio ad aprile avanza circa il 40% della produzione, ad agosto i tetti producono meno di quanto l'isola consuma.

Batterie e centrale contano molto. Nello scenario intermedio, senza batterie si scende dal 70 al 44%. Con la centrale sempre accesa ad almeno 500 kW si scende al 56%.

## I tetti

Le sagome sono ricavate dalle immagini della cartografia catastale dell'Agenzia delle Entrate. Tutti gli edifici insieme fanno circa 337.000 m²; SEA, la società elettrica dell'isola, ne stimava 320.000.

Nel conto entrano 2.698 sagome tra 20 e 600 m². Il Catasto non dice qui quali siano abitazioni, quindi restano dentro anche negozi, piccoli alberghi e bungalow. Sono esclusi l'ex stabilimento Florio, il carcere, la centrale, gli edifici più grandi e le costruzioni minuscole.

## I limiti

- L'andamento dei consumi nelle 24 ore e l'alternanza di giorni sereni e nuvolosi sono ipotesi, non misure. I periodi lunghi di maltempo non sono rappresentati.
- Le batterie lavorano come un'unica riserva condivisa e l'energia si scambia liberamente tra le case: è un'ipotesi favorevole.
- Ogni tetto riceve la stessa potenza per metro quadro: orientamento, ombre, stato dei tetti e impianti già presenti non sono verificati uno per uno.
- Non sono valutati i lavori sulla rete e la stabilità elettrica con la centrale spenta.
- Tutta l'isola è area protetta: molti tetti, soprattutto in centro, potrebbero richiedere autorizzazioni o non essere ammessi.
- Le fonti non concordano su consumi e potenza installabile. La pagina riporta i valori trovati e quelli usati.

## I file

- `index.html`: la pagina, con il modello di calcolo
- `tetti.js`: le sagome dei tetti e la linea di costa
- `strumenti/estrai_tetti.py`: lo script che ricava `tetti.js` dalle immagini catastali
- `strumenti/riquadri.csv`: i riquadri della mappa, con l'indirizzo di ciascuna immagine
- `strumenti/costa.json`: la linea di costa

Lo script ricostruisce esattamente `tetti.js` a partire dalle immagini usate per la pagina, che non sono incluse. Erano schermate JPEG ridotte all'80%: partendo dalle immagini originali del servizio i valori possono cambiare di poco. Il riquadro 18, tutto mare, non è stato usato.

## Attribuzioni

Tetti: Agenzia delle Entrate, cartografia catastale. Costa: Esri e fornitori dei dati. L'elenco completo delle fonti è in fondo alla pagina.
