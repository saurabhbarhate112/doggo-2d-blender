"""Vertical 9:16 Short from a segment of the final 16:9 video:
blurred zoomed background, the 16:9 picture in the middle, a hook title on top, big word-by-word captions below.
usage: python tools/make_short.py FINAL.mp4 MIX.m4a WORDS.json START END "HOOK LINE 1|LINE 2" OUT.mp4"""
import json, pathlib, subprocess, sys

src, mix, words_json, a, b, hook, out = sys.argv[1:8]
a, b = float(a), float(b)
ROOT = pathlib.Path(__file__).resolve().parents[1]
FONTS = ROOT / "assets" / "fonts"
words = [w for w in json.load(open(words_json))["words"] if a <= w["start"] < b]


def ts(t):
    t = max(0.0, t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


# captions: groups of up to 3 words, current word highlighted yellow
groups, cur = [], []
for w in words:
    cur.append(w)
    if len(cur) == 3 or w["word"].rstrip().endswith((".", "!", "?", ",")):
        groups.append(cur)
        cur = []
if cur:
    groups.append(cur)
ev = []
for gi, g in enumerate(groups):
    g_end = groups[gi + 1][0]["start"] if gi + 1 < len(groups) else g[-1]["end"] + 0.4
    for k, w in enumerate(g):
        s = w["start"] - a
        e = (g[k + 1]["start"] if k + 1 < len(g) else g_end) - a
        parts = []
        for j, x in enumerate(g):
            word = x["word"].strip().upper()
            parts.append("{\\c&H1AE0FF&}" + word + "{\\c&HFFFFFF&}" if j == k else word)
        ev.append(f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{' '.join(parts)}")
l1, l2 = (hook.split("|") + [""])[:2]
dur = b - a
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Bubblegum Sans,92,&H00FFFFFF,&H00FFFFFF,&H00111111,&H64000000,0,0,0,0,100,100,1,0,1,9,3,2,60,60,330,1
Style: Hook,Bubblegum Sans,104,&H00FFFFFF,&H00FFFFFF,&H00111111,&H64000000,0,0,0,0,100,100,1,0,1,10,4,8,50,50,170,1
Style: Hook2,Bubblegum Sans,104,&H0066E0FF,&H00FFFFFF,&H00111111,&H64000000,0,0,0,0,100,100,1,0,1,10,4,8,50,50,290,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,{ts(0)},{ts(dur)},Hook,,0,0,0,,{l1}
Dialogue: 1,{ts(0)},{ts(dur)},Hook2,,0,0,0,,{l2}
""" + "\n".join(ev) + "\n"
assp = ROOT / "out" / "short.ass"
assp.write_text(ass, encoding="utf8")
fc = ("[0:v]split=2[bg][fg];"
      "[bg]scale=-2:1920,crop=1080:1920,boxblur=24:2,eq=brightness=-0.08[bgb];"
      "[fg]scale=1080:-2[fgs];"
      "[bgb][fgs]overlay=0:(H-h)/2[v0];"
      f"[v0]ass='{assp.as_posix().replace(':', chr(92) + ':')}':fontsdir='{FONTS.as_posix().replace(':', chr(92) + ':')}'[v]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{dur:.3f}", "-i", src, "-ss", f"{a:.3f}", "-t", f"{dur:.3f}",
                "-i", mix, "-filter_complex", fc + f";[1:a]afade=t=in:d=0.3,afade=t=out:st={dur - 0.6:.3f}:d=0.6[a]",
                "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", out], check=True)
print("wrote", out)
