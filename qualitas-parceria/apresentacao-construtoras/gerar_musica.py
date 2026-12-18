"""Gera uma trilha instrumental original e livre de direitos (pad + notas suaves) em WAV."""
import sys
import wave
import numpy as np

SR = 44100
dur = float(sys.argv[2]) if len(sys.argv) > 2 else 50.0
out = sys.argv[1] if len(sys.argv) > 1 else "trilha.wav"
t = np.arange(int(SR * dur)) / SR


def note(f):
    return 440.0 * 2 ** ((f - 69) / 12)


# Progressão Am - F - C - G, 4 s por acorde
chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
bass = [45, 41, 36, 43]
seg = 4.0
mix = np.zeros_like(t)
for i in range(int(np.ceil(dur / seg))):
    c = chords[i % 4]
    start = int(i * seg * SR)
    end = min(int((i + 1) * seg * SR + 0.6 * SR), len(t))
    tt = t[start:end] - t[start]
    env = np.minimum(tt / 0.8, 1.0) * np.exp(-np.maximum(tt - seg, 0) / 0.3)
    pad = sum(np.sin(2 * np.pi * note(m) * tt) + 0.3 * np.sin(2 * np.pi * note(m) * 2.003 * tt) for m in c)
    mix[start:end] += 0.06 * pad * env
    b = np.sin(2 * np.pi * note(bass[i % 4]) * tt) * np.exp(-tt / 2.5)
    mix[start:end] += 0.09 * b
    # arpejo suave em colcheias
    for k in range(8):
        ns = start + int(k * 0.5 * SR)
        ne = min(ns + int(1.5 * SR), len(t))
        if ns >= len(t):
            break
        nt = t[ns:ne] - t[ns]
        m = c[k % 3] + 12
        pl = np.sin(2 * np.pi * note(m) * nt) * np.exp(-nt / 0.45)
        mix[ns:ne] += 0.045 * pl

# eco simples para dar ambiência
d = int(0.32 * SR)
echo = np.zeros_like(mix)
echo[d:] = mix[:-d] * 0.35
mix = mix + echo
fade = int(2.5 * SR)
mix[:fade] *= np.linspace(0, 1, fade)
mix[-fade:] *= np.linspace(1, 0, fade)
mix = mix / np.max(np.abs(mix)) * 0.8
data = (mix * 32767).astype(np.int16)
stereo = np.column_stack([data, data]).ravel()
with wave.open(out, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(stereo.tobytes())
print("ok", out, dur)
