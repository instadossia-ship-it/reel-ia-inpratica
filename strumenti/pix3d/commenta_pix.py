"""Aggiunge la pillola «Commenta PIX» alla scena finale di un reel INSTAGRAM (mai su TikTok: li' il servizio non c'e').
uso: python3 commenta_pix.py ENTRA.mp4 ESCE.mp4 SECONDO_INIZIO Y_PILLOLA [2d]
3D: Y=556 (sopra la cornice della finestra), SECONDO = inizio della scena finale + 1.0; 2D: Y=372"""
import sys, os, math, subprocess, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
QUI = os.path.dirname(os.path.abspath(__file__))
def pillola_png(due_d=False):
    if due_d: f = ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf", 40)
    else:
        f = ImageFont.truetype(os.path.join(QUI, "../fonts/Nunito.ttf"), 41)
        try: f.set_variation_by_axes([900])
        except Exception: pass
    s = "Commenta PIX: ti mando l'approfondimento"; w = int(f.getlength(s)) + 84; h = 86; m = 40
    W, H = w + 2 * m, h + 2 * m; o = Image.new("L", (W, H)); ImageDraw.Draw(o).rounded_rectangle((m, m + 8, m + w, m + 8 + h), h // 2, fill=130)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); im.putalpha(o.filter(ImageFilter.GaussianBlur(12)))
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); r = h / 2
    c.arc(m + r, m + r, r, math.pi / 2, 3 * math.pi / 2); c.arc(m + w - r, m + r, r, -math.pi / 2, math.pi / 2); c.close_path(); c.set_source_rgb(.831, 1, .227); c.fill()
    a = np.frombuffer(sf.get_data(), np.uint8).reshape(H, W, 4)[..., [2, 1, 0, 3]].copy(); al = a[..., 3:4].astype(float) / 255; a[..., :3] = np.where(al > 0, np.minimum(255, a[..., :3] / np.maximum(al, 1e-3)), 0)
    im = Image.alpha_composite(im, Image.fromarray(a)); ImageDraw.Draw(im).text((W / 2, m + h / 2), s, font=f, fill="#0E1116", anchor="mm"); return im
def aggiungi(entra, esce, t0, y, due_d=False):
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", entra])); base = pillola_png(due_d); W, H = base.size
    n = math.ceil((dur - t0) * 30) + 2; mov = esce + ".tmp.mov"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "qtrle", mov], stdin=subprocess.PIPE)
    for k in range(n):
        t = k / 30; z = 1 - math.exp(-9 * t) * math.cos(2 * math.pi * 1.9 * t); z *= 1 + .022 * math.sin(max(0, t - .7) * 2 * math.pi * 1.1) * min(1, max(0, t - .7) * 2); z = max(z, .02)
        z = min(z, 1.07); a, b = 1 / z, 0
        f = base.transform((W, H), Image.Transform.AFFINE, (a, 0, W / 2 * (1 - a), 0, a, H / 2 * (1 - a)), Image.Resampling.BICUBIC)
        if t < .12: f.putalpha(f.getchannel("A").point(lambda v: int(v * t / .12)))
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", entra, "-itsoffset", str(t0), "-i", mov, "-filter_complex", f"[0:v][1:v]overlay=x=(W-w)/2:y={y - 40}:enable='gte(t,{t0})':eof_action=repeat:format=auto,format=yuv420p[v]", "-map", "[v]", "-map", "0:a", "-c:a", "copy", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-r", "30", "-t", str(dur), "-movflags", "+faststart", esce], check=True); os.remove(mov)
if __name__ == "__main__": aggiungi(sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), "2d" in sys.argv[5:])
