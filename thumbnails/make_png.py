"""YouTube thumbnails: 1920x1080 PNG from the last frame of each rendered scene. ~20 s for all.

python -X utf8 thumbnails/make_png.py [number ...]          needs pillow and numpy; run it after `render_on_colab.py thumbnails hy full`
Three titles go over a frame of Grant's own video, because those pictures are 3D scenes made with another program.
YouTube takes at most 2 MB per picture; a bigger one is reported and gives exit code 1.
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
W, H = 1920, 1080
# number: (chapter folder, second in Grant's video, size, moved right, moved down)
BEHIND = {"05": ("chapter_05_three_dimensional", 263.5, 1.0, 0, 0), "10": ("chapter_11_cross_products_2", 189.0, 1.0, 0, 90), "11": ("chapter_11_cross_products_2", 672.0, 1.3, -40, 230)}


def frame(path, *where):
    raw = subprocess.run(["ffmpeg", "-v", "error", *where, "-i", str(path), "-frames:v", "1", "-vf", f"scale={W}:{H}", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    if len(raw) != W*H*3:
        raise SystemExit(f"no frame from {path}")
    return Image.frombytes("RGB", (W, H), raw)


def over(title, chapter, second, size, right, down):
    """White title over a video frame, with the picture darkened around the letters so they stay readable."""
    picture = frame(HERE.parent/chapter/"original/original.mp4", "-ss", str(second))
    w, h = round(W*size), round(H*size)
    canvas = Image.new("RGB", (W, H)); canvas.paste(picture.resize((w, h), Image.LANCZOS), ((W-w)//2+right, (H-h)//2+down))
    letters = title.convert("L")
    soft = letters.resize((W//4, H//4), Image.BOX).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR)
    dark = np.asarray(soft, np.float32)[..., None]/255*0.8
    m = np.asarray(letters, np.float32)[..., None]/255
    return Image.fromarray((np.asarray(canvas, np.float32)*(1-dark)*(1-m)+255*m).round().clip(0, 255).astype(np.uint8))


def make(movie):
    n = movie.stem[5:]; picture = frame(movie, "-sseof", "-0.2")
    if n in BEHIND:
        picture = over(picture, *BEHIND[n])
    target = HERE/f"png/thumbnail_{n}.png"; picture.save(target); mb = target.stat().st_size/1e6
    return f"{target.name}  {mb:.2f} MB" + ("   OVER YOUTUBE'S LIMIT OF 2 MB" if mb > 2 else "")


if __name__ == "__main__":
    (HERE/"png").mkdir(exist_ok=True)
    movies = [m for m in sorted((HERE/"renders/hy_full").glob("Thumb*.mp4")) if not sys.argv[1:] or m.stem[5:] in sys.argv[1:]]
    with ThreadPoolExecutor(3) as pool:
        lines = list(pool.map(make, movies))
    print("\n".join(lines))
    sys.exit(any("OVER" in line for line in lines))
