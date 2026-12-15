# Quaderno di Muoviti in 5 (profilo fitness) — separato da IA in Pratica

Tutto quello che è stato deciso per il secondo profilo. Va letto PRIMA di creare qualsiasi contenuto per Muoviti in 5.
Il quaderno di IA in Pratica è ../strategia.md: le due cose non vanno mescolate.

## Stato
- 15 dic 2026: profilo progettato, NON ancora lanciato. Mancano: account Instagram, collegamento a Windsor.ai, repository GitHub dedicato, attività automatiche.
- Consiglio dato al proprietario: lanciarlo dopo 3-4 settimane di rodaggio di @ia.inpratica (ma può partire quando vuole).
- Tela di design del progetto: https://claude.ai/artifact/4pCC9QifmePh4pPAGXrZA8

## Identità
- Nome: Muoviti in 5 — handle proposto @muoviti.in5 (alternative: @schienadritta.it, @mobilitafacile, @5minutifit.it).
- Tema: postura, mobilità e forma fisica in routine da 5 minuti, senza attrezzi, adatte a tutti.
- Bio:
  Postura, mobilità e forma fisica in 5 minuti al giorno.
  Esercizi semplici, senza attrezzi, spiegati bene.
  Con Big Carrot, una nuova routine ogni giorno ↓
- Logo: grafica/logo-big-carrot.jpg (Big Carrot in posa da culturista su raggi verde acqua, fascetta gialla, lampi gialli, banda corallo inclinata con "MUOVITI IN 5" bianco bordato di nero). Il proprietario ha chiesto un logo "più energico, con una scritta": questa è la versione approvata.
- Colori: fondo crema #FFF6EC, corallo #FF5A36, verde acqua #139C8C, nero #1B1B1F, grigio testo #5A5650, giallo energia #FFD84A; carota #FF8A1F/#F27A12 con ombre #B5500A/#C85A08, vene #9C3D06, riflessi #FFB15C, ciuffo #5DBB46.
- Font: Rubik 900 per i titoli (grafica/rubik900.woff2), Inter per i testi. (Non usare Bricolage Grotesque.)

## Big Carrot, la mascotte (decisioni del proprietario)
- Scelta tra 6 proposte (omino snodato, fagiolo, omino a linee, carota, porro, asparago): il proprietario ha voluto un ortaggio snello e tenero che rappresenti la salute → CAROTA.
- Nome: "Big Carrot" (voleva un nome da palestrato, alla Rocky, ma che faccia capire che è una carota; scartati Carotina, Rocco, Turbo, Bruno, Titan, Muscarota, Carotone, Mister Carotene). Evitare giochi di parole su culturisti o supereroi reali.
- Aspetto: carota arancione palestrata — spalle larghe, pettorali, addominali disegnati, fascetta verde acqua (gialla nel logo), sopracciglia aggrottate ma sorriso e guance rosa ("tosto fuori, tenero dentro"), ciuffo verde.
- Il proprietario vuole muscoli REALISTICI (in stile cartone fatto bene): NIENTE "pallini" come bicipiti. Braccia e gambe sagomate: deltoide, bicipite che si gonfia a punta quando il braccio si piega, tricipite, avambraccio largo vicino al gomito; VENE su avambracci e bicipiti, più visibili sotto sforzo; ombre e riflessi. Gambe muscolose (quadricipiti, polpacci) con scarpette bianche con riga corallo.
- Spalle: deltoidi SAGOMATI a goccia che avvolgono la parte alta del braccio, con linea di separazione e riflesso. NIENTE cerchi/pallini sulle spalle (richiesta del proprietario, 15 dic).
- I muscoli si CONTRAGGONO con il movimento (variabile TENSION: addominali e pettorali più marcati, segni di sforzo gialli quando la tensione è alta).
- Bug già corretti, da non reintrodurre: (1) il bicipite non deve mai "saltare" da un lato all'altro del braccio → usare il seno dell'angolo tra braccio e avambraccio come peso continuo; (2) le braccia che salgono in alto devono passare DAL LATO, mai attraverso la faccia → angoli oltre ±180 (es. braccio sinistro su = -188, destro su = 188; flex sx (-95,-185), dx (95,185)).
- Codice di riferimento: codice/veg.py (disegno, funzione muscle_arm), codice/fitreel.py (pose e animazioni), codice/fit.py (tavolozza; ATTENZIONE: importandolo riscrive i file della tela in /home/claude/fit/project). Pose già pronte: stand, flex, cross, open, sideL, sideR, up, jack, guardL, guardR, single.

## Video (reel)
- Formato: verticale 1080x1920, 30 fps, 16-30 s, senza voce. Generati come SVG fotogramma per fotogramma, catturati con Playwright + Chrome e codificati con ffmpeg (libx264 crf 18 veryfast).
- Musica: musica/big-carrot-upbeat.mp3 — originale, 118 BPM, energica (cassa dritta, clap, arpeggio). Volume loudnorm I=-15, dissolvenza finale 1,2 s. Diversa dalla lofi di Pix (che resta solo di IA in Pratica).
- Struttura reel di esercizi: gancio 3,6 s (Big Carrot cade dall'alto, domanda grande con parola chiave corallo) → 3 esercizi da 6 s ciascuno (barra di avanzamento, etichetta corallo "1 · NOME ESERCIZIO", istruzione su 2 righe, pill verde acqua con ripetizioni/durata, Big Carrot che esegue il movimento) → finale 4 s ("Fallo ogni 2 ore!", "Salvalo…", pulsante Segui @muoviti.in5, avviso salute in piccolo).
- Big Carrot sta nella parte bassa (piedi a y≈1500, scala ≈1,4-1,45), testi nella parte alta (y 400-850): non devono sovrapporsi.
- Il video di BENVENUTO deve avere pose DIVERSE da quelle dei video di esercizi (richiesta del proprietario): saluto con il braccio, jumping jack, pugilato, posa con un bicipite e mano sul fianco.
- Reel già fatti (esempi, non ancora pubblicati): "Benvenuto con Big Carrot" (16 s) e "3 esercizi per la schiena da fare alla scrivania" (apertura del petto 10 volte, allungamento laterale 5 per lato, allungati in alto 20 secondi; 26 s).
- Idee pronte: routine da 5 minuti appena sveglio; l'errore che fai nello squat (sbagliato in arancione vs giusto in verde).

## Regole sui contenuti (salute)
- Solo esercizi semplici, sicuri e adatti a tutti, con indicazioni per farli bene. Niente movimenti rischiosi.
- Niente diete, calorie, pesi da perdere o promesse tipo "-5 kg in una settimana": il "dimagrire" si racconta come movimento, abitudini e benessere.
- Avviso sempre presente nei reel di esercizi e in bio: "Se senti dolore, fermati e chiedi a un medico o a un professionista."
- Didascalia di esempio: "Stai leggendo questo con la schiena curva? 👀 3 esercizi da fare alla scrivania, in 1 minuto. Salvalo e fallo ogni 2 ore! Quale ti fa più bene? 👇 #postura #maldischiena #stretching #smartworking #allenamentoacasa"

## Da fare al lancio
1. Il proprietario crea l'account Instagram (Creator), imposta logo e bio, lo collega a Windsor.ai (attenzione: il piano gratuito potrebbe limitare il numero di account).
2. Creare un repository GitHub dedicato e spostarci questa cartella.
3. Attività automatiche come per IA in Pratica: reel settimanali (domenica), pubblicazione giornaliera, commenti e messaggi privati; quaderno della strategia con storico e statistiche.
