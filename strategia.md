# Strategia di @ia.inpratica — cosa funziona

Quaderno degli appunti aggiornato ogni domenica dall'attività settimanale.
Serve a imparare, settimana dopo settimana, quali reel fanno più visualizzazioni.

## Regole attuali (si aggiornano con i dati)
- Mix settimanale: circa 5 reel su 7 seguono i formati/temi/ganci che finora rendono di più; 2 su 7 sono esperimenti (nuovo formato, nuovo tipo di gancio o tema diverso) per scoprire cose nuove.
- Una regola si cambia solo con abbastanza dati (almeno 2-3 reel simili): una sola settimana non basta per concludere.
- Metriche, in ordine di importanza per la crescita: visualizzazioni e account raggiunti; condivisioni e salvataggi (segnale forte di qualità); commenti; like.

## Cosa sappiamo finora
- Settimana 14-20 dic 2026: prima settimana, dati ancora troppo pochi per trarre conclusioni.
  - Linea scelta: concetti avanzati dell'IA spiegati in parole semplici, con la mascotte Pix, senza voce, musica lofi originale.
  - Il proprietario ha scartato i contenuti basilari (prompt, trucchi generici): troppo banali.

## Tendenze esterne (ricerca web settimanale)
- (da compilare ogni domenica: formati, ganci, durate e stili che vanno forte nei reel, con fonte e data)

## Preferenze del proprietario (regole fisse)
- REGOLA D'ORO (15/12/2026): ogni giorno contenuti NUOVI. MAI ripetere un reel o una storia (stesso tema, stessa domanda del quiz, stessa parola del giorno, stessa curiosità, stessa scena del dietro le quinte). Prima di creare, controlla tutto calendario.json e la cartella storie/ e scarta ogni idea già usata. UNICA eccezione: un argomento già fatto si può riprendere solo se qualcuno lo chiede nei commenti, nei messaggi o in chat, e sempre come reel NUOVO (titolo, esempio e grafica diversi), mai lo stesso file.
- RISPOSTE AI GIOCHI DELLE STORIE (16/12/2026): se qualcuno risponde alla storia del quiz con una lettera A/B/C, è la risposta al quiz: si risponde sempre. Prima delle 13:10 "lo scopri nel reel delle 13:10"; dopo, si dice se è corretta (e qual è quella giusta, con gentilezza). Stessa cosa per "Mito o verità?": prima della risposta svelata "lo scopri domani sera alle 22:10", dopo si dice se ha indovinato. Non sono messaggi da segnalare al proprietario.
- RISPOSTA DEL QUIZ NEL REEL (16/12/2026): il proprietario non trovava la risposta nel reel. Ogni reel deve mostrare ESPLICITAMENTE, durante la scena che spiega la risposta, una pillola lime in alto (y≈180-270, sopra la barra di avanzamento) "RISPOSTA DEL QUIZ: X" con sotto, in bianco, la risposta in poche parole. La domanda del quiz deve avere la risposta detta chiaramente a parole nel reel, non solo suggerita da uno schema.
- LIVELLO PIÙ ALTO DAL 21/12/2026 (richiesta del proprietario, 16/12): i temi "classici" (token, parola successiva, allucinazioni, embedding, diffusione, RAG, temperatura, contesto, fine-tuning, prompt) ormai la gente li conosce. Dalla settimana del 21/12 si alza ancora il livello: concetti meno scontati e più sorprendenti, sempre spiegati semplici e con analogie. QUESTA REGOLA SOSTITUISCE l'elenco di temi di esempio nelle istruzioni della domenica. Esempi di livello giusto: perché l'attenzione dei transformer guarda tutte le parole insieme; mixture of experts (il modello che accende solo una parte di sé); scaling laws; RLHF e come l'IA impara le "buone maniere"; quantizzazione; distillazione (lo studente piccolo che copia il prof); interpretabilità (aprire la scatola nera, i "neuroni" dei concetti); jailbreak e prompt injection spiegati senza istruzioni pratiche; dati sintetici e "model collapse"; watermark nei testi IA; perché l'IA ragiona meglio "pensando ad alta voce"; agenti e loop di strumenti; latent space; overfitting; benchmark truccati/contaminati; emergenza di capacità. Il gancio deve far dire "questo non lo sapevo".
  AGGIORNAMENTO 16/12 sera: il proprietario vuole ANCORA PIÙ interessante e sorprendente. Già fatto e da NON rifare: perché l'IA sbaglia a contare le lettere (era nel reel sui token). Puntare su scoperte e fenomeni che stupiscono, verificati su fonti serie (articoli di ricerca, blog dei laboratori): es. si può trovare dentro un'IA il "punto" che rappresenta un concetto e, toccandolo, cambiarle la personalità; IA che si accorgono di essere sotto test; "grokking" (un modello che di colpo capisce dopo aver solo memorizzato); "avvelenare" un modello con pochi documenti nascosti nei dati; un adesivo che inganna la visione artificiale (attacchi avversari); capire se un testo era nei dati di allenamento; modelli che imparano un trucco invece del compito (reward hacking); perché le IA tendono a darti ragione (piaggeria); IA che si allenano giocando contro sé stesse. Prima di usare un fenomeno, controlla che sia documentato e spiegalo senza esagerare (niente toni da complotto, niente istruzioni pericolose).
- TIKTOK (16/12/2026): account @ia.in.pratica (con i punti: @ia.inpratica su TikTok era già preso), collegato a Windsor. Su TikTok vanno SOLO i reel, MAI le storie; PROVATO il 16/12: TikTok RIFIUTA i link di GitHub (dominio non verificato), quindi su TikTok NON si pubblica in automatico: il proprietario pubblica a mano. Didascalie TikTok: stessa didascalia + hashtag per il Per te (es. #perte #fyp #imparacontiktok #intelligenzaartificiale #ia #tecnologia #chatgpt + 1-2 sul tema). OBBLIGATORIO ogni domenica: per ogni reel crea anche "video_tiktok/<stesso nome>.mp4", cioè lo stesso video SENZA la pillola "RISPOSTA DEL QUIZ" (su TikTok il quiz delle storie non esiste) e con la firma "@ia.in.pratica" al posto di "@ia.inpratica", e aggiungi il campo "video_tiktok" alla voce di calendario.json.
- CONSEGNA TIKTOK (16/12/2026): i video TikTok li consegna al proprietario un'attività separata, "🎬 Video TikTok della settimana pronti", la domenica alle 21:37 (email con titolo diverso, come ha chiesto). La preparazione della domenica deve solo: creare i video_tiktok (vedi regola TIKTOK) entro le 21:30 e, se vuole, aggiungere a ogni voce "didascalia_tiktok" (didascalia + hashtag TikTok: #perte #fyp #imparacontiktok #intelligenzaartificiale #ia #tecnologia #chatgpt + 1 sul tema + #pix).
- MAI DUE RISPOSTE ALLA STESSA PERSONA (20/12/2026): il 20/12 lo stesso commento ("Parole sante") ha ricevuto 3 risposte in 3 controlli, perché i dati di Windsor arrivano in ritardo (cache) e le risposte già date non si vedevano. Il proprietario ne ha fatte cancellare 2. Ora ogni risposta viene segnata in risposte.json (id del commento o del messaggio): se l'id è già lì, non si risponde mai più.
- REEL PROMESSI (15/12/2026): alle domande sull'IA nei commenti e nei messaggi si risponde lì se bastano poche frasi; se serve un reel, la risposta promette "un reel la settimana prossima". Ogni domenica, PRIMA di scegliere i temi, cerca tra le risposte dell'account (commenti e messaggi della settimana) quelle che promettono un reel per la settimana prossima: quei reel vanno fatti OBBLIGATORIAMENTE nella settimana che stai preparando (hanno la precedenza sugli altri temi). Nella didascalia ringrazia chi ha fatto la domanda ("Me l'avete chiesto nei commenti...", senza nomi se è un messaggio privato) e annota la promessa mantenuta in "Storico reel"
- Niente contenuti basilari: solo concetti avanzati spiegati semplice.
- Mascotte Pix sempre presente; niente voce sintetica; musica lofi originale di Pix.
- Scena finale fissa che invita a fare domande nei commenti.
- STORIE: 5 al giorno (deciso il 15/12/2026). 09:10 quiz A/B/C sul tema del reel (risposta nel reel delle 13:10); 13:10 "nuovo reel"; 16:10 a giorni alterni "Parola IA del giorno" (immagine) e "Pix dietro le quinte" (video animato 6-8 s); 19:10 "Lo sapevi?"; 22:10 "Mito o verità?" (affermazione sull'IA, risposta la sera dopo). NIENTE "buonanotte" (scartata dal proprietario).
- Il "dietro le quinte" deve essere OGNI VOLTA DIVERSO: scena, attività di Pix e testo nuovi (mai riusare un video già fatto). Pix deve essere MOLTO animato: braccine che si muovono, oggetti di scena, una piccola storia con imprevisto e finale (es. errore → festa). Già fatti: Pix al computer (scrive codice, ERRORE, poi FUNZIONA con coriandoli); Pix DJ in consolle (cuffie, scratch, luci, braccia in alto). Idee: Pix che fa il caffè e lo rovescia, Pix che legge una pila di articoli e ne viene sommerso, Pix alla lavagna che sceglie i temi, Pix che risponde ai commenti a raffica, Pix che fa ginnastica prima di lavorare, Pix detective che controlla i fatti con la lente, Pix che gioca ai videogiochi in pausa, Pix in videochiamata con un robot.

## Affiliazioni (deciso il 15/12/2026)
- Strumenti scelti: ElevenLabs (voci), PixVerse (video IA), Gamma (presentazioni). Di riserva: HeyGen.
- Il proprietario ASPETTA a iscriversi. Ogni domenica controlla i follower: appena superano 450, scrivilo nel messaggio finale ("Sei vicino ai 500 follower: è il momento di iscriverti ad ElevenLabs, PixVerse e Gamma") e ripetilo ogni domenica finché non arrivano i link.
- Stato: il proprietario deve ancora iscriversi e mandare i link. FINCHÉ NON CI SONO I LINK, nessun reel nomina questi strumenti e nessuna didascalia ha #adv.
- Quando arrivano i link: al massimo 1 reel su 7 a settimana collegato a uno strumento, sempre un concetto avanzato (es. "Come fa l'IA a clonare una voce?", "Come nasce un video dal nulla?"), con "link in bio" a fine didascalia e #adv. Lo strumento è un esempio, non il centro del reel.

## Ipotesi da verificare
- Ganci a domanda curiosa ("Perché l'IA sbaglia a contare le lettere?") contro ganci a promessa ("Il segreto dei generatori di immagini").
- Temi legati a strumenti famosi (ChatGPT) contro temi più astratti (embedding).
- Reel più corti (circa 20 s) contro più lunghi (circa 28 s).
- Orario di pubblicazione 13:10: da confrontare in futuro con la sera (19-21).

## Storico reel
| data | titolo | tipo di gancio | tema | durata | views | reach | salvati | condivisioni | commenti | like |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-14 | Benvenuto con Pix | presentazione | profilo | 20 s | | | | | | |
| 2026-12-15 | Token: perché l'IA sbaglia a contare le lettere | domanda curiosa | come leggono i modelli | 27 s | | | | | | |
| 2026-12-16 | ChatGPT sa cosa sta dicendo? (parola successiva) | domanda curiosa | come funzionano i LLM | 28 s | | | | | | |
| 2026-12-17 | Perché l'IA inventa cose (allucinazioni) | domanda curiosa | limiti dell'IA | 27 s | | | | | | |
| 2026-12-18 | Come l'IA capisce i significati (embedding) | domanda curiosa | rappresentazioni | 27 s | | | | | | |
| 2026-12-19 | Come nasce un'immagine dal nulla (diffusione) | domanda curiosa | IA per immagini | 26 s | | | | | | |
| 2026-12-20 | Come un chatbot conosce i tuoi documenti (RAG) | domanda curiosa | IA nelle aziende | 27 s | | | | | | |
