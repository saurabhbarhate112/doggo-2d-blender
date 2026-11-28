"""ElevenLabs v4 text-to-speech through WaveSpeed.  Submits ONCE (never auto-retries a submit, which would bill twice),
then polls the result and downloads the MP3.

usage:
  python tools/tts_wavespeed.py <text_file> <out.mp3> [--voice ID] [--stability 0.2] [--similarity 0.75]
  python tools/tts_wavespeed.py --resume <prediction_id> <out.mp3>      # only re-poll / re-download
The prediction id is logged to <out>.json right after submission, so a failed download never needs a new submit."""
import argparse, json, os, pathlib, sys, time
import requests

ROOT = pathlib.Path(__file__).resolve().parents[1]
ENV = dict(l.split("=", 1) for l in (ROOT / ".env").read_text().splitlines() if "=" in l and not l.startswith("#"))
KEY = (os.environ.get("WAVESPEED_AI_API_KEY") or ENV["WAVESPEED_AI_API_KEY"]).strip()
H = {"Authorization": f"Bearer {KEY}"}
SUBMIT = "https://api.wavespeed.ai/api/v3/elevenlabs/eleven-v4"
RESULT = "https://api.wavespeed.ai/api/v3/predictions/{}/result"

ap = argparse.ArgumentParser()
ap.add_argument("text_file", nargs="?")
ap.add_argument("out")
ap.add_argument("--resume", default=None)
ap.add_argument("--voice", default="unWb9iRIK7Xxf4A5Hfis")
ap.add_argument("--stability", type=float, default=0.2)
ap.add_argument("--similarity", type=float, default=0.75)
a = ap.parse_args()
out = pathlib.Path(a.out)
log = out.with_suffix(".json")

if a.resume:
    pid = a.resume
else:
    text = pathlib.Path(a.text_file).read_text(encoding="utf8").strip()
    assert 1 <= len(text) <= 10000, f"text length {len(text)} outside 1..10000"
    body = {"text": text, "voice_id": a.voice, "stability": a.stability, "similarity": a.similarity}
    r = requests.post(SUBMIT, headers={**H, "Content-Type": "application/json"}, json=body, timeout=120)
    js = r.json() if r.headers.get("content-type", "").startswith("application/json") else {"raw": r.text}
    data = js.get("data", js)
    pid = data.get("id")
    log.write_text(json.dumps({"submit_status": r.status_code, "response": js, "chars": len(text),
                               "params": {k: v for k, v in body.items() if k != "text"}}, indent=1))
    print("submitted", r.status_code, "id", pid, "chars", len(text), flush=True)
    if not pid:
        sys.exit("submit failed (not retrying automatically): " + json.dumps(js)[:500])

url = None
for i in range(400):
    try:
        r = requests.get(RESULT.format(pid), headers=H, timeout=60)
        if r.status_code in (429,) or r.status_code >= 500:
            time.sleep(10); continue
        js = r.json(); data = js.get("data", js)
        st = data.get("status")
        if st == "completed" and data.get("outputs"):
            url = data["outputs"][0]
            break
        if st in ("failed", "cancelled", "timeout", "deleted"):
            sys.exit(f"prediction {pid} {st}: {data.get('error')}")
    except requests.RequestException as e:
        print("poll error", e, flush=True)
        time.sleep(10); continue
    time.sleep(3)
if not url:
    sys.exit(f"gave up polling {pid}; resume with --resume {pid}")
audio = requests.get(url, timeout=300)
audio.raise_for_status()
out.write_bytes(audio.content)
meta = json.loads(log.read_text()) if log.exists() else {}
meta.update({"id": pid, "url": url, "bytes": len(audio.content)})
log.write_text(json.dumps(meta, indent=1))
print("saved", out, len(audio.content), "bytes", flush=True)
