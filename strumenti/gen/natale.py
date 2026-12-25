"""Decorazioni natalizie su un reel già fatto: cappello di Babbo Natale che segue Pix, neve, lucine in alto."""
import sys, subprocess, numpy as np, cv2, random, math
from PIL import Image, ImageDraw

W, H, FPS = 1080, 1920, 30
LIME = np.array([0xD4, 0xFF, 0x3A], np.int16)

def make_hat(w=420):
    S = 4; hw, hh = w * S, int(w * 0.70) * S
    im = Image.new("RGBA", (hw, hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    red, dark, white = (214, 40, 46, 255), (170, 24, 32, 255), (250, 250, 246, 255)
    base_y = hh * 0.78
    # cone flopping to the right
    d.polygon([(hw * 0.06, base_y), (hw * 0.94, base_y), (hw * 0.80, hh * 0.42), (hw * 0.96, hh * 0.30),
               (hw * 0.66, hh * 0.18), (hw * 0.30, hh * 0.30)], fill=red)
    d.polygon([(hw * 0.80, hh * 0.42), (hw * 0.96, hh * 0.30), (hw * 0.72, hh * 0.24)], fill=dark)
    # brim
    d.rounded_rectangle((0, base_y - hh * 0.06, hw, hh * 0.98), radius=int(hh * 0.12), fill=white)
    # pom-pom
    r = hw * 0.085; cx, cy = hw * 0.92, hh * 0.28
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=white)
    return np.array(im.resize((w, int(w * 0.70)), Image.LANCZOS))

HAT = make_hat()

def blend(frame, rgba, x, y):
    h, w = rgba.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return
    sub = rgba[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    a = sub[..., 3:4] / 255.0
    roi = frame[y0:y1, x0:x1].astype(np.float32)
    frame[y0:y1, x0:x1] = (roi * (1 - a) + sub[..., :3] * a).astype(np.uint8)

def find_pix(frame, y0=880):
    reg = frame[y0:1600].astype(np.int16)
    mask = (np.abs(reg - LIME).sum(axis=2) < 70).astype(np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(mask)
    best = None
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < 8000 or w < 120: continue
        if not (0.75 < h / w < 1.9): continue
        if best is None or a > best[4]: best = (x, y + y0, w, h, a)
    return best

rnd = random.Random(12)
FLAKES = [[rnd.uniform(0, W), rnd.uniform(-H, H), rnd.uniform(2.5, 6), rnd.uniform(60, 140), rnd.uniform(0, 6.28)] for _ in range(70)]
BULB_COLORS = [(255, 70, 70), (255, 210, 60), (90, 200, 255), (212, 255, 58), (255, 140, 220)]

def decorate(frame, t, prev):
    over = frame.copy()
    for fx, fy, r, sp, ph in FLAKES:
        y = (fy + sp * t) % (H + 40) - 20; x = fx + 18 * math.sin(t * 1.3 + ph)
        cv2.circle(over, (int(x), int(y)), int(r), (245, 248, 255), -1, cv2.LINE_AA)
    frame[:] = cv2.addWeighted(over, 0.45, frame, 0.55, 0)
    # string of lights along the top
    pts = [(int(x), int(40 + 28 * math.sin(x / W * math.pi * 3))) for x in range(-20, W + 40, 20)]
    cv2.polylines(frame, [np.array(pts, np.int32)], False, (60, 90, 60), 4, cv2.LINE_AA)
    for k, x in enumerate(range(30, W, 90)):
        y = int(40 + 28 * math.sin(x / W * math.pi * 3)) + 14
        on = (int(t * 2.5) + k) % 3 != 0
        c = BULB_COLORS[k % len(BULB_COLORS)]
        c = c if on else tuple(int(v * 0.45) for v in c)
        cv2.ellipse(frame, (x, y), (11, 16), 0, 0, 360, c, -1, cv2.LINE_AA)
    # santa hat on Pix
    p = find_pix(frame, 0 if t < 1.6 else 880)
    if p:
        x, y, w, h, _ = p
        if prev and abs(prev[0] - x) < 40 and abs(prev[1] - y) < 60:  # light smoothing
            x = int(prev[0] * 0.4 + x * 0.6); y = int(prev[1] * 0.4 + y * 0.6); w = int(prev[2] * 0.4 + w * 0.6)
        hw = int(w * 0.86)
        hat = cv2.resize(HAT, (hw, int(hw * 0.70)), interpolation=cv2.INTER_AREA)
        hy = y - int(hat.shape[0] * 0.62)
        if t > 26.4 and hy < 930:  # final scene: never cover the text
            hat = hat[930 - hy:]; hy = 930
        blend(frame, hat, x + w // 2 - hw // 2 + int(w * 0.03), hy)
        return (x, y, w)
    return prev

def run(src, dst, preview_times=None):
    if preview_times:
        out = []
        for t in preview_times:
            raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(t), "-i", src, "-frames:v", "1",
                                  "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            f = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy()
            decorate(f, t, None); out.append(cv2.resize(f, (360, 640), interpolation=cv2.INTER_AREA))
        Image.fromarray(np.hstack(out)).save(dst); return
    dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                            "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    i, prev = 0, None
    while True:
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        f = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy()
        prev = decorate(f, i / FPS, prev); enc.stdin.write(f.tobytes()); i += 1
    enc.stdin.close(); assert enc.wait() == 0 and dec.wait() == 0

if __name__ == "__main__":
    if sys.argv[1] == "--prev": run(sys.argv[2], sys.argv[3], [0.6, 2.5, 6, 12, 20, 27.5])
    else: run(sys.argv[1], sys.argv[2])
