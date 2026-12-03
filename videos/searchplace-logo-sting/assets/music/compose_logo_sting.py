"""Sound for the SearchPlace logo sting (6.5 s). Synthesised here, no samples, free to use.

0.10 bar appears (soft swish) · 0.5–1.2 typing · 1.32 mic tap · 1.65 morph swish
2.30 logo lands (bell chord) · 3.75 wave of light (shimmer + airy swell + bright bell)
A quiet C-major pad holds everything together.

Usage: python3 compose_logo_sting.py OUT.wav
"""
import sys
import wave

import numpy as np

SR = 48000
DUR = 6.5
N = int(SR * DUR)
rng = np.random.default_rng(20261203)
L = np.zeros(N)
R = np.zeros(N)


def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def add(sig, start, pan=0.0, gain=1.0):
    i0 = int(round(start * SR))
    sig = sig[: N - i0]
    L[i0 : i0 + len(sig)] += sig * np.cos((pan + 1) * np.pi / 4) * gain
    R[i0 : i0 + len(sig)] += sig * np.sin((pan + 1) * np.pi / 4) * gain


def onepole(x, cut):
    cut = np.broadcast_to(np.asarray(cut, dtype=float), x.shape)
    a = np.exp(-2 * np.pi * cut / SR)
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a[i]) * x[i] + a[i] * acc
        y[i] = acc
    return y


def bell(freq, dur=2.5, vel=1.0):
    t = np.arange(int(dur * SR)) / SR
    s = sum(a * np.sin(2 * np.pi * freq * r * t) * np.exp(-t / tau) for r, a, tau in ((1, 1, 1.4), (2, 0.4, 0.8), (2.76, 0.25, 0.5), (5.4, 0.1, 0.25)))
    s[: int(0.002 * SR)] *= np.linspace(0, 1, int(0.002 * SR))
    return s * vel


def click(vel=1.0):
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    hp = np.diff(np.concatenate([[0], rng.standard_normal(n)]))
    return (hp * 0.5 + np.sin(2 * np.pi * 1800 * t) * np.exp(-t / 0.004) * 0.6) * np.exp(-t / 0.007) * vel


def pop(f0, f1, dur=0.1):
    t = np.arange(int(dur * SR)) / SR
    return np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * (t / dur) ** 0.6) / SR) * np.exp(-t / (dur * 0.45))


def swish(dur=0.4):
    tt = np.arange(int(dur * SR)) / SR
    s = onepole(rng.standard_normal(len(tt)), 1200 + 5000 * np.sin(np.pi * tt / dur))
    return s * np.sin(np.pi * tt / dur) ** 2


def swell(dur=1.1):
    tt = np.arange(int(dur * SR)) / SR
    s = onepole(rng.standard_normal(len(tt)), 400 + 7000 * (tt / dur) ** 2)
    env = (tt / dur) ** 1.8 * np.exp(-np.maximum(0, tt - dur * 0.85) / 0.06)
    return s * env


def pad(freqs, dur):
    t = np.arange(int(dur * SR)) / SR
    out = np.zeros(len(t))
    for f in freqs:
        for k in range(1, 6):
            out += np.sin(2 * np.pi * f * k * t + k) * k ** -2
    env = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.0)
    return out * env


add(pad([mtof(48), mtof(55), mtof(60), mtof(64)], DUR), 0, gain=0.02)
add(swish(0.6), 0.1, pan=-0.2, gain=0.05)
for k in range(9):
    add(click(0.7 + 0.3 * (k % 3) / 2), 0.52 + k * 0.075, pan=0.1, gain=0.06)
add(pop(300, 200, 0.12), 1.32, gain=0.07)
add(swish(0.5), 1.65, pan=0.2, gain=0.06)
add(swish(0.35), 1.88, pan=-0.3, gain=0.05)
for m, d in ((72, 0.0), (79, 0.06), (84, 0.12)):
    add(bell(mtof(m), 3.0, 1.0), 2.3 + d, pan=-0.2 + d * 3, gain=0.07)
add(swell(1.0), 2.85, gain=0.05)
for k, m in enumerate((84, 88, 91, 96, 100)):
    add(bell(mtof(m), 1.4, 0.8 - k * 0.1), 3.7 + k * 0.05, pan=-0.4 + k * 0.2, gain=0.04)
add(bell(mtof(88), 2.6, 0.9), 3.95, pan=0.0, gain=0.05)
add(bell(mtof(91), 2.4, 0.7), 4.0, pan=0.2, gain=0.035)

ir = rng.standard_normal(int(1.8 * SR)) * np.exp(-np.arange(int(1.8 * SR)) / SR / 0.45)
ir /= np.sqrt(np.sum(ir**2))
nfft = 1 << (N + len(ir)).bit_length()
wetL = np.fft.irfft(np.fft.rfft(L, nfft) * np.fft.rfft(ir, nfft), nfft)[:N]
wetR = np.fft.irfft(np.fft.rfft(R, nfft) * np.fft.rfft(np.roll(ir, 37), nfft), nfft)[:N]
mixL, mixR = L * 0.85 + wetL * 0.4, R * 0.85 + wetR * 0.4
fade = np.ones(N)
fo = int(5.6 * SR)
fade[fo:] = np.linspace(1, 0, N - fo) ** 1.5
mixL *= fade
mixR *= fade
peak = max(np.abs(mixL).max(), np.abs(mixR).max())
mixL, mixR = np.tanh(mixL / peak * 1.2) / np.tanh(1.2) * 0.89, np.tanh(mixR / peak * 1.2) / np.tanh(1.2) * 0.89
pcm = np.clip(np.stack([mixL, mixR], 1) * 32767, -32768, 32767).astype("<i2")
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("wrote", sys.argv[1])
