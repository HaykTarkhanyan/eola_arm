"""Carries out a hand-written edit list (chapter_NN_*/edit.py). It decides nothing itself.

VOICE  clips of the recording in order: (name, from, to, pause after it). Gaps are filled with the room noise of the same
       recording, joined with short crossfades, so the background never drops out.
SHOTS  pieces of picture in order: Shot(source, length, points). A point (t, s) shows second s of the source at second t of the shot;
       between points the source runs evenly. Two points with the same s hold the frame, a flatter line slows the movement.
"""
import subprocess, wave
from dataclasses import dataclass, field
from pathlib import Path
import numpy as np

SR, FPS = 48000, 30
CLEAN = "highpass=f=75:p=2,highpass=f=75:p=2"        # the same as in room_tone.py


def sound(path, *filters, channels=1, start=None, length=None):
    cmd = ["ffmpeg", "-nostdin", "-v", "error"] + (["-ss", str(start)] if start is not None else []) + (["-t", str(length)] if length else [])
    cmd += ["-i", str(path), "-vn"] + (["-af", ",".join(filters)] if filters else []) + ["-ac", str(channels), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)
    return x.reshape(-1, channels) if channels > 1 else x


class Room:
    """Room noise without end: the bed is repeated with a crossfade at the seam."""
    def __init__(self, path):
        self.bed, self.at = sound(path), 0

    def take(self, n):
        x = int(0.05*SR); out = np.zeros(0, np.float32)
        while len(out) < n:
            piece = self.bed[self.at:self.at+n-len(out)+x]; self.at += len(piece)
            if self.at >= len(self.bed)-x: self.at = 0
            out = piece if not len(out) else mix(out, piece, x)
        return out[:n]


def mix(a, b, x):
    """b after a, overlapping by x samples with an even-power crossfade."""
    x = min(x, len(a), len(b)); r = np.linspace(0, np.pi/2, x, dtype=np.float32)
    return np.concatenate([a[:-x], a[-x:]*np.cos(r)+b[:x]*np.sin(r), b[x:]]) if x else np.concatenate([a, b])


def voice_track(recording, room, clips, lead, tail, fade=0.025):
    """Returns the sound and {name: (start, end)} in the new video."""
    # one recording, or {number: recording} with clips (name, number, from, to, pause)
    many = isinstance(recording, dict); sounds = {k: sound(r, CLEAN) for k, r in recording.items()} if many else {0: sound(recording, CLEAN)}
    tone, X = Room(room), int(fade*SR)
    out, times = tone.take(int(lead*SR)+X), {}
    for name, *which, a, b, pause in clips:
        piece = sounds[which[0] if many else 0][int(a*SR):int(b*SR)]; start = len(out)-X
        out = mix(out, piece, X); times[name] = (start/SR, (start+len(piece))/SR)
        if pause > 0: out = mix(out, tone.take(int(pause*SR)+2*X), X); out = out[:start+len(piece)+int(pause*SR)+X]
        elif pause < 0: raise ValueError(f"{name}: a pause can't be negative")
    return mix(out, tone.take(int(tail*SR)+X), X), times


@dataclass
class Shot:
    source: str                                      # a name from SOURCES
    length: float                                    # seconds in the new video
    points: list                                     # [(second of the shot, second of the source), ...]
    draw: object = None                              # function(frame, t, s) that changes the picture
    note: str = ""
    smooth: bool = False
    fade_in: float = 0
    fade_out: float = 0


def frames(path, start, stop, size):
    """Frames of a source with their times, read once from start to stop."""
    w, h = size
    fps = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout.strip().strip(",")
    num, den = fps.split("/"); f = float(num)/float(den); first = max(0, int(start*f+1e-6))
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{max(0, (first-0.25)/f):.5f}", "-i", str(path), "-an", "-vf", f"scale={w}:{h}:flags=area",
                          "-frames:v", str(int((stop-start)*f)+4), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    k = first
    try:
        while True:
            b = p.stdout.read(w*h*3)
            if len(b) < w*h*3: break
            yield k/f, np.frombuffer(b, np.uint8).reshape(h, w, 3); k += 1
    finally:                                         # also when the reader is closed before the end, or ffmpeg would wait for ever
        p.kill(); p.stdout.close(); p.wait()


def render(shots, sources, audio, dest, size, crf=20, preset="veryfast"):
    w, h = size; wav = Path(dest).with_suffix(".wav")
    a = audio if audio.ndim == 2 else np.stack([audio, audio], 1)
    with wave.open(str(wav), "wb") as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(a, -1, 1)*32767).astype("<i2").tobytes())
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-", "-i", str(wav),
                            "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p",
                            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(dest)],
                           stdin=subprocess.PIPE)
    began, done = 0.0, 0
    for i, s in enumerate(shots):
        t, v = np.array(s.points, float).T
        if (np.diff(t) < 0).any() or (np.diff(v) < -1e-6).any(): raise ValueError(f"shot {i} ({s.note}): points must run forwards")
        n = round((began+s.length)*FPS)-done; when = np.arange(n)/FPS; want = np.interp(when, t, v)
        reader = frames(sources[s.source], want[0], want[-1], size); now = next(reader, None); ahead = next(reader, None)
        if now is None: raise ValueError(f"shot {i} ({s.note}): no picture at {want[0]:.2f} s of {s.source}")
        for tt, sec in zip(when, want):
            while ahead is not None and ahead[0] <= sec+1e-3: now, ahead = ahead, next(reader, None)
            part = (sec-now[0])/(ahead[0]-now[0]) if ahead is not None else 0
            pic = now[1]
            if s.smooth and 0.1 < part < 0.9: pic = (now[1]*(1-part)+ahead[1]*part+0.5).astype(np.uint8)      # slowed down: blend, or it stutters
            img = s.draw(pic.copy(), tt, sec) if s.draw else pic
            k = min(1, (tt+1/FPS)/s.fade_in if s.fade_in else 1, (s.length-tt)/s.fade_out if s.fade_out else 1)
            enc.stdin.write((img if k >= 1 else (img*max(k, 0)).astype(np.uint8)).tobytes())
        reader.close(); done += n; began += s.length
        if hasattr(s.draw, "close"): s.draw.close()
        print(f"  shot {i+1}/{len(shots)} at {began-s.length:6.1f} s, {s.length:5.1f} s  {s.note}", flush=True)
    enc.stdin.close()
    if enc.wait(): raise SystemExit("ffmpeg failed")
    wav.unlink()


def still(path, sec, size):
    """One frame of a source."""
    reader = frames(path, sec, sec+0.1, size)
    try: return next(reader)[1].copy()
    finally: reader.close()


class Beside:
    """A second source that runs along with a shot: picture(s) gives its frame at second s, s only ever grows."""
    def __init__(self, path, start, stop, size):
        self.read = frames(path, start, stop, size); self.now = next(self.read); self.ahead = next(self.read, None)

    def picture(self, s):
        while self.ahead is not None and self.ahead[0] <= s+1e-3: self.now, self.ahead = self.ahead, next(self.read, None)
        return self.now[1]

    def close(self): self.read.close()


def even(voice, times, level=-18.5, most=2.5):
    """The voice at the level of the finished chapter 2, single sentences evened out by at most 2.5 dB, loud peaks held down softly."""
    t = np.arange(len(voice))/SR; talk = np.concatenate([voice[int(a*SR):int(b*SR)] for a, b in times.values()])
    rms = np.sqrt((talk[:len(talk)//4800*4800].reshape(-1, 4800)**2).mean(1)); voice = voice*(10**(level/20)/np.median(rms[rms > rms.max()/30]))
    loud = {k: 20*np.log10(np.sqrt((voice[int(a*SR):int(b*SR)]**2).mean())) for k, (a, b) in times.items()}; mid = np.median(list(loud.values()))
    knots = [(x, float(np.clip(mid-loud[k], -most, most))) for k, (a, b) in times.items() for x in (a, b)]
    voice = voice*(10**(np.interp(t, *zip(*knots))/20)).astype(np.float32)
    over = np.abs(voice) > 0.7; voice[over] = np.sign(voice[over])*(0.7+0.25*np.tanh((np.abs(voice[over])-0.7)/0.25))
    return voice


def music_under(path, n, parts, level=-31):
    """The piece of music at the given stretches of the video: [(from, to, seconds of fade in, seconds of fade out), ...]."""
    m = sound(path); out = np.zeros(n, np.float32)
    for a, b, rise, fall in parts:
        z, k = int(a*SR), min(int((b-a)*SR), len(m), n-int(a*SR)); s = np.arange(k)/SR
        out[z:z+k] += m[:k]*np.interp(s, [0, rise, k/SR-fall, k/SR], [0, 1, 1, 0]).astype(np.float32)
    return out*(10**(level/20)/np.sqrt((m[:15*SR]**2).mean()))
