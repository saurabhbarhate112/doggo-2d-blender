"""Soundtrack for the tp2 pilot: voice + scored music (cue sheet with drop-outs and genre switches, ducked under speech)
+ synced sound effects (cue list from render.py --dump-sfx) + ambience beds -> -14 LUFS AAC.

usage: python tools/mix_tp2.py [SFX_JSON] [OUT]
       (SFX_JSON from: blender -b -P render.py -- --video tp2 --dump-sfx out/tp2_sfx.json)"""
import json, pathlib, re, subprocess, sys
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
SR = 48000
END = 63.0
VOICE = ROOT / "audio" / "tp" / "voice_master.wav"
SFX_DIR = ROOT / "assets" / "sfx"
MUS = ROOT / "assets" / "music"
LIB = json.loads((SFX_DIR / "library.json").read_text(encoding="utf8"))
sfx_json = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "out" / "tp2_sfx.json"
OUT = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "audio" / "tp2_pilot_mix.m4a"

TRACKS = {"polka": "Pixel_Peeker_Polka_-_faster.mp3", "weasel": "Scheming_Weasel_faster.mp3", "pamgaea": "Pamgaea.mp3",
          "invest": "Investigations.mp3", "quirky": "Quirky_Dog.mp3"}
# (start, end, track, offset into track, gain dB rel. bed level, fade-in s, fade-out s)
# silence = a comedic drop-out (the gag lands on a sting or on nothing)
MUSIC = [
    (5.80, 22.60, "polka", 0.0, 0, 0.02, 0.12),       # Grug crashes in -> bouncy polka
    (23.66, 28.40, "polka", 17.9, 0, 0.05, 0.2),      # after the sad trombone ("Zero rolls!")
    (28.44, 30.70, "weasel", 0.0, 1, 0.05, 0.1),      # "Let's find out... personally" (sneaky)
    (33.26, 40.00, "pamgaea", 0.0, 0, 0.3, 0.1),      # Stone Age
    (41.66, 48.74, "invest", 0.0, 0, 0.05, 0.3),      # the case of the missing evidence
    (48.74, 58.40, "pamgaea", 6.8, 0, 0.3, 0.25),     # back outside; cut for the freeze
    (60.76, END, "quirky", 0.0, 1, 0.02, 0.6),        # infomercial
]
AMB = [("bath_amb", 0.0, 5.80, 0), ("bath_amb", 30.70, 31.64, 0), ("wind_amb", 33.26, 40.04, 0),
       ("wind_amb", 48.74, 60.76, 2), ("fire_amb", 36.80, 37.74, 0)]
BED_LUFS = -22.0      # music bed level before ducking (voice is -14)
DUCK_DB = -8.0        # extra music reduction while the voice is talking


def load(path, ss=0.0, t=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", str(path)]
    if t is not None:
        cmd += ["-t", f"{t:.3f}"]
    cmd += ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def lufs(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1])


def db(x):
    return 10 ** (x / 20)


def fades(a, fi, fo):
    n = len(a)
    ni, no = min(n, int(fi * SR)), min(n, int(fo * SR))
    if ni > 1:
        a[:ni] *= np.linspace(0, 1, ni)[:, None]
    if no > 1:
        a[n - no:] *= np.linspace(1, 0, no)[:, None]
    return a


N = int(END * SR)
voice = load(VOICE, 0, END)[:N]
voice = np.pad(voice, ((0, N - len(voice)), (0, 0)))
voice = fades(voice, 0.0, 0.05)

# ---------------------------------------------------------------- music bed + duck
bed = np.zeros((N, 2), np.float32)
gain_cache = {}
for (a, b, k, off, g, fi, fo) in MUSIC:
    if k not in gain_cache:
        gain_cache[k] = BED_LUFS - lufs(MUS / TRACKS[k])
    seg = load(MUS / TRACKS[k], off, b - a)
    seg = fades(seg * db(gain_cache[k] + g), fi, fo)
    i = int(a * SR)
    bed[i:i + len(seg)] += seg[:N - i]
env = np.abs(voice).max(axis=1)
win = int(0.03 * SR)
env = np.convolve(env, np.ones(win) / win, mode="same")
talking = (env > 0.02).astype(np.float32)
# attack 40 ms / release 350 ms smoothing of the duck amount
duck = np.empty(N, np.float32)
att, rel = 1 - np.exp(-1 / (0.04 * SR)), 1 - np.exp(-1 / (0.35 * SR))
cur = 0.0
for i in range(0, N, 48):                      # 1 ms steps
    tgt = talking[i]
    cur += (tgt - cur) * (1 - (1 - (att if tgt > cur else rel)) ** 48)
    duck[i:i + 48] = cur
bed *= (1 - duck * (1 - db(DUCK_DB)))[:, None]

# ---------------------------------------------------------------- sfx + ambience
fxbus = np.zeros((N, 2), np.float32)
cache = {}


def sound(name):
    if name not in cache:
        s = load(SFX_DIR / f"{name}.mp3")
        pk = np.abs(s).max() or 1.0
        lvl = np.abs(s).max(axis=1)
        on = int(np.argmax(lvl > pk * 0.06))
        s = s[max(0, on - int(0.008 * SR)):] / pk * db(-1)
        cache[name] = s
    return cache[name]


events = json.loads(sfx_json.read_text())
for e in events:
    s = sound(e["name"]) * db(LIB[e["name"]]["gain"] + e["gain"])
    i = int(e["t"] * SR)
    if i >= N:
        continue
    fxbus[i:i + len(s)] += s[:N - i]
for (name, a, b, g) in AMB:
    s = sound(name)
    n = int((b - a) * SR)
    rep = np.tile(s, (n // len(s) + 1, 1))[:n]
    rep = fades(rep * db(LIB[name]["gain"] + g), 0.15, 0.15)
    i = int(a * SR)
    fxbus[i:i + n] += rep[:N - i]

mix = voice + bed + fxbus
tmp = ROOT / "out" / "tp2_mix_pre.wav"
stems = ROOT / "out" / "tp2_stems"
stems.mkdir(parents=True, exist_ok=True)
for nm, arr in (("mix_pre", mix), ("music", bed), ("sfx", fxbus)):
    p = tmp if nm == "mix_pre" else stems / f"{nm}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", str(p)],
                   input=np.clip(arr, -4, 4).astype(np.float32).tobytes(), check=True)
lim = ROOT / "out" / "tp2_mix_lim.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af", "alimiter=limit=0.89:attack=3:release=60:level=disabled",
                str(lim)], check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(lim), "-af", "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json", "-f",
                    "null", "-"], capture_output=True, text=True)
m = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(lim), "-af", ln, "-ar", str(SR), "-c:a", "aac", "-b:a", "256k", str(OUT)],
               check=True)
print("events", len(events), "| music gains", {k: round(v, 1) for k, v in gain_cache.items()},
      "| final", round(lufs(OUT), 1), "LUFS ->", OUT)
