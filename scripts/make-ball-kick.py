"""Kite case: the soft tap when the ball is pushed off a kite (user request 2026-12-01: ball-roll.mp3 sounded like a
car being dragged, "툭 소리만"). Made here, no recording: a low thump falling 150 -> 70 Hz with a quick decay, and a
very short band of noise for the touch, about 0.22 s. Writes a wav to the path given (then ffmpeg makes
audio/kite/ball-kick.mp3). Run: python -I scripts/make-ball-kick.py out.wav"""
import sys, wave
import numpy as np
R = 44100
t = np.arange(int(R * .22)) / R
f = 70 + 80 * np.exp(-t / .03)                      # pitch falls fast, like a soft ball
thump = np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-t / .045)
rng = np.random.default_rng(7)
noise = rng.standard_normal(t.size)
# the touch: noise smoothed to a dull band, gone in about 10 ms
k = np.ones(6) / 6; touch = np.convolve(noise, k, 'same') - np.convolve(noise, np.ones(40) / 40, 'same')
touch *= np.exp(-t / .006) * .35
sig = thump + touch
sig *= np.minimum(1, t / .002)                      # no click at the very start
sig = sig / np.abs(sig).max() * .8
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((sig * 32767).astype('<i2').tobytes())
