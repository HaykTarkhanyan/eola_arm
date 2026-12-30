"""The edit of chapter 5: which take, which picture, where it waits. Every choice here was made by hand.

    python3 edit.py <project folder> <out.mp4> [low|full]        (`plan` instead of the mp4 prints the timeline, `files` the files it needs)
"""
import sys
from pathlib import Path
ROOT = Path(sys.argv[1])
QUALITY = sys.argv[3] if len(sys.argv) > 3 else "low"
SIZE = (854, 480) if QUALITY == "low" else (1920, 1080)
CH, CLIPS = "chapter_05_three_dimensional", f"chapter_05_three_dimensional/renders/hy_{QUALITY}"
FILES = {"grant": f"{CH}/original/original.mp4", "logo": f"{CH}/renders/logos_from_chapter2.mp4",      # both logos, the first 5.8 s of the finished chapter 2
         "composition": "drive_2/Chapter 5/animations/03 00_40 - 00_43 - this is from the previous video - 06 until 03_03 IntroduceIdeaOfComposition.mp4",
         "music": "drive_2/Chapter 2/մոնտաժի ֆայլեր/Gakavik (Saradjian) - Komitas - Armen Babakhanian - Production by Hamazkayin - Hamazkayin Music (youtube).mp3",
         "voice": "drive_2/Chapter 5/voiceover/1.ogg", "room": "voice_for_youtube/room/ch5.wav",
         **{n: f"{CLIPS}/{f}.mp4" for n, f in {"quote": "OpeningQuote", "footnote": "QuickFootnote", "flatland": "PeakOutsideFlatland", "symbolic": "SymbolicThreeDTransform",
            "in_out": "InputWordOutputWord", "matrix_vector": "ShowMatrixVectorMultiplication", "two_matrices": "ShowMatrixMultiplication",
            "graphics": "ComputerGraphicsAndRobotics", "next": "NextVideo", "determinant": "NameDeterminant"}.items()}}
F = {k: ROOT/v for k, v in FILES.items()}
if sys.argv[2] == "files": print("\n".join(FILES.values())); sys.exit()
import numpy as np
sys.path.insert(0, str(ROOT/"editing"))
from assemble import SR, Beside, Shot, render, sound, still, voice_track

# --- Voice: name, from, to (seconds of the recording), pause after it. Beginnings are cut after the breath, just before the word.
VOICE = [
    ("01", 10.38, 15.33, 0.75),      # Ողջույն բոլորին ... ծանոթագրության կարգի մի բան
    ("02", 71.14, 83.00, 0.50),      # Նախորդ երկու տեսանյութերում: third take, the first two have slips
    ("03", 83.86, 88.50, 0.40),      # Ընդհանուր առմամբ
    ("04", 88.95, 89.64, 0.28),      # Ինչո՞ւ
    ("05", 89.97, 102.53, 0.10),     # Առաջին հերթին ... երկչափ տարածության մեջ: first take
    ("06", 121.92, 126.52, 0.80),    # և դրանց շատ հեշտությամբ ...: second take, the first one breaks off here
    ("07", 158.98, 166.50, 0.75),    # Ամեն դեպքում ... հարթությունից: last take
    ("08", 167.27, 173.87, 0.80),    # Օրինակի համար
    ("09", 180.68, 193.93, 0.45),    # Այն կարող ենք պատկերել: third start
    ("10", 288.50, 298.06, 0.30),    # Եվ ճիշտ այնպես: last take
    ("11", 298.36, 314.55, 0.57),    # Եվ փաստորեն
    ("12", 331.27, 335.85, 0.35),    # Այս դեպքում մենք ունենք երեք: third take
    ("13", 336.12, 338.58, 0.35),    # իքսերի ... ի
    ("14", 338.95, 347.30, 0.80),    # իգրեկների ... ժի, և մեր նոր բարեկամ ... կա
    ("16", 353.74, 365.95, 0.80),    # Իրականում
    ("17", 535.70, 542.82, 0.70),    # Առանց ջնջելու: take after the break
    ("18", 614.84, 620.05, 0.45),    # Գրի առնենք: last take
    ("19", 620.80, 627.76, 0.95),    # Կստանանք մի մատրից ... նկարագրում է
    ("20", 629.34, 636.62, 0.70),    # Որպես պարզ օրինակ
    ("21", 646.16, 652.88, 0.50),    # Այսինքն ... ի: third start
    ("22", 653.42, 657.15, 0.45),    # ժի
    ("23", 659.05, 664.80, 0.70),    # կա
    ("24", 666.10, 672.48, 1.00),    # Այս կոորդինատների եռյակները
    ("25", 683.18, 691.82, 0.45),    # Որպեսզի պատկերացնենք: second take, the first stops halfway
    ("26", 692.14, 702.45, 0.65),    # Այդ կոորդինատներից
    ("27", 736.26, 748.47, 0.75),    # Եվ ամենակարևորը: second start
    ("28", 749.18, 759.27, 0.90),    # Այսպիսով
    ("29", 760.84, 765.04, 0.50),    # Նման եղանակով
    ("30", 765.64, 771.92, 0.37),    # Եթե ունենք երկու 3x3
    ("31", 772.22, 779.20, 0.75),    # Սկզբում ... հետո
    ("32", 781.86, 790.32, 0.45),    # Պարզվում է
    ("33", 795.10, 806.45, 0.80),    # Քանզի: second start
    ("34", 820.74, 825.74, 0.60),    # Թվապես: second take
    ("35", 839.76, 854.86, 1.10),    # Նախորդ տեսանյութից: second take, the first was too fast
    ("36", 861.60, 864.64, 0.00),    # Դե իսկ հաջորդ տեսանյութում
]   # Left out: 857.3-861.1 "Նկարագրությունում ... հավելյալ նյութեր և վարժություններ", it is not in the script
LOGO, QUOTE = 5.7, 10.0
LEAD, TAIL = LOGO+QUOTE+0.7, 10.0

voice, T = voice_track(F["voice"], F["room"], VOICE, LEAD, TAIL)
START = {n: (T[n][0], a) for n, a, *_ in VOICE}
at = lambda n, sec=None: T[n][0] if sec is None else T[n][0]+sec-START[n][1]      # when a moment of the recording is heard
end = lambda n: T[n][1]
W, H = SIZE
X, Y = (lambda v: int(round(v*W))), (lambda v: int(round(v*H)))
ramp = lambda t, a, b: float(np.clip((t-a)/(b-a), 0, 1))


# --- Armenian over Grant's 3D footage
def scaled(img, k):
    h, w = int(round(img.shape[0]*k)), int(round(img.shape[1]*k)); s = 4
    yy = np.minimum(((np.arange(h*s)+0.5)/(k*s)).astype(int), img.shape[0]-1); xx = np.minimum(((np.arange(w*s)+0.5)/(k*s)).astype(int), img.shape[1]-1)
    return img[yy][:, xx].reshape(h, s, w, s, 3).mean((1, 3)).astype(np.float32)


def word(sec):
    img = scaled(still(F["in_out"], sec, SIZE), 0.5); y, x = np.where(img.max(2) > 40)
    return img[y.min():y.max()+1, x.min():x.max()+1]


def add_light(frame, img, x, y, alpha):
    part = frame[y:y+img.shape[0], x:x+img.shape[1]]; img = img[:part.shape[0], :part.shape[1]]
    part[:] = np.maximum(part, (img*alpha).astype(np.uint8))


class InputOutput:
    """His 'Input' and 'Output' go away; ours come when the voice says պատկերները (output) and նախապատկերների (input)."""
    def __init__(self, began):
        self.a, self.b, self.began, self.patch = word(0.5), word(1.5), began, None

    def __call__(self, f, t, s):
        t += self.began
        if 83.5 < s < 85.9: f[Y(.195):Y(.315), X(.652):X(.79)] = f[Y(.33):Y(.34), X(.70):X(.75)].mean((0, 1)).astype(np.uint8)
        box = (slice(Y(.155), Y(.24)), slice(X(.368), X(.50)))
        if s < 86.35: self.patch = f[box].copy()                    # the same place just before his word appears
        elif s < 88.3: f[box] = self.patch
        out = min(ramp(t, at("11", 303.3), at("11", 303.7)), 1-ramp(t, at("11", 306.9), at("11", 307.3)))
        inp = min(ramp(t, at("11", 305.5), at("11", 305.9)), 1-ramp(t, at("11", 306.9), at("11", 307.3)))
        add_light(f, self.b, X(.433)-self.b.shape[1]//2, Y(.2)-self.b.shape[0]//2, out)
        add_light(f, self.a, X(.665), Y(.253)-self.a.shape[0]//2, inp)
        return f


class SmallProduct:
    """The two matrices in the corner, as in his video, with Armenian labels."""
    def __init__(self):
        img = scaled(still(F["two_matrices"], 6.5, SIZE), 0.55); x0, y0 = X(.075), Y(.0857); self.img = img[y0:y0+Y(.372), x0:x0+X(.425)]

    def __call__(self, f, t, s):
        h, w = self.img.shape[:2]; k = min(ramp(s, 217.3, 217.7), 1-ramp(s, 227.3, 227.8)); f[:h, :w] = (self.img*k).astype(np.uint8); return f


class ThoughtCloud:
    """Grant's 3D footage in place of the green."""
    def __init__(self, began): self.g, self.began = Beside(F["grant"], 46.9, 51.7, SIZE), began
    def close(self): self.g.close()

    def __call__(self, f, t, s):
        v = f.astype(np.float32); green = np.clip((v[:, :, 1]-np.maximum(v[:, :, 0], v[:, :, 2]))/255*1.05, 0, 1); green[Y(.5):] = 0
        if green.max() < 0.05: return f
        if not hasattr(self, "t0"): self.t0 = t
        g = self.g.picture(min(47.0+(t-self.t0), 51.6)).astype(np.float32); k = green[..., None]
        v[:, :, 1] -= green*255; return np.clip(v+k*g, 0, 255).astype(np.uint8)


class InsideFrame:
    """The beginning of the next video inside the blue frame."""
    def __init__(self): self.d = Beside(F["determinant"], 0, 9, SIZE)
    def close(self): self.d.close()

    def __call__(self, f, t, s):
        k = ramp(t, 1.2, 1.7)
        if k > 0:
            img = scaled(self.d.picture(max(0, t-2.2)), 0.744); x, y = X(.5005)-img.shape[1]//2, Y(.5482)-img.shape[0]//2
            f[y:y+img.shape[0], x:x+img.shape[1]] = (img*k).astype(np.uint8)
        return f


# 177.25 and 259.65: before that his own dissolves still show the English labels of the scene before.
# --- Picture: start in the new video, source, [(when, second of the source)], options. A shot lasts until the next one starts.
teacher, plane = LOGO+QUOTE, at("02")-0.35
grid, vector = at("09")-0.3, at("10", 295.3)
basis = at("11", 307.4)
P = [
 (0, "logo", [(0, 0), (LOGO, 5.65)], dict(note="logo", fade_out=0.3)),
 (LOGO, "quote", [(LOGO, 0), (LOGO+5.9, 5.9)], dict(note="quote, held to read it", fade_out=0.4)),
 (teacher, "footnote", [(teacher, 0.1), (teacher+7.8, 7.9)], dict(note="teacher")),
 # his plane as it is; its last 3.8 s stand still and wait for the voice
 (plane, "grant", [(plane, 19.0), (plane+15.6, 34.6)], dict(note="matrix times vector")),
 # 10 s more voice than picture: the clip from chapter 4 runs on (î and ĵ are written down) instead of freezing. 10.4-12.4 stand still and are skipped
 (at("04")-0.2, "composition", [(at("04")-0.2, 0), (at("04")+10.2, 10.4), (at("04")+10.2, 12.4), (at("06", 126.6), 21.2)], dict(note="composition, then where i and j land")),
 (at("07")-0.35, "flatland", [(at("07")-0.35, 0.1), (at("07")+1.6, 2.05), (at("07")+1.6, 3.2), (at("07")+4.3, 5.9)], dict(note="out of flatland", cloud=True)),
 (at("08")-0.3, "symbolic", [(at("08")-0.3, 0), (at("08", 170.4), 3.4), (at("08", 170.4), 3.95), (at("08", 173.0), 7.0), (at("08", 173.9), 7.9)], dict(note="input, output")),
 (grid, "grant", [(grid, 60.4), (at("09", 183.6), 63.4), (vector, 78.72)], dict(note="grid is bent", smooth=True)),
 (vector, "grant", [(vector, 78.85), (at("11", 301.6), 82.0), (at("11", 304.6), 84.6), (basis, 88.35)], dict(note="a vector and where it lands", smooth=True, words=True)),
 (basis, "grant", [(basis, 88.35), (basis+0.8, 89.1), (at("13"), 98.2), (at("14"), 101.2), (at("14", 342.2), 104.3), (end("14")+0.4, 108.3)], dict(note="i, j, k are named", smooth=True)),
 (end("14")+0.4, "grant", [(end("14")+0.4, 108.3), (at("16", 361.0), 115.0)], dict(note="only the three vectors", smooth=True)),
 # "if we look at all points of space it gets confusing": his full grid for the length of that sentence
 (at("16", 361.0), "grant", [(at("16", 361.0), 64.4), (end("16")+0.25, 68.9)], dict(note="all points at once", smooth=True)),
 (end("16")+0.25, "grant", [(end("16")+0.25, 115.0), (at("18"), 123.2), (at("18", 619.3), 127.6), (end("18")+0.2, 128.9), (at("20")-0.25, 137.0)], dict(note="columns of the matrix")),
 (at("20")-0.25, "grant", [(at("20")-0.25, 137.45), (at("21")-0.3, 144.65)], dict(note="space turns", smooth=True)),
 (at("21")-0.3, "grant", [(at("21")-0.3, 144.8), (at("21", 647.0), 145.3), (at("21", 650.9), 149.0), (at("22")-0.1, 149.85), (at("23")-0.1, 154.3), (at("24")-0.1, 160.9), (at("25")-0.35, 168.8)],
  dict(note="i, j, k turn, then the matrix", smooth=True)),
 (at("25")-0.35, "matrix_vector", [(at("25")-0.35, 0), (at("25")+3.8, 4.15)], dict(note="matrix times vector, held")),
 (at("26")-0.2, "grant", [(at("26")-0.2, 177.25), (at("26")+1.4, 178.0), (at("26")+4.3, 179.2), (at("26")+7.5, 181.6), (at("27"), 185.1)], dict(note="scale and add", smooth=True)),
 (at("27"), "grant", [(at("27"), 185.1), (at("28")-0.3, 196.7)], dict(note="the same after the transformation", smooth=True)),
 (at("28")-0.3, "matrix_vector", [(at("28")-0.3, 4.1), (at("28")+1.6, 4.2), (at("29")-0.3, 14.0)], dict(note="columns times coordinates")),
 (at("29")-0.3, "two_matrices", [(at("29")-0.3, 0), (at("30")-0.2, 0), (at("30")+6.4, 6.6)], dict(note="two matrices")),
 (at("31")-0.15, "grant", [(at("31")-0.15, 217.25), (at("31")+4.2, 221.2), (at("31")+7.2, 223.9), (at("32", 787.3), 227.85)], dict(note="first one, then the other", smooth=True, corner=True)),
 (at("32", 787.3), "graphics", [(at("32", 787.3), 0), (at("32", 787.3)+1.9, 1.9)], dict(note="graphics, robotics")),
 (at("33")-0.15, "grant", [(at("33")-0.15, 230.9), (at("33")+3.4, 234.45), (at("33")+6.2, 237.25), (at("33", 802.5), 237.3)], dict(note="one turn, waits while it stands still")),
 (at("33", 802.5), "grant", [(at("33", 802.5), 237.4), (at("34")-0.3, 241.8)], dict(note="the same turn in simple steps", smooth=True)),
 (at("34")-0.3, "two_matrices", [(at("34")-0.3, 6.6), (at("34")-0.2, 6.7)], dict(note="numbers, held")),
 (at("35", 849.0), "grant", [(at("35", 849.0), 259.65), (at("35", 854.4), 264.4)], dict(note="two transformations in space")),
 (at("35", 854.4), "two_matrices", [(at("35", 854.4), 6.7), (at("35", 854.5), 6.8)], dict(note="numbers")),
 (at("36")-0.5, "next", [(at("36")-0.5, 0), (at("36")+1.4, 1.9)], dict(note="next video", inside=True, fade_out=1.0)),
]
total = len(voice)/SR
if QUALITY == "plan" or sys.argv[2] == "plan":
    for i, (s, src, pts, o) in enumerate(P):
        e = P[i+1][0] if i+1 < len(P) else total
        sp = " ".join(f"{(b[1]-a[1])/(b[0]-a[0]):.2f}" if b[0]-a[0] > 1e-6 else "skip" for a, b in zip(pts, pts[1:])); hold = e-pts[-1][0]
        print(f"{int(s//60)}:{s%60:04.1f} {e-s:5.1f} s  {src:13s} speed {sp}{f', held {hold:.1f} s' if hold > 0.15 else ''}   {o['note']}")
    print(f"length {int(total//60)}:{total%60:04.1f}; last word ends {end('36'):.1f}")
    sys.exit()

shots = []
for i, (s, src, pts, o) in enumerate(P):
    o = dict(o); e = P[i+1][0] if i+1 < len(P) else total
    draw = (InputOutput(s) if o.pop("words", 0) else SmallProduct() if o.pop("corner", 0) else ThoughtCloud(s) if o.pop("cloud", 0) else InsideFrame() if o.pop("inside", 0) else None)
    shots.append(Shot(src, e-s, [(a-s, b) for a, b in pts], draw=draw, **o))

# --- Sound: voice at the level of the finished chapter 2, its music under the quote and under the ending
n = len(voice); t = np.arange(n)/SR
talk = np.concatenate([voice[int(a*SR):int(b*SR)] for a, b in T.values()]); rms = talk[:len(talk)//4800*4800].reshape(-1, 4800); rms = np.sqrt((rms**2).mean(1))
voice = voice*(10**(-18.5/20)/np.median(rms[rms > rms.max()/30]))
# Single sentences are up to 4 dB louder or softer than the rest: at most 2.5 dB of correction, changing only inside the pauses
loud = {k: 20*np.log10(np.sqrt((voice[int(a*SR):int(b*SR)]**2).mean())) for k, (a, b) in T.items()}; mid = np.median(list(loud.values()))
knots = [(x, float(np.clip(mid-loud[k], -2.5, 2.5))) for k, (a, b) in T.items() for x in (a, b)]
voice = voice*(10**(np.interp(t, *zip(*knots))/20)).astype(np.float32)
over = np.abs(voice) > 0.7; voice[over] = np.sign(voice[over])*(0.7+0.25*np.tanh((np.abs(voice[over])-0.7)/0.25))      # soft ceiling
voice *= np.interp(t, [teacher-0.6, teacher+0.2, total-1.5, total], [0, 1, 1, 0]).astype(np.float32)
music = sound(F["music"], channels=1); m = np.zeros(n, np.float32); a = music[:int((teacher+1)*SR)]; m[:len(a)] += a*np.interp(np.arange(len(a))/SR, [0, 0.3, teacher-1.2, teacher+1], [0, 1, 1, 0]).astype(np.float32)
z = int((end("36")-1.0)*SR); b = music[:n-z]; m[z:z+len(b)] += b*np.interp(np.arange(len(b))/SR, [0, 2, len(b)/SR-3, len(b)/SR], [0, 1, 1, 0]).astype(np.float32)
quiet = np.sqrt((music[:15*SR]**2).mean()); m *= 10**(-31/20)/quiet
render(shots, F, voice+m, sys.argv[2], SIZE, crf=23 if QUALITY == "low" else 17, preset="veryfast" if QUALITY == "low" else "medium")
print(f"length {total:.1f} s")
