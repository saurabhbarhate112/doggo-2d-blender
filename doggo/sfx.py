"""Sound-effect cue registry.  Shots call sfx(t, name) next to the visual event that makes the sound; render.py
--dump-sfx builds every shot and writes the cue list, and tools/mix_tp2.py places the sounds on those exact times.
Sound files live in assets/sfx/<name>.mp3 (made by tools/sfx_gen.py from assets/sfx/library.json)."""
from . import core

EVENTS = []


def sfx(t, name, gain=0.0):
    """t: shot-local seconds; gain: dB relative to the sound's library level"""
    EVENTS.append((round(core._state["t0"] + t, 3), name, float(gain)))
