# E se ci fossero pannelli su ogni tetto di Favignana?

**Pagina interattiva, con tabelle e fonti: https://giuliopons.github.io/Tetti-di-Favignana/**

L'obiettivo è capire quanta parte dei consumi elettrici dell'isola potrebbe venire da un fotovoltaico diffuso sui tetti delle case. È uno scenario ipotetico, costruito su documenti pubblici. Il cursore accende i tetti uno a uno sulla mappa e aggiorna i risultati.

È la pagina gemella di [Il sole di Calagrande](https://giuliopons.github.io/Sole-di-Calagrande/), sul nuovo impianto agrovoltaico.

## Il risultato

Con tutti i tetti accesi e batterie in casa, il sole coprirebbe circa il 76% dei consumi annui: tra il 68 e il 90% secondo le ipotesi su pannelli, resa e consumi.

| Tetti accesi | Consumi coperti dal sole | Energia dei tetti che va sprecata |
|---|---|---|
| 10% | 11% | 0% |
| 30% | 33% | 2% |
| 50% | 49% | 12% |
| 100% | 76% | 31% |

Le due percentuali misurano cose diverse e non sommano a 100. La prima è la quota dei consumi dell'isola, la seconda è la quota di quanto producono i tetti.

## Perché non si arriva al 100%, se c'è energia sprecata

Perché l'energia avanza nei momenti sbagliati. A mezzogiorno se ne produce troppa, la notte manca. Le batterie spostano energia dal giorno alla sera, ma non dalla primavera all'estate: ad aprile avanza quasi metà della produzione, ad agosto i tetti producono meno di quanto l'isola consuma.

Le batterie contano molto. Senza, la copertura si ferma al 45%. Con la centrale a gasolio sempre accesa ad almeno 500 kW si scende dal 76 al 55%.

## I tetti

Le sagome sono ricavate dalle immagini della cartografia catastale dell'Agenzia delle Entrate. Tutti gli edifici insieme fanno circa 337.000 m²; SEA, la società elettrica dell'isola, ne stimava 320.000.

Nel conto entrano 2.698 sagome tra 20 e 600 m². Il Catasto non dice qui quali siano abitazioni, quindi restano dentro anche negozi, piccoli alberghi e bungalow. Sono esclusi l'ex stabilimento Florio, il carcere, la centrale, gli edifici più grandi e le costruzioni minuscole.

## I limiti

- L'andamento dei consumi nelle 24 ore e l'alternanza di giorni sereni e nuvolosi sono ipotesi, non misure.
- Tutta l'isola è area protetta: molti tetti, soprattutto in centro, potrebbero richiedere autorizzazioni o non essere ammessi.
- Non sono valutati lo stato dei tetti, le ombre, i lavori sulla rete e la stabilità elettrica con la centrale spenta.

## I file

- `index.html`: la pagina, con il modello di calcolo
- `tetti.js`: le sagome dei tetti e la linea di costa

## Attribuzioni

Tetti: Agenzia delle Entrate, cartografia catastale. Costa: Esri e fornitori dei dati. L'elenco completo delle fonti è in fondo alla pagina.
