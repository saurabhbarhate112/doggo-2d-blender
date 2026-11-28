"""Render frames of a video timeline with Blender.

blender -b --factory-startup -P render.py -- --video ref --start 0 --end 200 --out out/frames
options:
  --video NAME        videos/NAME/shots.py (must define SHOTS = [(t0, t1, build_fn), ...])
  --start/--end       absolute frame range [start, end)
  --at SECONDS ...    render only these timestamps (previews)
  --shot NAME         restrict to shots whose function name contains NAME
  --scale 0.5         resolution scale (previews)
  --samples N         Cycles samples (default 16)
  --step N            render every Nth frame only (previews)
Identical consecutive frames (no animated value changed) are copied instead of re-rendered.
"""
import bpy, sys, os, importlib, shutil, time, argparse, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
if os.path.isdir(os.path.join(ROOT, "out", "pylib")):      # local Pillow for Blender's Python (see README)
    sys.path.append(os.path.join(ROOT, "out", "pylib"))
from doggo import core  # noqa

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--video", default="ref")
ap.add_argument("--start", type=int, default=0)
ap.add_argument("--end", type=int, default=None)
ap.add_argument("--at", type=float, nargs="*")
ap.add_argument("--shot", default=None)
ap.add_argument("--scale", type=float, default=1.0)
ap.add_argument("--samples", type=int, default=16)
ap.add_argument("--step", type=int, default=1)
ap.add_argument("--out", default=os.path.join(ROOT, "out", "frames"))
ap.add_argument("--keep-going", action="store_true", help="skip shots that fail to build (previews)")
ap.add_argument("--blend", default=None, help="save the built .blend of the first shot here")
ap.add_argument("--dump-sfx", default=None, help="build every shot (no rendering) and write its sfx() events as JSON here")
a = ap.parse_args(argv)

mod = importlib.import_module(f"videos.{a.video}.shots")
SHOTS = mod.SHOTS
a.out = a.out if os.path.isabs(a.out) else os.path.join(ROOT, a.out)
os.makedirs(a.out, exist_ok=True)
res = (int(1920 * a.scale), int(1080 * a.scale))
total_end = core.F(SHOTS[-1][1])
end = a.end if a.end is not None else total_end

want = None
if a.at:
    want = sorted(set(core.F(t) for t in a.at))


def state_sig(sc, f):
    vals = []
    for act in bpy.data.actions:
        for fc in act.fcurves:
            vals.append(round(fc.evaluate(f), 5))
    return hashlib.md5(repr(vals).encode()).hexdigest()


if a.dump_sfx:
    import json
    from doggo import sfx as _sfx
    events = []
    for (t0, t1, fn) in SHOTS:
        core.new_scene(res=(64, 36), samples=1)
        core.set_shot_start(t0)
        _sfx.EVENTS.clear()
        fn()
        core.finalize()
        events += [dict(t=e[0], name=e[1], gain=e[2], shot=fn.__name__) for e in _sfx.EVENTS]
    events.sort(key=lambda e: e["t"])
    with open(a.dump_sfx, "w") as fh:
        json.dump(events, fh, indent=0)
    print(f"wrote {len(events)} sfx events -> {a.dump_sfx}", flush=True)
    sys.exit(0)

t_start = time.time()
n_rendered = n_copied = 0
for (t0, t1, fn) in SHOTS:
    f0, f1 = core.F(t0), core.F(t1)
    if a.shot and a.shot not in fn.__name__:
        continue
    frames = [f for f in range(max(f0, a.start), min(f1, end)) if (f - f0) % a.step == 0]
    if want is not None:
        frames = [f for f in want if f0 <= f < f1]
    if not frames:
        continue
    sc = core.new_scene(res=res, samples=a.samples)
    core.set_shot_start(t0)
    try:
        fn()
        core.finalize()
    except Exception:
        import traceback
        print(f"[FAIL] {fn.__name__}", flush=True)
        traceback.print_exc()
        if a.keep_going:
            continue
        raise
    sc.render.resolution_x, sc.render.resolution_y = res
    if a.blend:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.blend))
        a.blend = None
    last_sig, last_file = None, None
    for f in frames:
        sc.frame_set(f)
        out = os.path.join(a.out, f"{f:06d}.png")
        sig = state_sig(sc, f)
        if sig == last_sig and last_file and os.path.exists(last_file):
            shutil.copyfile(last_file, out)
            n_copied += 1
        else:
            sc.render.filepath = out
            bpy.ops.render.render(write_still=True)
            n_rendered += 1
        last_sig, last_file = sig, out
    print(f"[shot] {fn.__name__} {t0:.2f}-{t1:.2f}s frames {frames[0]}..{frames[-1]}", flush=True)

print(f"done: rendered {n_rendered}, copied {n_copied} in {time.time() - t_start:.0f}s", flush=True)
