import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf
SR = 44100; BPM = 78; beat = 60 / BPM; bar = 4 * beat
rng = np.random.default_rng(3)
def n2f(n): return 440 * 2 ** ((n - 69) / 12)
def env(L, a=0.01, r=0.6):
    t = np.arange(L) / SR; e = np.minimum(1, t / a) * np.exp(-t / r); return e
def keys(notes, dur):
    L = int(dur * SR); t = np.arange(L) / SR; out = np.zeros(L)
    for n in notes:
        f = n2f(n) * (1 + rng.normal(0, 0.0015))
        tone = np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*2*f*t) + 0.12*np.sin(2*np.pi*3*f*t)
        tone *= 1 + 0.03*np.sin(2*np.pi*4.5*t)  # tremolo
        out += tone * env(L, 0.015, 1.6)
    return out / len(notes)
# progression (ii-V-I-vi in F): Gm9, C9, Fmaj7, Dm9
prog = [[55,58,62,65,69],[48,52,58,62,67],[53,57,60,64,67],[50,53,57,60,64]]
bass = [43, 36, 41, 38]
bars = 10; total = int(bars * bar * SR) + SR
mix = np.zeros(total)
for b in range(bars):
    s = int(b * bar * SR); c = prog[b % 4]
    k = keys(c, bar * 1.05); mix[s:s+len(k)] += 0.32 * k[:total-s]
    # second hit on beat 3 (softer)
    s2 = s + int(2.5 * beat * SR); k2 = keys(c[1:4], bar * 0.5); mix[s2:s2+len(k2)] += 0.12 * k2[:total-s2]
    # bass
    L = int(bar * SR); t = np.arange(L) / SR; f = n2f(bass[b % 4])
    bs = np.sin(2*np.pi*f*t) * env(L, 0.02, 1.2); mix[s:s+L] += 0.30 * bs[:total-s]
    # drums: kick 1 & 3(+), snare 2 & 4, hats 8ths swung
    for q in range(4):
        p = s + int(q * beat * SR)
        if q in (0, 2):
            L = int(0.35 * SR); t = np.arange(L) / SR
            kk = np.sin(2*np.pi*(50 + 70*np.exp(-t*25))*t) * np.exp(-t*9); mix[p:p+L] += 0.45 * kk[:total-p]
        if q in (1, 3):
            L = int(0.25 * SR); nz = rng.normal(0, 1, L) * np.exp(-np.arange(L)/SR*18)
            nz = sg.lfilter(*sg.butter(2, [900/(SR/2), 5000/(SR/2)], 'band'), nz); mix[p:p+L] += 0.16 * nz[:total-p]
        for h in (0, 1):
            ph = p + int((h * 0.58) * beat * SR); L = int(0.06 * SR)
            hh = sg.lfilter(*sg.butter(2, 7000/(SR/2), 'high'), rng.normal(0, 1, L)) * np.exp(-np.arange(L)/SR*60)
            mix[ph:ph+L] += (0.05 if h else 0.07) * hh[:total-ph]
# vinyl crackle + hiss
crk = np.zeros(total); idx = rng.integers(0, total, 900); crk[idx] = rng.normal(0, 0.25, 900)
crk = sg.lfilter(*sg.butter(1, 3000/(SR/2), 'high'), crk)
hiss = sg.lfilter(*sg.butter(1, 4000/(SR/2), 'low'), rng.normal(0, 0.006, total))
mix += crk * 0.5 + hiss
# warm lowpass, gentle saturation, fades
mix = sg.lfilter(*sg.butter(2, 6500/(SR/2), 'low'), mix)
mix = np.tanh(mix * 1.4) / np.tanh(1.4)
mix = mix[: int(bars * bar * SR)]
fade = int(1.5 * SR); mix[:int(0.3*SR)] *= np.linspace(0, 1, int(0.3*SR)); mix[-fade:] *= np.linspace(1, 0, fade)
mix = mix / np.max(np.abs(mix)) * 0.85
st = np.stack([mix, np.roll(mix, int(0.012*SR)) * 0.96], 1)  # light stereo width
wf.write("/home/claude/music/pix_lofi.wav", SR, (st * 32767).astype(np.int16))
print(round(len(mix)/SR, 1), "s")
