"""Esporta un reel in 2 parti in parallelo e unisce: python3 esporta_diviso.py modulo OUT.mp4 (il modulo ha fotogramma, suoni, DUR, VOL)"""
import sys, importlib, subprocess, os
from montaggio import *
def parte(mod, k):
    R = importlib.import_module(mod); n = int(round(R.DUR * FPS)); m = n // 2; a, b = (0, m) if k == 0 else (m, n); p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", f"/tmp/k/parte{k}.mp4"], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(R.fotogramma(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
if len(sys.argv) > 3: parte(sys.argv[1], int(sys.argv[3])); sys.exit()
mod, out = sys.argv[1:3]; os.makedirs("/tmp/k", exist_ok=True); P = [subprocess.Popen([sys.executable, __file__, mod, out, str(k)]) for k in (0, 1)]; assert all(p.wait() == 0 for p in P)
R = importlib.import_module(mod); R.suoni().salva("/tmp/k/sfx.wav"); open("/tmp/k/l.txt", "w").write("file parte0.mp4\nfile parte1.mp4\n")
subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "/tmp/k/l.txt", "-stream_loop", "-1", "-i", f"{REPO}/musica/pix-lofi.mp3", "-i", "/tmp/k/sfx.wav", "-filter_complex", f"[1:a]atrim=0:{R.DUR},volume={R.VOL},afade=t=out:st={R.DUR-1.2}:d=1.2[m];[m][2:a]amix=inputs=2:normalize=0,alimiter=limit=0.89[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-t", str(R.DUR), "-movflags", "+faststart", out])
