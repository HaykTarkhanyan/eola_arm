"""Fixes that make the manimlib of March 2019 run on a current Ubuntu and write Armenian. Runs on the cloud machine.

python3 patch_2019.py <hy|en> [folder]      hy: LaTeX text is Armenian by default; en: only the fixes

The folder is the one with manimlib/ in it (default /content/m19/manim). Run it once on a fresh copy: every replacement must match the
expected number of times, otherwise it stops.
"""
import sys
from pathlib import Path

if len(sys.argv) < 2 or sys.argv[1] not in ("hy", "en"):
    raise SystemExit(__doc__)
language = sys.argv[1]
LIB = Path(sys.argv[2] if len(sys.argv) > 2 else "/content/m19/manim") / "manimlib"


def replace(name, old, new, count=1):
    path = LIB / name
    text = path.read_text(encoding="utf-8")
    if text.count(old) != count:
        raise SystemExit(f"PATCH FAILED: {name} has {text.count(old)} matches, expected {count}, for {old!r}")
    path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")


# Every scene run gets its own LaTeX folder: two workers writing the same formula into one folder can read half a file
replace("constants.py", 'TEX_DIR = os.path.join(FILE_DIR, "Tex")', 'TEX_DIR = os.path.join(FILE_DIR, os.environ.get("EOLA_TEX", "Tex"))')

# Full quality at the frame rate of his video. run_2019.py sets EOLA_FPS from chapter.json
replace("constants.py", '    "pixel_width": 2560,\n    "frame_rate": 60,', '    "pixel_width": 2560,\n    "frame_rate": int(os.environ.get("EOLA_FPS") or 60),')

# The gap between objects can be set per scene ("spacing" in chapter.json), as in the other chapters
replace("constants.py", "DEFAULT_MOBJECT_TO_MOBJECT_BUFFER = MED_SMALL_BUFF",
        'DEFAULT_MOBJECT_TO_MOBJECT_BUFFER = float(os.environ.get("EOLA_SPACING") or MED_SMALL_BUFF)')

# The library asks for an Nvidia encoder first and for x264 later in the same command. A Colab CPU machine has only x264
replace("scene/scene_file_writer.py", "            '-c:v', 'h264_nvenc',\n", "")

# A failed encoder, LaTeX converter or scene must fail the run. The library prints the error and ends with exit code 0
replace("scene/scene_file_writer.py", "        self.writing_process.wait()\n",
        '        if self.writing_process.wait() != 0:\n            raise Exception("ffmpeg failed")\n')
replace("scene/scene_file_writer.py", "        combine_process.wait()\n",
        '        if combine_process.wait() != 0:\n            raise Exception("ffmpeg failed to join the parts")\n')
replace("utils/tex_file_writing.py", '        os.system(" ".join(commands))\n    return result',
        '        if os.system(" ".join(commands)) != 0:\n            raise Exception("dvisvgm failed: " + dvi_file)\n    return result')
replace("extract_scene.py", '            traceback.print_exc()\n            print("\\n\\n")\n', '            traceback.print_exc()\n            sys.exit(1)\n')

# Scene.play passes run_time and other settings on, but the version for scenes with Pi creatures did not take them:
# "unexpected keyword argument" in every student_says(...). Grant fixed it later in the same way
replace("for_3b1b_videos/pi_creature_scene.py", """    def compile_play_args_to_animation_list(self, *args):
""", """    def compile_play_args_to_animation_list(self, *args, **kwargs):
""")
replace("for_3b1b_videos/pi_creature_scene.py", "        animations = Scene.compile_play_args_to_animation_list(self, *args)\n",
        "        animations = Scene.compile_play_args_to_animation_list(self, *args, **kwargs)\n")

# Looking for a part of a text by its letters crashed when the text has a background rectangle, which is a part without letters
replace("mobject/svg/tex_mobject.py", "for m in self.submobjects if test(tex, m.get_tex_string())", "for m in self.submobjects if isinstance(m, SingleStringTexMobject) and test(tex, m.get_tex_string())")

# A label that is coloured after it got its dark background must not colour the background too. The scenes of April 2018 rely on that
replace("mobject/shape_matchers.py", "    def get_fill_color(self):\n        return Color(self.color)\n", """    def set_fill(self, color=None, opacity=None, family=True):
        return SurroundingRectangle.set_fill(self, None if color is None else BLACK, opacity, family)

    def get_fill_color(self):
        return Color(self.color)
""")

# The physics package makes \det read its brackets, so LaTeX stops at the lone "\det(" that scenes use to colour the parts
replace("tex_template.tex", "\\usepackage{physics}\n", "\\let\\plaindet\\det\n\\usepackage{physics}\n\\let\\det\\plaindet\n")

if language == "hy":
    # OT1 comes last, so it stays the default: Latin letters and formulas look the same as in his video
    replace("tex_template.tex", "\\usepackage[english]{babel}\n",
            "\\usepackage[english]{babel}\n\\usepackage[utf8]{inputenc}\n\\usepackage[OT6,OT1]{fontenc}\n")
    replace("tex_template.tex", "\\linespread{1}\n",
            "\\linespread{1}\n"
            "\\newcommand{\\armenian}{\\fontencoding{OT6}\\fontfamily{cmr}\\selectfont}\n\\DeclareTextFontCommand{\\textarmenian}{\\armenian}\n"
            "\\newcommand{\\english}{\\fontencoding{OT1}\\fontfamily{cmr}\\selectfont}\n\\DeclareTextFontCommand{\\textenglish}{\\english}\n"
            # a bold vector name in a formula ($\vec{\textbf{v}}$) inside an Armenian text would come out as the Armenian letter in the same slot
            "\\let\\textbfwords\\textbf\n\\renewcommand{\\textbf}[1]{\\ifmmode\\textbfwords{\\english #1}\\else\\textbfwords{#1}\\fi}\n")
    # One template serves texts and formulas. Only texts start in the Armenian font; inside a formula write \text{\textarmenian{...}}
    replace("constants.py", '        "\\\\begin{align*}\\n" + TEX_TEXT_TO_REPLACE + "\\n\\\\end{align*}",\n    )\n',
            '        "\\\\begin{align*}\\n" + TEX_TEXT_TO_REPLACE + "\\n\\\\end{align*}",\n    )\n'
            '    TEMPLATE_TEXT_FILE_BODY = TEMPLATE_TEXT_FILE_BODY.replace(\n        TEX_TEXT_TO_REPLACE, "\\\\armenian\\n" + TEX_TEXT_TO_REPLACE\n    )\n')
    # "det" next to a matrix is notation and stays Latin
    replace("mobject/matrix.py", 'det = TextMobject("det")', 'det = TextMobject("\\\\textenglish{det}")')
print("PATCH OK")
