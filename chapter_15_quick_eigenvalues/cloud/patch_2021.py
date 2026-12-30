"""Fixes that make Grant's library of May 2021 (ManimGL) run without a screen and write Armenian. Under 1 s, on the cloud machine.

python3 patch_2021.py <hy|en> [folder]      hy: LaTeX text is Armenian by default; en: only the fixes
The folder holds manim/ and videos/ as setup_2021.sh unpacks them (default /content/m21). Run it once on fresh copies: a second run stops,
because the places it looks for are gone.
"""
import sys
from pathlib import Path

if len(sys.argv) < 2 or sys.argv[1] not in ("hy", "en"):
    raise SystemExit(__doc__)
language = sys.argv[1]
ROOT = Path(sys.argv[2] if len(sys.argv) > 2 else "/content/m21")
LIB = ROOT / "manim" / "manimlib"


def replace(name, old, new, count=1):
    path = LIB / name
    text = path.read_text(encoding="utf-8")
    if text.count(old) != count:
        raise SystemExit(f"PATCH FAILED: {name} has {text.count(old)} matches, expected {count}, for {old!r}")
    path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")


# 1. No screen. The preview window needs pyglet and a display already when the library is imported
replace("__init__.py", "from manimlib.window import *\n", "")
replace("mobject/interactive.py", "from pyglet.window import key as PygletWindowKeys\n", "PygletWindowKeys = None   # only used by the preview window\n")
replace("config.py", "from screeninfo import get_monitors\n", "")
replace("config.py", """    monitors = get_monitors()
    mon_index = custom_config["window_monitor"]
    monitor = monitors[min(mon_index, len(monitors) - 1)]
    window_width = monitor.width
""", "    window_width = 1920\n")

# 2. The picture is drawn through EGL, which needs no display: on the graphics card if there is one, else on the processor.
# PyOpenGL copied the finished picture between two buffers; moderngl can do that too, so there is one library less to get to work with EGL
replace("camera/camera.py", "import OpenGL.GL as gl\n", "")
replace("camera/camera.py", "moderngl.create_standalone_context()",
        'moderngl.create_standalone_context(require=330, backend="egl", libgl="libGL.so.1", libegl="libEGL.so.1")')
replace("camera/camera.py", """        pw, ph = (self.pixel_width, self.pixel_height)
        gl.glBindFramebuffer(gl.GL_READ_FRAMEBUFFER, self.fbo_msaa.glo)
        gl.glBindFramebuffer(gl.GL_DRAW_FRAMEBUFFER, self.fbo.glo)
        gl.glBlitFramebuffer(0, 0, pw, ph, 0, 0, pw, ph, gl.GL_COLOR_BUFFER_BIT, gl.GL_LINEAR)
""", "        self.ctx.copy_framebuffer(self.fbo, self.fbo_msaa)\n")

# 3. A scene that only shows a still picture (RecapWrapper) becomes a 2 s clip: without a frame there would be no film at all
replace("scene/scene.py", """        except EndSceneEarlyException:
            pass
        self.tear_down()
""", """        except EndSceneEarlyException:
            pass
        if self.num_plays == 0:
            self.wait(2)
        self.tear_down()
""")

# 4. Fail loudly: the encoder, dvisvgm and letters that a font does not have were ignored
replace("scene/scene_file_writer.py", """        self.writing_process.wait()
        self.writing_process.terminate()
""", """        if self.writing_process.wait() != 0:
            raise Exception("ffmpeg failed")
""")
replace("utils/tex_file_writing.py", """    svg_file = dvi_to_svg(tex_to_dvi(tex_file))
""", """    svg_file = dvi_to_svg(tex_to_dvi(tex_file))
    with open(tex_file.replace(".tex", ".log"), encoding="utf-8", errors="replace") as log:
        missing = [line.strip() for line in log if line.startswith("Missing character")]
    if missing or not os.path.exists(svg_file):
        if os.path.exists(svg_file):
            os.remove(svg_file)
        raise Exception(f"LaTeX: {missing or 'dvisvgm wrote no file'} in {tex_file}")
""")

# 5. Armenian. LaTeX text (TexText) uses the fonts of ArmTeX, like the other chapters. Inside a formula (Tex) write \text{\textarmenian{...}}
if language == "hy":
    replace("tex_templates/tex_template.tex", "\\usepackage[T1]{fontenc}\n", "\\usepackage[OT6,T1]{fontenc}\n")
    replace("tex_templates/tex_template.tex", "\\linespread{1}\n", """\\linespread{1}
\\newcommand{\\armenian}{\\fontencoding{OT6}\\fontfamily{cmr}\\selectfont}
\\DeclareTextFontCommand{\\textarmenian}{\\armenian}
\\newcommand{\\english}{\\fontencoding{T1}\\fontfamily{cmr}\\selectfont}
\\DeclareTextFontCommand{\\textenglish}{\\english}
% a bold vector name in a formula inside an Armenian text would come out as the Armenian letter in the same slot
\\let\\textbfwords\\textbf
\\renewcommand{\\textbf}[1]{\\ifmmode\\textbfwords{\\english #1}\\else\\textbfwords{#1}\\fi}
""")
    replace("mobject/svg/tex_mobject.py", """            new_tex = "\\\\begin{align*}\\n" + new_tex + "\\n\\\\end{align*}"
""", """            new_tex = "\\\\begin{align*}\\n" + new_tex + "\\n\\\\end{align*}"
        else:
            new_tex = "\\\\armenian\\n" + new_tex
""")
    # Text() goes through Pango with the font CMU Serif, which has no Armenian letters: Pango would quietly take them from another font
    replace("mobject/svg/text_mobject.py", """        self.full2short(config)
        digest_config(self, config)
""", """        if re.search("[\\u0531-\\u0587]", text):
            raise Exception(f"Armenian in Text(): use TexText() for {text!r}")
        self.full2short(config)
        digest_config(self, config)
""")
print("PATCH OK")
