# Pix 3D: come si fanno reel e storie (dal 1° gennaio 2027)

Pix 3D è già renderizzato in `libreria/`. Ogni settimana **non serve Blender**: `montaggio.py` compone un reel di 30 s in circa 7-13 minuti (`--esporta OUT.mp4`). Con 2 processori si possono fare 2 reel in parallelo. Lanciare i rendering in sottofondo: durano più di 10 minuti.

## Preparazione
`pip install --break-system-packages cairocffi opencv-python-headless pillow numpy`. Servono anche `gcc` e `ffmpeg`.

## File
- `montaggio.py`: il motore. `reel_2027_01_01.py`: reel di esempio completo, da copiare come base. `storia_mezzanotte.py`: storia animata con un oggetto in mano (richiede `bpy`).
- `libreria/pix/`: corpo senza braccia e senza faccia, da -60 a +60 gradi. `libreria/hat/`: cappellino da festa. `libreria/plates/`: sfondi 1080x1920 con il rettangolo dello schermo (`.json`). `matcap.png`: materiale di braccia e mani.
- `tubo.c`: braccia. `fuochi.c`: fuochi d'artificio (particelle con gravità, resistenza dell'aria e scie).
- `libreria.py`, `piatti.py`, `scene.py`: servono solo per creare nuovi sfondi, cappelli o oggetti con Blender (`pip install bpy`), per esempio `LIB3D=/percorso python3 libreria.py piatto <nome>`; poi convertire in .webp e copiare in `libreria/`.

## Il modo più rapido
- **Reel:** `regia.py`, classe `Reel`: si descrivono scene, testi, disegni dello schermo e tracce di Pix; tagli, testi, pillola del quiz, finale e suoni di base li mette lei. Copiare `reel_2027_01_02.py` o `reel_2027_01_03.py` e cambiare contenuto, gesti e percorso. Comandi: `--controlla` (cerca scatti nelle pose), `--prev t1 t2…` (anteprime in /tmp/k/r3d.jpg: creare la cartella), `--esporta OUT.mp4`.
- **Commenta PIX:** a ogni reel Instagram finito aggiungere la pillola finale con `commenta_pix.py` (regola in strategia.md).
- **Storie ferme:** `storie3d.py` (quiz, nuovo_reel, parola, curiosita, mito); esempio `storie_2027_01.py`. Cambiare stanza, espressione e gesto ogni volta.
- **Storie animate:** esempi `storia_palestra.py` (oggetto tenuto in mano, caduta con rimbalzi, polvere) e `storia_buongiorno.py` (luce che cambia).
- In calendario.json aggiungere anche `mito_affermazione`, così la storia del giorno dopo può citarla.

## Funzioni principali
- `pix(f, t, x=, terra=1560, s=, alto=, yaw=, sq=, tilt=, espr=, ap=, look=, dx=, sx=, dito_dx=, dito_sx=, cappello=, oggetto=)`. `s=1` = 480 px di altezza.
- Espressioni: neutro felice ride sorpreso stupito curioso dubbio occhiolino furbo paura orgoglio imbarazzo concentrato strizza triste stelle chiusi. `viso([(t, nome), ...], t)` le alterna con un battito di ciglia e aggiunge battiti spontanei.
- Mani (`MANI`): giu su aperte fianco mento bocca testa petto spalle avanti lato guancia occhi, oppure un punto 3D. `punta((x, terra, s), (px, py), lato, yaw)` dà mano e direzione del dito per INDICARE un punto.
- `traccia([(t, valore, durata), ...], t)`: movimento con accelerazione e frenata, senza scatti. `salto(t, [(t0, altezza, durata)])`: anticipazione, parabola, atterraggio.
- `scena(nome, img)`: sfondo + schermo (img BGR 896x550). Sfondi: `studio_viola`, `studio_blu` (schermo per gli schemi), `finestra_notte`, `finestra_tramonto` (finestra).
- `testo`, `pillola`, `barra`, `coriandoli`, `fuochi`, `illumina`, `riflesso`, `Suoni`, `esporta`, `anteprima`.

## Regole di regia (richieste dal proprietario)
- MOLTE espressioni: almeno 8 diverse per reel, adatte al momento. Pix si gira, guarda e INDICA ciò che compare, reagisce, cambia posto. Cambiare gesti e percorso da un reel all'altro.
- Lo schema animato sta sullo schermo in alto; Pix gli sta sotto, di lato (x circa 250 o 815, `s` circa 0,88) e non copre le scritte. `yaw` entro ±25 quando la faccia deve leggersi bene (fino a ±36 mentre cammina).
- Una mano non attraversa mai il corpo né copre la faccia per sbaglio: evitare i gesti con il braccio che passa davanti alla visiera.
- Disposizione: pillola del quiz y 108, barra y 248, etichetta 266, titolo 308 (corpo 78, due righe, parola chiave tra *asterischi* = lime), frase 494 (corpo 36), firma 1712. Con la finestra: titolo e frase entro y 540.
- Scena finale fissa: "Hai una domanda / *sull'IA?*" + "Scrivila nei commenti: ti rispondo io!".
- TUTTO REALISTICO: mai effetti finti o piatti. Fuochi, neve, coriandoli, fumo e liquidi con fisica vera e luce che si riflette nella stanza. Niente oggetti fermi sopra le scritte.
- Prima di consegnare: fogli numerati di TUTTI i fotogrammi, aperti uno per uno, più ingrandimenti dei punti in cui le mani toccano il corpo o tengono oggetti.
- Mai far "saltare" Pix da un lato all'altro nella stessa stanza: o cammina, o si cambia ambiente con la sfocatura (`CAMBI`).
- Feste: cappellino o decorazioni nella scena; nuovi accessori con Blender partendo da `cappello` in `libreria.py`.

## Scenette con due personaggi
- `ladro.py`: Gino il ladro (`ladro(f, t, ...)`, espressioni, torcia, pompon) e `scrivania`. Angolazioni pronte: tutte.
- `reel_ladro.py`: esempio completo di scenetta: battute nella tabella `B`, fumetti, inquadrature `CAM`, buio con torcia. Esportazione in circa 8 minuti: `python3 esporta_diviso.py reel_ladro OUT.mp4`, poi `commenta_pix.py`.
- Niente vocine o versetti quando i personaggi parlano (al proprietario non piacciono): solo musica ed effetti.
- Niente lampi ripetuti quando si accende la luce; una mano non copre mai la faccia di Gino (usare "su", non "IND").
- Prima persona: `reel_ladro_pov.py` (sguardo in `VISTE`, mani in `MANI_`, palpebre in `BATTITI`), oggetti in `libreria/pov/` creati con `pov_oggetti.py`. Il primo fotogramma non deve mai essere nero.
- Niente urla registrate nell'audio (al proprietario non piacciono): basta la scritta.

## Viso vivo di Pix e mani vere (30/12/2026, richiesta del proprietario per TUTTI i reel)
- `viso.py`: le espressioni sfumano una nell'altra, battiti di ciglia naturali, sguardo che si muove. `viso(tappe, t)` e `pix(espr=...)` lo usano gia' da soli: i reel fatti con `regia.py` lo hanno senza cambiare nulla. Espressioni nuove: commosso, sollievo, deciso, attento.
- Per far parlare Pix con la bocca che segue le lettere: `stato["parla"] = bocca_testo(secondi, battuta)`. Almeno 5-6 espressioni diverse per reel, ognuna legata a cio' che si dice.
- `mani3d.py`: mani guantate realistiche (modello MIT, Copyright (c) 2019 Amazon), pose in `libreria/pov2/`. `finestra3d.py`, `ante_dentro.py`: finestra che si apre. Esempio: `reel_ladro2.py` (pillola: inizio 70.2, Y 556).
- Dialoghi: ogni battuta deve nascere da quella prima.
- Befana (Epifania): `befana3d.py` crea i pezzi (mani di lana, scopa, lanterna, calza, carbone, volo sul paese) in `libreria/befana/`; `reel_befana.py` e' la scenetta in prima persona (pillola «Commenta PIX»: inizio 62.7, Y 556). Le mani e la lanterna non devono coprire gli occhi di Pix quando si svegliano.
