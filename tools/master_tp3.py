"""Pilot 3 voice: insert gag pauses, light 'transmission from space' colour, compress, -14 LUFS.  Writes
audio/tp3/voice_master.wav and audio/tp3/voice_master_words.json (word times shifted by the inserted pauses)."""
import json, pathlib, subprocess, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
A = ROOT / "audio" / "tp3"
words = json.loads((A / "vo_raw_words.json").read_text())["words"]


def end_of(word, after):
    for w in words:
        if w["start"] >= after - 0.05 and w["word"].strip().lower().strip(".,!?") == word:
            return w["end"]
    raise KeyError(word)


INSERTS = [(9.01, 0.6), (44.485, 1.5)]   # (at, seconds of silence) - measured silent points between words
raw = A / "vo_raw.mp3"
parts, last = [], 0.0
fc, n = [], 0
for i, (at, dur) in enumerate(INSERTS):
    fc.append(f"[0:a]atrim={last}:{at},asetpts=PTS-STARTPTS[p{n}]"); n += 1
    fc.append(f"anullsrc=r=44100:cl=mono,atrim=0:{dur}[p{n}]"); n += 1
    last = at
fc.append(f"[0:a]atrim=start={last},asetpts=PTS-STARTPTS[p{n}]"); n += 1
fc.append("".join(f"[p{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[cat]")
colour = ("highpass=f=110,lowpass=f=8200,equalizer=f=300:t=q:w=1:g=-2.5,equalizer=f=2400:t=q:w=1.2:g=3,"
          "equalizer=f=9000:t=h:w=1:g=1.5,aecho=0.85:0.35:14:0.12,"
          "acompressor=threshold=0.1:ratio=3:attack=8:release=120:makeup=2,alimiter=limit=0.9:level=disabled")
fc.append(f"[cat]aformat=sample_rates=44100:channel_layouts=mono,{colour}[out]")
tmp = ROOT / "out" / "tp3_vo_pre.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-filter_complex", ";".join(fc), "-map", "[out]", str(tmp)], check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(tmp), "-af", "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json", "-f", "null",
                    "-"], capture_output=True, text=True)
m = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af", ln, "-ar", "48000", str(A / "voice_master.wav")], check=True)
shifted = []
for w in words:
    d = sum(dur for at, dur in INSERTS if w["start"] + 0.04 >= at)
    shifted.append(dict(w, start=round(w["start"] + d, 3), end=round(w["end"] + d, 3)))
(A / "voice_master_words.json").write_text(json.dumps({"words": shifted}, indent=0))
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(A / "voice_master.wav")],
                           capture_output=True, text=True).stdout)
print("inserts", INSERTS, "| duration", round(dur, 2))
