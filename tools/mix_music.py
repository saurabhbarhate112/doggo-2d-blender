"""Voice + ducked music bed -> final soundtrack (-14 LUFS, AAC).
usage: python tools/mix_music.py   (edit PLAN below)"""
import json, pathlib, re, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
VOICE = ROOT / "audio" / "tp" / "voice_master.wav"
OUT = ROOT / "audio" / "tp_mix.m4a"
M = ROOT / "assets" / "music"
TRACKS = {"monkeys": M / "Monkeys_Spinning_Monkeys.mp3", "snitch": M / "Sneaky_Snitch.mp3", "duck": M / "Fluffing_a_Duck.mp3"}
END = 505.25
# (start, end, track, offset into the track)  - track changes on era boundaries
PLAN = [(0.0, 81.6, "monkeys", 0.0), (81.6, 219.3, "snitch", 0.0), (219.3, 294.4, "duck", 0.0), (294.4, 400.5, "monkeys", 0.0),
        (400.5, 479.5, "snitch", 18.0), (479.5, END, "duck", 0.0)]
MUSIC_LUFS = -27.0          # bed loudness before ducking
XF = 0.8


def lufs(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1])


gain = {k: MUSIC_LUFS - lufs(p) for k, p in TRACKS.items()}
print("track gains", {k: round(v, 1) for k, v in gain.items()})
inputs, chains, labels = ["-i", str(VOICE)], [], []
for i, (a, b, k, off) in enumerate(PLAN):
    inputs += ["-stream_loop", "-1", "-i", str(TRACKS[k])]
    dur = (b - a) + (XF if b < END else 0)
    fin = 0.0 if a == 0 else XF
    fo_start = dur - (XF if b < END else 3.0)
    chains.append(f"[{i + 1}:a]atrim=start={off}:duration={dur:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo,"
                  f"volume={gain[k]:.2f}dB,afade=t=in:d={max(fin, 0.01)},afade=t=out:st={fo_start:.3f}:d={XF if b < END else 3.0},"
                  f"adelay={int(a * 1000)}|{int(a * 1000)}[m{i}]")
    labels.append(f"[m{i}]")
fc = ";".join(chains)
fc += f";{''.join(labels)}amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=duration={END}[bed]"
fc += ";[0:a]aformat=sample_rates=44100:channel_layouts=stereo,asplit=2[v][sc]"
fc += ";[bed][sc]sidechaincompress=threshold=0.025:ratio=4:attack=20:release=400:makeup=1[duck]"
fc += ";[v][duck]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.84:attack=3:release=80:level=disabled[mix]"
tmp = ROOT / "out" / "mix_pre.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[mix]", "-t", str(END), str(tmp)], check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(tmp), "-af", "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True)
m = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af", ln, "-ar", "48000", "-c:a", "aac", "-b:a", "256k", str(OUT)], check=True)
print("wrote", OUT, "| final", round(lufs(OUT), 1), "LUFS")
