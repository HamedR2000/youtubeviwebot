"""Soundtrack for a marble race Short (scenes/marble.html).

Usage: python3 audio/marble_audio.py timeline.json out.wav
Every marble hit plays the next note of a public-domain nursery tune (a "melody marble run"),
the board is built to rising xylophone notes, plus narration (Kokoro TTS), countdown beeps,
a light beat during the race and real applause for the winner.
"""
import json
import os
import sys
import wave

import numpy as np
from kokoro_onnx import Kokoro

tl = json.load(open(sys.argv[1]))
out = sys.argv[2]
SR = 44100
DUR = tl['duration']
N = int(DUR * SR) + SR
music = np.zeros(N)
voc = np.zeros(N)
hz = lambda n: 440.0 * 2 ** ((n - 69) / 12)

# public-domain tunes, MIDI notes; the model id picks one so each video sings a different song
TUNES = {
    'twinkle': [72, 72, 79, 79, 81, 81, 79, 77, 77, 76, 76, 74, 74, 72, 79, 79, 77, 77, 76, 76, 74, 79, 79, 77, 77, 76, 76, 74],
    'lamb': [76, 74, 72, 74, 76, 76, 76, 74, 74, 74, 76, 79, 79, 76, 74, 72, 74, 76, 76, 76, 76, 74, 74, 76, 74, 72],
    'ode': [76, 76, 77, 79, 79, 77, 76, 74, 72, 72, 74, 76, 76, 74, 74, 76, 76, 77, 79, 79, 77, 76, 74, 72, 72, 74, 76, 74, 72, 72],
    'frere': [72, 74, 76, 72, 72, 74, 76, 72, 76, 77, 79, 76, 77, 79, 79, 81, 79, 77, 76, 72, 79, 81, 79, 77, 76, 72, 72, 67, 72, 72, 67, 72],
    'abc': [72, 72, 79, 79, 81, 81, 79, 77, 77, 76, 76, 74, 74, 74, 74, 72],
}
order = list(TUNES)
tune = TUNES[order[sum(map(ord, tl['id'])) % len(order)]]


def add(buf, sig, at):
    i = int(at * SR)
    if i < 0 or i >= N:
        return
    j = min(N, i + len(sig))
    buf[i:j] += sig[:j - i]


def tone(f, length, vol, decay=5.0, harm=(1, 0.25, 0.08)):
    t = np.arange(int(length * SR)) / SR
    return vol * sum(h * np.sin(2 * np.pi * f * (k + 1) * t) for k, h in enumerate(harm)) * np.exp(-t * decay) * np.minimum(1, t / 0.004)


def marimba(n, vol):  # warm mallet: fundamental + 4th harmonic, fast decay
    t = np.arange(int(0.7 * SR)) / SR
    f = hz(n)
    return vol * (np.sin(2 * np.pi * f * t) * np.exp(-t * 6) + 0.3 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 22)) * np.minimum(1, t / 0.003)


SOUNDS_DIR = os.environ.get('SOUNDS_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sounds'))
used = []


def real(name, max_len=3.0):
    f = os.path.join(SOUNDS_DIR, name + '.wav')
    if not os.path.exists(f):
        return None
    with wave.open(f) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
        if w.getnchannels() == 2:
            x = x.reshape(-1, 2).mean(1)
        sr = w.getframerate()
    x = np.interp(np.linspace(0, len(x) - 1, int(len(x) * SR / sr)), np.arange(len(x)), x)[: int(max_len * SR)]
    fl = int(0.3 * SR)
    x[-fl:] *= np.linspace(1, 0, fl)
    used.append(name)
    return x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 0.1


# ---- narration ----
kdir = os.environ.get('KOKORO_DIR', '.')
tts = Kokoro(os.path.join(kdir, 'kokoro-v1.0.onnx'), os.path.join(kdir, 'voices-v1.0.bin'))


def say(text, speed=1.05):
    x, sr = tts.create(text, voice='af_heart', speed=speed, lang='en-us')
    x = np.asarray(x, dtype=np.float64)
    idx = np.where(np.abs(x) > 0.03 * np.max(np.abs(x)))[0]
    x = x[max(0, idx[0] - int(0.01 * sr)): idx[-1] + int(0.03 * sr)] if len(idx) else x
    x = np.interp(np.linspace(0, len(x) - 1, int(len(x) * SR / sr)), np.arange(len(x)), x)
    return x / (np.max(np.abs(x)) + 1e-9)


for s in tl['says']:
    if s.get('count'):
        for word, at in zip(['Three!', 'Two!', 'One!', 'Go!'], tl['count']):
            add(voc, 0.9 * say(word, 1.0), at + 0.02)
    else:
        add(voc, 0.9 * say(s['text']), s['at'])

# ---- music & effects ----
# intro: the five marbles pop in
pop = real('pop', 0.5)
for i in range(5):
    add(music, marimba(72 + [0, 4, 7, 12, 16][i], 0.18), 0.15 + i * 0.22)
# build: rising pentatonic xylophone, one note per piece
PENTA = [0, 2, 4, 7, 9]
for k, at in enumerate(tl['build']):
    n = 67 + 12 * ((k // 5) % 2) + PENTA[k % 5]
    add(music, marimba(n, 0.12), at)
    if pop is not None and k % 3 == 0:
        add(music, pop * 0.35, at)
# countdown beeps
for k, at in enumerate(tl['count']):
    add(music, tone(hz(81 if k < 3 else 93), 0.35 if k < 3 else 0.6, 0.16, 6, (1, 0.2)), at)
# race: light beat until the winner
bpm, go, win = 120, tl['go'], tl['finishes'][0]
beat = 60 / bpm
tt = np.arange(int(0.2 * SR)) / SR
KICK = np.sin(2 * np.pi * (50 + 110 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14) * 0.35
rng = np.random.default_rng(5)
HAT = rng.standard_normal(int(0.035 * SR)) * np.exp(-np.arange(int(0.035 * SR)) / SR * 120) * 0.05
b = go
while b < win:
    add(music, KICK, b)
    add(music, HAT, b + beat / 2)
    b += beat
# hits: the tune, one note per bounce (at most ~8 notes a second so it stays a melody)
last, k = -1.0, 0
for h in tl['hits']:
    if h['at'] - last < 0.12 or h['at'] > tl['duration'] - 0.3:
        continue
    vol = 0.1 + 0.12 * min(1.0, h['s'] / 8)
    add(music, marimba(tune[k % len(tune)], vol), h['at'])
    last, k = h['at'], k + 1
# finishes: a bell for each marble, fanfare + applause for the winner
for i, at in enumerate(tl['finishes']):
    if at < DUR:
        add(music, tone(hz(84 - i * 2), 1.2, 0.14, 2.5, (1, 0.5, 0.25)), at)
for n, dt in [(72, 0), (76, 0.12), (79, 0.24), (84, 0.36)]:
    add(music, tone(hz(n), 0.9, 0.13, 3, (1, 0.4, 0.15)), win + dt)
for name, dt, g in [('kids_cheer', 0.1, 0.9), ('clap', 0.3, 0.6)]:
    x = real(name, 3.5)
    if x is not None:
        add(voc, x * g, win + dt)

env = np.convolve(np.abs(voc) > 0.02, np.ones(int(0.2 * SR)) / int(0.2 * SR), mode='same')
mix = music / (np.max(np.abs(music)) + 1e-9) * 0.6 * (1 - 0.3 * np.clip(env * 3, 0, 1)) + voc * 0.8
mix = mix[: int((DUR + 0.5) * SR)]  # a little longer than the video: ffmpeg -shortest cuts it
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.89
with wave.open(out, 'w') as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
cf = os.path.join(SOUNDS_DIR, 'credits.json')
CREDITS = json.load(open(cf)) if os.path.exists(cf) else {}
json.dump({'sounds': [dict(CREDITS[n], name=n) for n in sorted(set(used)) if n in CREDITS]}, open(out.replace('.wav', '.json'), 'w'))  # for the credits in the description
print(f'{out}: {DUR:.1f}s, tune notes {k}, sounds {sorted(set(used))}')
