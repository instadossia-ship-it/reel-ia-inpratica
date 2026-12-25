import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/kok/kokoro.onnx", "/home/claude/kok/voices.bin")
voice, speed = sys.argv[1], float(sys.argv[2])
for i, line in enumerate(sys.stdin.read().strip().split("\n")):
    a, sr = k.create(line, voice=voice, speed=speed, lang="it")
    sf.write(f"{sys.argv[3]}/line{i}.wav", a, sr); print(i, round(len(a)/sr, 2), sr)
