"""Voice every line with the Kokoro AI voice model and build the timeline.

Usage: python3 build_audio.py <model_dir> <out_dir>
Writes: <out_dir>/audio.wav, <out_dir>/timeline.json, <out_dir>/captions.srt
"""
import json
import re
import sys

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

from script import SEGMENTS, VOICES

FPS = 30
SR = 24000
GAP_PART = 0.3      # pause between parts of one segment
GAP_LINE = 0.45     # pause between segments in the same scene
GAP_SCENE = 0.9     # pause when the scene changes
LEAD_IN = 0.6

# How lines should read on screen when the spoken text was tuned for the voice.
CAPTION_FIX = {
    "turns no, into yes, safely": 'turns "no" into "yes, safely"',
    "It's dangerous, isn't a risk assessment": '"It\'s dangerous" isn\'t a risk assessment',
    "not the no,": 'not the "no",',
    "day release": "day-release",
}


def caption_text(text):
    for a, b in CAPTION_FIX.items():
        text = text.replace(a, b)
    return text


def split_caption(text, max_chars=110):
    """Split a line into caption chunks of at most ~2 short lines."""
    sentences = re.split(r"(?<=[.?!])\s+", text)
    chunks = []
    for s in sentences:
        words, cur = s.split(), ""
        for w in words:
            if len(cur) + len(w) + 1 > max_chars and cur:
                chunks.append(cur)
                cur = w
            else:
                cur = f"{cur} {w}".strip()
        if cur:
            chunks.append(cur)
    # merge tiny chunks into the previous one where they fit
    merged = []
    for c in chunks:
        if merged and len(merged[-1]) + len(c) + 1 <= max_chars and len(c) < 30:
            merged[-1] += " " + c
        else:
            merged.append(c)
    return merged


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def main(model_dir, out_dir):
    k = Kokoro(f"{model_dir}/kokoro.onnx", f"{model_dir}/voices.bin")
    track = [np.zeros(int(LEAD_IN * SR), dtype=np.float32)]
    t = LEAD_IN
    shots, captions = [], []
    prev_scene = None

    for si, seg in enumerate(SEGMENTS):
        if si > 0:
            gap = GAP_SCENE if seg["scene"] != prev_scene else GAP_LINE
            track.append(np.zeros(int(gap * SR), dtype=np.float32))
            t += gap
        shot = {"scene": seg["scene"], "step": seg.get("step"), "start": t, "parts": []}
        for pi, part in enumerate(seg["parts"]):
            if pi > 0:
                track.append(np.zeros(int(GAP_PART * SR), dtype=np.float32))
                t += GAP_PART
            if "silence" in part:
                dur = part["silence"]
                track.append(np.zeros(int(dur * SR), dtype=np.float32))
                shot["parts"].append({"start": t, "end": t + dur, "silence": True,
                                      "countdown": part.get("countdown", False)})
                t += dur
                continue
            voice, speed = VOICES[part["who"]]
            audio, sr = k.create(part["text"], voice=voice, speed=speed, lang="en-gb")
            assert sr == SR
            audio = audio.astype(np.float32)
            # trim leading/trailing near-silence
            idx = np.where(np.abs(audio) > 0.01)[0]
            if len(idx):
                audio = audio[max(0, idx[0] - 600): idx[-1] + 1200]
            dur = len(audio) / SR
            # mouth-movement envelope at video frame rate
            hop = SR // FPS
            env = [float(np.sqrt(np.mean(audio[i:i + hop] ** 2))) for i in range(0, len(audio), hop)]
            peak = max(env) or 1.0
            env = [round(min(1.0, e / (peak * 0.7)), 2) for e in env]
            track.append(audio)
            cap = caption_text(part["text"])
            shot["parts"].append({"start": t, "end": t + dur, "who": part["who"],
                                  "text": cap, "env": env})
            # captions: share the line's time across its chunks by length
            chunks = split_caption(cap)
            total = sum(len(c) for c in chunks)
            ct = t
            for c in chunks:
                cd = dur * len(c) / total
                captions.append({"start": ct, "end": ct + cd, "text": c, "who": part["who"]})
                ct += cd
            t += dur
            print(f"{t:7.2f}s  {part['who']:9} {part['text'][:60]}")
        shot["end"] = t
        shots.append(shot)
        prev_scene = seg["scene"]

    # stretch each shot to the start of the next one so there are no gaps
    for a, b in zip(shots, shots[1:]):
        a["end"] = b["start"]
    total = t + 0.2
    shots[-1]["end"] = total

    sf.write(f"{out_dir}/audio.wav", np.concatenate(track), SR)
    with open(f"{out_dir}/timeline.json", "w") as f:
        json.dump({"fps": FPS, "duration": total, "shots": shots, "captions": captions}, f)
    with open(f"{out_dir}/captions.srt", "w") as f:
        for i, c in enumerate(captions, 1):
            f.write(f"{i}\n{srt_time(c['start'])} --> {srt_time(c['end'])}\n{c['text']}\n\n")
    print(f"Total duration: {total:.1f}s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
