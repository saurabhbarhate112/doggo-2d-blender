"""Groq whisper-large-v3 transcription with word timestamps.
usage: python tools/transcribe.py <audio> <out.json>"""
import json, os, sys, pathlib, requests
root = pathlib.Path(__file__).resolve().parents[1]
env = dict(l.split("=", 1) for l in (root / ".env").read_text().splitlines() if "=" in l and not l.startswith("#"))
key = os.environ.get("GROQ_API_KEY") or env["GROQ_API_KEY"].strip()
src, out = sys.argv[1], sys.argv[2]
with open(src, "rb") as f:
    r = requests.post("https://api.groq.com/openai/v1/audio/transcriptions",
        headers={"Authorization": f"Bearer {key}"},
        files={"file": (pathlib.Path(src).name, f)},
        data={"model": "whisper-large-v3", "response_format": "verbose_json",
              "timestamp_granularities[]": ["word", "segment"], "language": "en"}, timeout=600)
r.raise_for_status()
pathlib.Path(out).write_text(json.dumps(r.json(), indent=1))
print("ok", len(r.json().get("words", [])), "words")
