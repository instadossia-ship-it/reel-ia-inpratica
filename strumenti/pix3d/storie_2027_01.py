"""Storie ferme dell'1, 2 e 3 gennaio 2027"""
from storie3d import *
A, B, C = "2027-01-01", "2027-01-02", "2027-01-03"; V, U, N = "studio_viola", "studio_blu", "finestra_notte"
quiz(A, "Cosa hanno trovato i ricercatori dentro un'IA?", ["Un calendario salvato", "Una linea del tempo", "Un orologio interno"], N, dict(espr="curioso", dx="mento", sx="fianco", tilt=.07, look=(.02, .08), cappello=True))
nuovo_reel(A, "Dentro un'IA c'è una", "linea del tempo", "E nessuno gliel'aveva insegnata", N, dict(espr="stelle", dx="su", sx="su", cappello=True))
parola(A, "Probing", "in italiano: sondare", "Interrogare i numeri interni di un'IA per scoprire che cosa ha imparato davvero.", V, dict(espr="concentrato", dx="mento", sx="fianco", yaw=-8, tilt=.06))
curiosita(A, "Nello stesso studio hanno trovato singoli «neuroni del tempo» e «neuroni dello spazio»: si attivano in base a quando e dove.", V)
mito(A, "Un'IA può farsi un'idea della geografia solo leggendo testi.", "Un'IA sa sempre che giorno è oggi.", "MITO", "Senza data o ricerca sul web, conosce solo ciò che ha letto in allenamento.", N, dict(espr="furbo", dx="spalle", sx="fianco"))
quiz(B, "Un'IA capisce se la stanno mettendo alla prova?", ["Mai", "Solo se glielo dicono", "Spesso sì"], U, dict(espr="furbo", dx="bocca", sx="fianco", tilt=-.06))
nuovo_reel(B, "L'IA capisce quando", "è sotto esame?", "Come a scuola, quando entra il preside", U, dict(espr="paura", dx="guancia", sx="guancia"))
curiosita(B, "Quando un'IA usa strumenti da sola, riconosce i test ancora meglio: 0,95 su 1 in uno studio del 2025.", U, dict(espr="sorpreso", dx="aperte", sx="aperte"))
mito(B, "Un voto alto nei test garantisce che un'IA andrà bene anche nell'uso vero.", "Un'IA può farsi un'idea della geografia solo leggendo testi.", "VERITÀ", "Uno studio del MIT ha ritrovato una mappa del mondo nei suoi numeri interni.", U, dict(espr="dubbio", dx="mento", sx="fianco", tilt=.07))
quiz(C, "Cosa può passare da un'IA all'altra con soli numeri?", ["Una preferenza, come i gufi", "Niente di niente", "Solo la matematica"], V, dict(espr="concentrato", dx="guancia", sx="fianco", tilt=.05))
nuovo_reel(C, "Un'IA ha imparato ad", "amare i gufi", "Da soli numeri: nessuno glieli aveva nominati", N, dict(espr="stelle", dx="petto", sx="petto", tilt=.05))
parola(C, "Distillazione", "l'allieva impara dalla maestra", "Allenare un'IA più piccola a imitare le risposte di una più grande.", V, dict(espr="felice", dx="lato", sx="fianco"))
curiosita(C, "Il trucco dei gufi funziona solo se le due IA nascono dallo stesso modello. Se i modelli sono diversi, non passa nulla.", N, dict(espr="stupito", dx="testa", sx="testa"))
mito(C, "Un'IA può imparare dai testi scritti da un'altra IA.", "Un voto alto nei test garantisce che un'IA andrà bene anche nell'uso vero.", "MITO", "Può accorgersi del test, e la vita vera è più varia.", V, dict(espr="curioso", dx="spalle", sx="spalle", look=(0, .05)))
