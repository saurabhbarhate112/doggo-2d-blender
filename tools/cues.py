"""Find shot cut times: each cue phrase is searched (in order) in a Groq word-timestamp json.
usage: python tools/cues.py words.json cues.txt   (one 'name | phrase' per line)  -> prints 'name start'"""
import json, re, sys, difflib
words = json.load(open(sys.argv[1]))["words"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
W = [norm(w["word"]) for w in words]
pos = 0
for line in open(sys.argv[2], encoding="utf8"):
    if "|" not in line:
        continue
    name, phrase = [x.strip() for x in line.split("|", 1)]
    toks = [norm(t) for t in phrase.split() if norm(t)]
    best, bi = 0, None
    for i in range(pos, min(len(W), pos + 400)):
        sc = sum(difflib.SequenceMatcher(a=t, b=W[i + k]).ratio() for k, t in enumerate(toks) if i + k < len(W)) / len(toks)
        if sc > best + 1e-9:
            best, bi = sc, i
        if sc > 0.97:
            break
    pos = bi + 1
    print(f"{name:24s} {words[bi]['start']:8.2f}  {best:.2f}  {' '.join(w['word'] for w in words[bi:bi+len(toks)])}")
