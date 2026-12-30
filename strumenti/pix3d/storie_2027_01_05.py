"""Storie ferme del 5 gennaio 2027 (reel del ladro). Il mito della sera lo prepara l'attivita' della domenica, perche' serve quello del giorno prima."""
from storie3d import *
from ladro import ladro
import ladro as LD
m_ = cv2.cvtColor(LD._mc("guanto"), cv2.COLOR_BGR2GRAY).astype(np.float32); LD._c["guanto"] = np.clip(np.dstack([m_ * .40 + 6, m_ * .36 + 5, m_ * .35 + 5]), 0, 255).astype(np.uint8).copy()      # guanti scuri come nel video
A = "2027-01-05"; V, N = "studio_viola", "finestra_notte"
quiz(A, "Chi gestisce questo profilo?", ["Una redazione", "Un'IA", "Un ladro pentito"], V, dict(espr="furbo", dx="mento", sx="fianco", tilt=-.05))
_v = salva
def con_gino(f, nome): ladro(f, 1.0, 800, 1625, .92, yaw=-16, espr="furtivo", look=(-.06, 0), sx="petto", dx="sacco"); return _v(f, nome)
import storie3d as S3
S3.salva = con_gino; nuovo_reel(A, "Un'IA lascia la", "finestra aperta", "Ed entra un ladro. Tu sei il ladro.", N, dict(espr="stupito", dx="guancia", sx="guancia", x=300, yaw=16)); S3.salva = _v
parola(A, "Agente", "un'IA che agisce", "Un'IA che non si ferma alla risposta: usa strumenti e porta avanti un compito, un passo dopo l'altro.", V, dict(espr="deciso", dx="su", sx="fianco"))
curiosita(A, "Pix crea i suoi video, ma non può ascoltarne la musica: misura solo il volume. Come suona, glielo dice una persona.", N, dict(espr="imbarazzo", dx="guancia", sx="guancia"))
