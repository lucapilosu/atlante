# Atlante storico del mondo

Atlante storico interattivo: mappa, timeline e schede per esplorare che cosa accadeva nel mondo nello stesso periodo, dalla preistoria a oggi. Progetto personale.

Sito: https://lucapilosu.github.io/atlante/

## Viste
- `#esplora`: anno, ricerca, mappa e scheda.
- `#contemporanei`: scelta una voce, tutte le voci esistite per almeno una parte della sua durata, per area e sulla mappa.
- `#tecnologia`: scelta una voce, per ogni ambito tecnico e per area le attestazioni note fino a quel momento, con la distanza in anni (Sintesi infografica e Dettaglio).
- `#universo`: Universo storico, una riga per area, con la finestra che segue la barra del tempo.
- `#confronto`: confronto fino a 5 voci (caratteristiche, cronologie, relazioni).
- `#archivio`: elenco delle voci con filtri propri, copertura per epoca, fonti.
- `#impostazioni`: palette dei colori, reimpostazione.

## Struttura
- `src/atlante.html`: modello della pagina (HTML, CSS, JavaScript) con i segnaposto per dati e versione.
- `data/atlante.json`: voci, eventi, fonti, ambiti tecnici (`technology_domains`) e attestazioni tecniche (`technologies`).
- `data/mappa-dettaglio.json`: cartografia di dettaglio (Natural Earth 1:50m, dominio pubblico, tramite il pacchetto npm world-atlas), caricata dalla pagina quando si ingrandisce la mappa.
- `tools/cartografia_dettaglio.mjs`: rigenera `data/mappa-dettaglio.json`.
- `tools/copertura.py`: copertura dei contenuti per area del mondo e periodo, confrontata con gli obiettivi del piano.
- `versione.json`: numero di versione e data mostrati nella pagina.
- `build.py`: controlla i dati e costruisce `index.html`, un file unico che si apre anche senza connessione.
- `index.html`: la pagina pubblicata (generata: non modificarla a mano).
- `favicon-32.png`, `favicon-192.png`, `apple-touch-icon.png`: icone PNG per i browser che non usano la favicon SVG inclusa nella pagina (Chrome e Safari su iPhone e iPad). Nella copia offline manca solo l'icona.
- `tests/regression.py`: test automatici dei comportamenti da non rompere.
- `CHANGELOG.md`: registro delle versioni.

## Costruire e verificare
```
python3 build.py
python3 tests/regression.py "$PWD/index.html" <cartella-screenshot>
```
I test avviano un piccolo server locale (la cartografia di dettaglio si carica con una richiesta di rete) e richiedono Python 3, Playwright e Chrome. Ogni controllo gira su desktop (1440×900) e su iPhone 13 emulato, più un controllo su iPad emulato; la simulazione non sostituisce la prova su un telefono reale, soprattutto per i gesti.

## Crediti
Cartografia: Natural Earth (dominio pubblico), via world-atlas di Mike Bostock (licenza ISC).

## Note sui contenuti
Coordinate e aree sono indicative: le aree storiche sono ricostruzioni approssimative, non confini. Le cronologie possono variare da una fonte all’altra: ogni voce indica quanto è affidabile la datazione (solida, indicativa, discussa).

L’atlante copre la storia mondiale in 13 aree, dal Neolitico a oggi, con approfondimenti su Sardegna, Maya e Yucatán, Rapa Nui e Italia. Tutte le 580 voci e le 38 attestazioni tecniche hanno almeno una fonte specifica; dalla v0.80 le 127 voci più importanti (`relevance` 1) e tutte le attestazioni tecniche hanno fonti di almeno due editori diversi. In qualche caso la seconda fonte è un comunicato o una scheda sullo stesso studio: la nota lo dice. Il campo `notes` riporta che cosa è stato riscontrato, dove le fonti non concordano e che cosa resta da verificare.

Livelli di lettura: `summary` (sintesi), `story` (testo da libro di storia, con `story_sources`) e `deep` (affondi per temi, con `deep_sources`). I testi si generano con `tools/testi/`.

Campi principali: `editorial_status` (`source-checked` o `deep-dive-sourced`), `verified_on`, `layer`, `relevance` (1–3), `world_area` e, se c’è, `focus`. Strumenti e registri delle verifiche: `tools/verifica/`.
