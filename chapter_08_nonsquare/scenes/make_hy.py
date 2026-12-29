"""Build footnote2_hy.py from Grant's original chapter 8 file (footnote2_original.py). Under 1 s.

Only the text changes, plus the few layout lines the longer Armenian text needs. Every replacement
must match the expected number of times, otherwise the script stops, so nothing changes silently.

Run: python make_hy.py
"""
from pathlib import Path

HERE = Path(__file__).parent
code = (HERE / "footnote2_original.py").read_text(encoding="utf-8")


def swap(old: str, new: str, count: int = 1) -> None:
    global code
    found = code.count(old)
    if found != count:
        raise SystemExit(f"expected {count} match(es), found {found}: {old!r}")
    code = code.replace(old, new)


# Python 2 needs the coding line. The strings stay plain "..." (UTF-8 bytes), not u"...":
# this version of manim asserts isinstance(text, str) and would refuse unicode strings.
code = "#!/usr/bin/env python2\n# -*- coding: utf-8 -*-\n" + code

# 1. OpeningQuote
swap('"``On this quiz, I asked you to find the determinant of a",',
     '"«Այս ստուգողականում խնդրել էի գտնել",')
swap('"2x3 matrix.",', '"$2 \\\\times 3$ մատրիցի",')
swap('"Some of you, to my great amusement, actually tried to do this.\'\'" ',
     '"որոշիչը։ Ինձ շատ զվարճացրեց, որ ձեզնից ոմանք իսկապես փորձել էին դա անել»։"')
swap('"-(Via mathprofessorquotes.com, no name listed)"',
     '"-(\\\\textenglish{mathprofessorquotes.com}, անունը նշված չէ)"')

# 2. AnotherFootnote, and the scene that is in the video but not in Grant's file
swap('"More footnotes!",', '"Եվս մեկ \\\\\\\\ ծանոթագրությո՜ւն",')
swap("class ColumnsRepresentBasisVectors(Scene):", '''class WhatAboutNonsquareMatrices(TeacherStudentsScene):
    # Not in the original file: rebuilt from the video, 0:27 - 0:32
    def construct(self):
        self.student_says(
            "Իսկ ոչ քառակուսի \\\\\\\\ մատրիցնե՞րը",
            pi_creature_target_mode = "raise_left_hand"
        )
        self.random_blink(1)
        self.play(self.get_students()[0].change_mode, "confused")   # at 0:32
        self.dither()

class ColumnsRepresentBasisVectors(Scene):''')

# 3. Where i / j lands (two scenes)
swap('"Where $\\\\hat{\\\\%smath}$ lands"%char', '"$\\\\hat{\\\\%smath}$-ն գնում է այստեղ"%char')
swap('"Where $\\\\hat\\\\%smath$ lands"%char', '"$\\\\hat\\\\%smath$-ն գնում է այստեղ"%char')
swap('"How to interpret?"', '"Ինչպե՞ս մեկնաբանել"')

# The longer labels touched the edge of the thought cloud
swap("m.scale_to_fit_height(2.5)", "m.scale_to_fit_height(2.2)")

# 4. Symbolic inputs and outputs
swap('"2d input"', '"երկչափ մուտք"', 2)
swap('"3d output"', '"եռաչափ ելք"')
swap('"1d output"', '"միաչափ ելք"')

# 5. Side-by-side panels: only half of the frame is visible in the final cut
swap('self.add_title("Input space")',
     'self.add_title("Մուտքային տարածություն", scale_factor = 0.9) # 1.5 does not fit half a screen')
swap('"Output in 3d"', '"Եռաչափ ելք"')
swap('"3d input"', '"Եռաչափ մուտք"')
swap('"Output in 2d"', '"Երկչափ ելք"')
swap("""            (only showing basis vectors,
            full 3d grid would be a mess)
""", """            (միայն հենքային վեկտորները.
            ողջ ցանցը խառնաշփոթ կլիներ)
""")
swap('"But there is some animation laziness..."', '"Բայց մի քիչ էլ ալարել ենք..."')

# 6. Rows, columns, column space
swap('rows_brace.get_text("3", "rows")', 'rows_brace.get_text("$3$", "տող")')
swap('cols_brace.get_text("2", "columns")', 'cols_brace.get_text("$2$", "սյուն")')
swap('"\\\\text{ matrix}"', '"\\\\text{\\\\textarmenian{ մատրից}}"')
swap('TextMobject("Span", "of columns")', 'TextMobject("Սյուների", "գծային թաղանթ")')
swap("words[0][0].highlight(PINK)", "words[0][1].highlight(PINK) # the word order is reversed in Armenian")
swap("\"``Column space''\"", '"«Սյուների տարածություն»"')

swap("        words.arrange_submobjects(DOWN, buff = 0.1)\n",
     "        for text in words[0], words[2]:\n            text.scale(0.9) # shown in half a screen\n        words.arrange_submobjects(DOWN, buff = 0.1)\n")

# 7. MatrixInTheWild
swap("        side_words.highlight(YELLOW)\n",
     "        side_words.highlight(YELLOW)\n        side_words.scale(0.85) # would touch the edge of the screen\n        side_brace.put_at_tip(side_words)\n")
swap('"3 basis vectors"', '"$3$ հենքային վեկտոր"')
swap("""            2 coordinates for
            each landing spots
""", """            Ամեն մեկի պատկերն
            ունի $2$ կոորդինատ
""")

# 8. 2d to 1d
swap('"2d space"', '"Երկչափ տարածություն"')
swap('"1d space (number line)"', '"Միաչափ տարածություն (թվային ուղիղ)"')
swap("""                "$\\\\hat\\\\%smath$ lands on"%char,
                str(int(vect.get_end()[0]))
""", """                "$\\\\hat\\\\%smath$-ն գնում է"%char,
                "$%d$"%int(vect.get_end()[0]), # math mode: the "1" of the Armenian font looks like an "l"
                "կետը"
""")
swap('"Transformation matrix: "', '"Ձևափոխության մատրիցը՝"')
swap('"Line of dots remains evenly spaced"', '"Հավասարահեռ կետերը մնում են հավասարահեռ"')

# 9. Next video
swap("Next video: Dot products and duality", "\\\\mbox{Հաջորդ տեսանյութը. «Սկալյար արտադրյալ և երկակիություն»}")
swap('("\\\\text{Scale by }", "||\\\\vec{\\\\textbf{v}}||",)',
     '("\\\\text{\\\\textarmenian{Բազմապատկենք }}", "||\\\\vec{\\\\textbf{v}}||", "\\\\text{\\\\textarmenian{-ով}}")')
swap('("\\\\text{Length of}", "\\\\text{ scaled projection}",)',
     '("\\\\text{\\\\textarmenian{Ձգված պրոյեկցիայի}}", "\\\\text{\\\\textarmenian{ երկարությունը}}",)')
swap("length_texs[2][1].highlight(self.w_color)",
     "length_texs[2][0].highlight(self.w_color) # the word order is reversed in Armenian")

(HERE / "footnote2_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print(f"wrote footnote2_hy.py, {code.count('class ')} classes")
