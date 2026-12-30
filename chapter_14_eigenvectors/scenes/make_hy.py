"""Build chapter10_hy.py from Grant's file. All wording lives here, so a changed translation is one line. Under 1 s.

Every swap must match the expected number of times, otherwise the script stops: a change can't get lost silently.
Run: python -I -X utf8 make_hy.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "chapter10_original.py").read_text(encoding="utf-8")


def swap(old, new, count=1):
    global code
    found = code.count(old)
    if found != count:
        raise SystemExit(f"expected {count} match(es), found {found}: {old!r}")
    code = code.replace(old, new)


def text(old, new):
    """A text in three quotes, whatever its line breaks and spaces are."""
    global code
    pattern = r'"""\s*' + r"\s+".join(re.escape(w) for w in old.split()) + r'\s*"""'
    code, found = re.subn(pattern, lambda m: '"' + new + '"', code)
    if found != 1:
        raise SystemExit(f"expected 1 match, found {found}: {old!r}")


# Python 2 needs the coding line. Armenian strings stay plain "...", not u"...": this manim refuses unicode strings.
code = "#!/usr/bin/env python2\n# -*- coding: utf-8 -*-\n" + code

# A copy from chapter5.py, with "det" in Latin letters: the import would write it in Armenian ones
swap("from eola.chapter9 import get_small_bubble\n", r'''from eola.chapter9 import get_small_bubble

def get_det_text(matrix, determinant = None, background_rect = True):
    parens = TexMobject(["(", ")"])
    parens.scale(2)
    parens.stretch_to_fit_height(matrix.get_height())
    l_paren, r_paren = parens.split()
    l_paren.next_to(matrix, LEFT, buff = 0.1)
    r_paren.next_to(matrix, RIGHT, buff = 0.1)
    det = TextMobject("\\textenglish{det}").next_to(l_paren, LEFT, buff = 0.1)
    if background_rect:
        det.add_background_rectangle()
    det_text = VMobject(det, l_paren, r_paren)
    if determinant is not None:
        eq = TexMobject("=")
        eq.next_to(r_paren, RIGHT, buff = 0.1)
        result = TexMobject(str(determinant))
        result.next_to(eq, RIGHT, buff = 0.2)
        det_text.add(eq, result)
    return det_text
''')

# Opening quote, with fixed line breaks. No separator, so that no space comes before the commas
swap(r'''"``Last time, I asked: `What does",
            "mathematics", 
            """ mean to you?', and some people answered: `The 
            manipulation of numbers, the manipulation of structures.' 
            And if I had asked what""",
            "music",
            """means to you, would you have answered: `The 
            manipulation of notes?' '' """, ''', r'''"«Անցյալ անգամ հարցրի՝ ի՞նչ է ձեզ համար ",
            "մաթեմատիկան",
            ", \\\\ և ոմանք պատասխանեցին՝ գործողություններ թվերի հետ, \\\\ գործողություններ կառուցվածքների հետ։ Իսկ եթե \\\\ հարցնեի, թե ինչ է ձեզ համար ",
            "երաժշտությունը",
            ", \\\\ կպատասխանեի՞ք՝ գործողություններ նոտաների հետ»։",
            arg_separator = "",''')
swap('highlight_by_tex("mathematics", BLUE)', 'highlight_by_tex("մաթեմատիկան", BLUE)')
swap('highlight_by_tex("music", BLUE)', 'highlight_by_tex("երաժշտությունը", BLUE)')
swap('"-Serge Lang"', '"-Սերժ Լանգ"')

# Introduction
swap('"Eigenvectors and Eigenvalues"', '"Սեփական վեկտորներ և սեփական արժեքներ"')
swap('"Why are we doing this?"', '"Ինչո՞ւ ենք սա անում"')
swap('"What does this actually mean?"', '"Իրականում սա ի՞նչ է նշանակում"')
swap(r'"Eigen-things aren\'t \\\\ actually so bad"'.replace("\\'", "'"), r'"«Սեփական» բաներն իրականում \\\\ այնքան էլ բարդ չեն"')
swap('"Many prerequisites"', '"Նախապես շատ բան է պետք իմանալ"')
swap('"Linear transformations"', '"Գծային ձևափոխություններ"')
swap('"Determinants"', '"Որոշիչներ"')
swap('"Linear systems"', '"Գծային համակարգեր"')
swap('"Change of basis"', '"Հենքի փոփոխություն"')

# The span. "The vector leaves its span": the last part is also shown alone, so it can't stand in another case
swap(r'"\\centering Vector gets knocked", "\\\\ off", "Span"', r'"\\centering Վեկտորը լքում է", "իր \\\\", "գծային թաղանթը"')
swap("        all_words.shift(\n", "        all_words.scale(0.9)      # would touch the matrix\n        all_words.shift(\n")
swap(r'"Vector remains on", "\\\\its own span"', r'"Վեկտորը մնում է", "\\\\իր գծային թաղանթի վրա"')
swap('"Stretch by 2"', '"Ձգվում է $2$ անգամ"')
swap('"Stretched by 3"', '"Ձգվում են $3$ անգամ"')
swap('"Stretched by 2"', '"Ձգվում են $2$ անգամ"')
swap('TextMobject("Eigenvectors")', 'TextMobject("Սեփական վեկտորներ")', 2)
# The code took the number from the end of "Stretched by 3". The texts along the lines are smaller, or they leave the picture
swap('''"with eigenvalue ",
                "%s"%words.get_tex_string()[-1]''', '''"$%d$"%(3 if words is x_words else 2),
                "սեփական արժեքով"''')
swap("            words.add_background_rectangle()\n            words.next_to(x_vectors, DOWN)\n",
     "            words.add_background_rectangle()\n            words.scale(0.85)\n            words.next_to(x_vectors, DOWN)\n")
swap("            eigen_val_words.add_background_rectangle()\n", "            eigen_val_words.add_background_rectangle()\n            eigen_val_words.scale(0.85)\n")
text("Knocked off its own span", r"Լքում է իր \\\\ գծային թաղանթը")
swap('"Can eigenvalues be negative?"', r'"Սեփական արժեքները \\\\ կարո՞ղ են բացասական լինել"')
swap('"But of course!"', '"Իհա՛րկե"')
swap(r'"Eigenvector with \\\\ eigenvalue $-\\frac{1}{2}$"', r'"Սեփական վեկտոր՝ \\\\ $-\\frac{1}{2}$ սեփական արժեքով"')

# Three dimensions
swap('"3D Rotation"', '"Եռաչափ պտույտ"')
swap('TextMobject("Eigenvector")', 'TextMobject("Սեփական վեկտոր")', 3)
swap('"Axis of rotation"', '"Պտտման առանցք"')
swap('"Eigenvalue = $1$"', '"Սեփական արժեքը $= 1$"')
swap(r'''"Rotate", "$30^\\circ$", "around", 
            "$%s$"%matrix_to_tex_string([2, 3, 1])''', r'''"Պտտել", "$30^\\circ$-ով",
            "$%s$"%matrix_to_tex_string([2, 3, 1]), "վեկտորի շուրջ"''')
swap("axis_and_rotation[-1].highlight(MAROON_B)", "axis_and_rotation[2].highlight(MAROON_B) # the word order is reversed in Armenian")
text("This is a common pattern in linear algebra.", r"Գծային հանրահաշվում \\\\ սա հաճախ է հանդիպում")
text("This gives too much weight to our coordinate system", r"Սա չափազանց կախված է \\\\ մեր կոորդինատային համակարգից")

# The computation in symbols
swap(r'''"I won't cover the full\\\\",
            "details of computation..."''', r'''"Հաշվարկի բոլոր մանրամասներին \\\\",
            "չենք անդրադառնա..."''')
swap(r'''"...but I'll hit the \\\\",
            "important parts"''', r'''"...բայց կանդրադառնանք \\\\",
            "ամենակարևորին"''')
swap(r'"Transformation \\\\ matrix"', r'"Ձևափոխության \\\\ մատրից"')
swap('TextMobject("Eigenvalue")', 'TextMobject("Սեփական արժեք")')
swap('"Matrix-vector multiplication"', '"Մատրիցով բազմապատկում"')
swap('"Scalar multiplication"', '"Սկալյարով բազմապատկում"')
swap(r'''"Solve for \\\\",
            "$\\lambda$", "and", "$\\vec{\\textbf{v}}$"''', r'''"Գտնենք \\\\ ",
            "$\\lambda$", "-ն և ", "$\\vec{\\textbf{v}}$", "-ն",
            arg_separator = ""''')
swap(r'"Fix different", "\\\\ multiplication", "types"', r'"Նախ բերենք", "\\\\ նույն տեսակի", "\\\\ բազմապատկման"')
swap('''            TextMobject("Scaling by "), lamb_copy
        )
        scaling_by.arrange_submobjects()''', '''            TextMobject("Ձգում"), lamb_copy, TextMobject("անգամ")
        )
        scaling_by.arrange_submobjects(buff = 0.2)''')
swap('"Matrix multiplication by"', '"Բազմապատկում մատրիցով՝"')
swap(r'"This matrix looks \\\\ something like"', r'"Այս մատրիցն ունի \\\\ մոտավորապես այս տեսքը"')
swap('"We want a nonzero solution for"', '"Փնտրում ենք ոչ զրոյական"')      # the vector v follows
swap('"We need"', '"Պետք է, որ"')
swap(r'"\\text{Squishification} \\Rightarrow"', r'"\\text{\\textarmenian{Սեղմում}} \\Rightarrow"')
swap('bubble.write("Wait...why?")', r'bubble.write("Սպասեք... \\\\ ինչո՞ւ")')

# The example again
swap('"Seeking eigenvalue"', '"Փնտրվող սեփական արժեքը՝"')
swap('"Equals 0, so ", "ignore"', '"Զրո է,", "անտեսենք"', 2)
swap(r'"Quadratic polynomial in ", "$\\lambda$"', r'"Քառակուսային բազմանդամ", "$\\lambda$-ից"', 2)
swap(r'brace_text.target.highlight_by_tex("$\\lambda$", MAROON_B)', r'brace_text.target.highlight_by_tex("$\\lambda$-ից", MAROON_B)', 2)
swap(r'"\\text{ or }"', r'"\\text{\\textarmenian{ կամ }}"', 2)
swap('"Unaltered matrix"', '"Սկզբնական մատրիցը"')

# Special cases
text(r"There could be \\emph{no} eigenvectors", r"Սեփական վեկտորներ \\\\ կարող են և չլինել")
text("""Interestingly, though, the fact that multiplication by i in the complex plane looks like a 90 degree rotation is
    related to the fact that i is an eigenvalue of this transformation of 2d real vectors. The specifics of this
    are a little beyond what I want to talk about today, but note that that eigenvalues which are complex numbers
    generally correspond to some kind of rotation in the transformation.""",
     r"Հետաքրքիր է, սակայն, որ կոմպլեքս հարթության մեջ \\\\ $i$-ով բազմապատկումը նույնպես $90^\\circ$-ով պտույտ է։ "
     r"\\\\ Սա կապված է այն փաստի հետ, որ $i$-ն երկչափ իրական \\\\ վեկտորների այս ձևափոխության սեփական արժեք է։ "
     r"\\\\ Մանրամասներն այսօրվա թեմայից մի փոքր դուրս են, \\\\ բայց նկատեք, որ կոմպլեքս սեփական արժեքները "
     r"\\\\ սովորաբար համապատասխանում են որևէ պտույտի։")
swap('TextMobject("with eigenvalue", "1")', 'TextMobject("$1$", "սեփական արժեքով")')
swap('word.highlight_by_tex("1", MAROON_B)', 'word.highlight_by_tex("$1$", MAROON_B)')
text("A single eigenvalue can have more that a line full of eigenvectors", r"Մեկ սեփական արժեքի \\\\ վեկտորները կարող են \\\\ մեկ ուղղով չսահմանափակվել")
swap('"Scale everything by 2"', r'"Ամեն ինչ ձգվում է \\\\ $2$ անգամ"')

# His code picks random colours. These are the ones in his video
swap("""for coords in [2, 1], [-2.5, -1], [1, -1]:
            self.add_vector(coords, color = random_color())""", """for coords, color in ([2, 1], RED), ([-2.5, -1], MAROON_E), ([1, -1], YELLOW_B):
            self.add_vector(coords, color = color)""")

# Eigenbasis
swap("""\"Finish with ``eigenbasis.''\"""", '"Վերջում՝ «սեփական հենքը»"')
text("Make sure you've watched the last video", r"Համոզվեք, որ նայել եք \\\\ նախորդ տեսանյութը")
swap(r'''"What if both basis vectors \\\\",
            "are eigenvectors?"''', r'''"Իսկ եթե հենքի երկու \\\\",
            "վեկտորն էլ սեփակա՞ն են"''')
swap("        words.to_corner(UP+RIGHT)\n\n        self.play(Write(words))\n        self.add_foreground_mobject(words)\n",
     "        words.scale(0.85)\n        words.to_corner(UP+RIGHT)\n\n        self.play(Write(words))\n        self.add_foreground_mobject(words)\n")
swap("""\"``Diagonal matrix''\"""", '"«Անկյունագծային մատրից»"')
# His code picks random numbers. These are the ones in his video
swap("numerical_matrix[x, x] = random.randint(-9, 9)", "numerical_matrix[x, x] = [-5, -2, -4, 4][x]")
swap('get_text("100", "times")', 'get_text("$100$", "անգամ")')
text("Sure, but what are the odds of that happening?", r"Լավ, բայց որքա՞ն է \\\\ դրա հավանականությունը")
swap('"Last chapter: Change of basis"', '"Նախորդ մասը. «Հենքի փոփոխություն»"')
swap('"Eigenvectors span space"', r'"Սեփական վեկտորների \\\\ գծային թաղանթը ողջ \\\\ տարածությունն է"')
swap('"Use eigenvectors as basis"', r'"Սեփական վեկտորները \\\\ վերցնենք որպես հենք"')
swap('"Change of basis matrix"', '"Հենքի փոփոխության մատրից"')
swap("""\"``Eigenbasis''\"""", '"«Սեփական հենք»"')
swap('"Compute"', '"Հաշվեք"')
text("Not all matrices can become diagonal", r"Ոչ բոլոր մատրիցներն են \\\\ բերվում անկյունագծային տեսքի")

# The exercise at the end of the video (16:28) is not in his file: rebuilt from the picture
code = code.rstrip() + r'''

class EigenbasisPuzzle(Scene):
    def construct(self):
        texts = [TextMobject(words, alignment = "") for words in [
            "Վերցրեք հետևյալ մատրիցը՝",
            "Ձեռքով հաշվեք դրա առաջին մի քանի աստիճանները՝ \\\\ $A^2$, $A^3$ և այլն։ Ի՞նչ օրինաչափություն եք նկատում։ \\\\ Կարո՞ղ եք բացատրել, թե ինչից է այն առաջանում։ \\\\ Գուցե հետաքրքրվեք՝ կա՞ արդյոք այս մատրիցի \\\\ կամայական $A^n$ աստիճանը հաշվելու արագ եղանակ։",
            "Այս մատրիցի երկու սեփական վեկտորներն են՝",
            "Փորձեք գտնել $A^n$-ը հաշվելու եղանակ. նախ անցեք \\\\ սեփական հենքի, այդ հենքում հաշվեք $A^n$-ի նոր տեսքը, \\\\ ապա վերադարձեք մեր ստանդարտ հենքին։ \\\\ Ի՞նչ է ձեզ հուշում ստացված բանաձևը։",
        ]]
        matrix = TexMobject("A = " + matrix_to_tex_string([[0, 1], [1, 1]]))
        vectors = VGroup(
            TexMobject("\\vec{\\textbf{v}}_1 = " + matrix_to_tex_string(["2", "1 + \\sqrt{5}"])),
            TexMobject("\\vec{\\textbf{v}}_2 = " + matrix_to_tex_string(["2", "1 - \\sqrt{5}"])),
        )
        vectors.arrange_submobjects(RIGHT, buff = 2*LARGE_BUFF)
        everything = VGroup(texts[0], matrix, texts[1], texts[2], vectors, texts[3])
        everything.arrange_submobjects(DOWN, buff = 0.4, aligned_edge = LEFT)
        for formula in matrix, vectors:
            formula.highlight(YELLOW)
            formula.shift((everything.get_center()[0] - formula.get_center()[0])*RIGHT)
        everything.scale_to_fit_height(2*SPACE_HEIGHT - 1)
        everything.center()

        self.play(FadeIn(everything))
        self.dither(3)
'''

# Room for the longer words, seen in the draft of 2026-12-30
swap('brace.get_text("Հենքի փոփոխության մատրից")', 'brace.get_text("Հենքի փոփոխության \\\\\\\\ մատրից")')
swap('        words = TextMobject("Սեփական վեկտոր՝ \\\\\\\\ $-\\\\frac{1}{2}$ սեփական արժեքով")\n', '        words = TextMobject("Սեփական վեկտոր՝ \\\\\\\\ $-\\\\frac{1}{2}$ սեփական արժեքով")\n        words.scale(0.85)\n')
swap("        words = VGroup(seeking_eigenvalue, lamb)\n        words.arrange_submobjects()\n", "        words = VGroup(seeking_eigenvalue, lamb)\n        words.arrange_submobjects()\n        words.scale(0.8)\n")
swap("        for text in all_words:\n", "        all_words.shift(0.45*RIGHT)\n        for text in all_words:\n")

(HERE / "chapter10_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote chapter10_hy.py")
