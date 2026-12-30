"""Build chapter8p2_hy.py from Grant's file. All wording lives here, so a changed translation is one line. Under 1 s.

Every swap must match the expected number of times, otherwise the script stops: a change can't get lost silently.
Run: python -I -X utf8 make_hy.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "chapter8p2_original.py").read_text(encoding="utf-8")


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

# Two things come from his other files with English inside: "det" (chapter5.py) and the determinant trick (chapter8.py). Copies stand here,
# after the imports, so the scenes below use them
trick = (HERE / "determinant_trick_original.py").read_text(encoding="utf-8")
for old, new in [("\"$^*$ See ``Note on conventions'' in description\"", '"$^*$ Տե՛ս «Նշանակումների մասին» \\\\\\\\ բաժինը նկարագրության մեջ"'), ('"Some number"', '"Ինչ-որ թիվ"')]:
    if trick.count(old) != 1:
        raise SystemExit(f"not found once: {old!r}")
    trick = trick.replace(old, new)
swap("from eola.chapter8 import *\n", """from eola.chapter8 import *

def get_det_text(matrix, determinant = None, background_rect = True):
    parens = TexMobject(["(", ")"])
    parens.scale(2)
    parens.stretch_to_fit_height(matrix.get_height())
    l_paren, r_paren = parens.split()
    l_paren.next_to(matrix, LEFT, buff = 0.1)
    r_paren.next_to(matrix, RIGHT, buff = 0.1)
    det = TextMobject("\\\\textenglish{det}").next_to(l_paren, LEFT, buff = 0.1)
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

""" + trick)

# Opening quote
swap("""            "From [Grothendieck], I have also learned not",
            "to take glory in the ", 
            "difficulty of a proof:", 
            "difficulty means we have not understood.",
            "The idea is to be able to ",
            "paint a landscape",
            "in which the proof is obvious.",""", """            "[Գրոտենդիկից] սովորեցի նաև չպարծենալ",
            "ապացույցի բարդությամբ.",
            "բարդությունը նշանակում է, որ դեռ չենք հասկացել։",
            "Միտքն այն է, որ կարողանանք",
            "նկարել մի բնապատկեր,",
            "որում ապացույցն ակնհայտ է։",""")
swap('highlight_by_tex("difficulty of a proof:", RED)', 'highlight_by_tex("ապացույցի բարդությամբ.", RED)')
swap('highlight_by_tex("paint a landscape", GREEN)', 'highlight_by_tex("նկարել մի բնապատկեր,", GREEN)')
swap('"-Pierre Deligne"', '"-Պիեռ Դելինյ"')

swap('brace.get_text("Vector")', 'brace.get_text("Վեկտոր")')
swap('"Numerical formula"', '"Թվային բանաձև"')
text("Facts you could (painfully) verify computationally", r"Փաստեր, որոնք կարելի է \\\\ (տանջվելով) ստուգել հաշվարկով")
swap(r'"But we can do \\\\ better than that"', r'"Բայց կարող ենք \\\\ ավելի լավ բան անել"')
swap('"Prerequisites"', '"Ինչ է պետք նախապես իմանալ"')
# His numbers were 5 and 7. On the channel, and in our series, the determinant is part 6 and the dot product part 9
text("\\\\centering Chapter 5 Determinants", r"\\centering Մաս $6$ \\\\ Որոշիչ")
text("\\\\centering Chapter 7: Dot products and duality", r"\\centering Մաս $9$ \\\\ Սկալյար արտադրյալ \\\\ և երկակիություն")
swap('"Quick", "duality", "review"', '"Արագ հիշենք \\\\\\\\", "երկակիությունը"')
swap('"Dot product"', '"Սկալյար արտադրյալ"')
swap('"Transform"', '"Ձևափոխություն"')
swap('"In the mathematical wild"', '"Մաթեմատիկայի վայրի բնության մեջ"')
text("\\\\centering Some linear transformation to the number line", r"\\centering Ինչ-որ գծային \\\\ ձևափոխություն \\\\ դեպի թվային ուղիղ")
swap('"Dual vector"', '"Երկակի վեկտոր"')

# The plan. The code moves parts 1 and 2 of the first step, "linear" and "transformation"
swap('"The plan"', '"Պլանը"')
swap("""                "1. Define a 3d-to-1d", "linear \\\\\\\\", "transformation",
                "in terms of", v_text, "and", w_text""", """                "$1$. Սահմանել եռաչափից միաչափ", "գծային \\\\\\\\", "ձևափոխություն",
                v_text, "և", w_text, "վեկտորների միջոցով\"""")
swap('"2. Find its", "dual vector"', '"$2$. Գտնել դրա", "երկակի վեկտորը"')
swap('"3. Show that this dual is", cross_text', '"$3$. Ցույց տալ, որ այդ երկակին հենց", cross_text, "վեկտորն է"')
swap('TextMobject("Linear", "transformation")', 'TextMobject("Գծային", "ձևափոխություն")')

# The function and its dual vector
swap('"What a student might think"', '"Ինչ կարող է մտածել ուսանողը"')
swap('"Not the real cross product"', '"Սա իրական վեկտորական արտադրյալը չէ"')
swap('brace.get_text("Number")', 'brace.get_text("Թիվ")')
swap('brace.target.get_text("Variable")', 'brace.target.get_text("Փոփոխական")')
swap('"This function is linear"', '"Այս ֆունկցիան գծային է"')
text("$1 \\\\times 3$ matrix encoding the 3d-to-1d linear transformation", r"$1 \\times 3$ մատրից, որը նկարագրում է \\\\ եռաչափից միաչափ գծային ձևափոխությունը")
swap("""            "What vector", 
            p_tex, 
            "has \\\\\\\\ the property that\"""", """            "Ո՞ր",
            p_tex,
            "վեկտորն ունի \\\\\\\\ այն հատկությունը, որ\"""")
swap(r'"Um...why are \\\\ we doing this?"', r'"Հըմ... իսկ ինչո՞ւ \\\\ ենք սա անում"')
swap("""            "Now for the\\\\\\\\", 
            "cool part\"""", """            "Իսկ հիմա՝ \\\\\\\\",
            "ամենահետաքրքիրը\"""")
swap("""            "Let's answer the same question,\\\\\\\\",
            "but this time geometrically\"""", """            "Պատասխանենք նույն հարցին, \\\\\\\\",
            "բայց այս անգամ երկրաչափորեն\"""")

# Geometry
swap('("(Length of projection)",)', '("(Պրոյեկցիայի երկարությունը)",)')
swap('("(Length of ", p_tex, ")",)', '("(", p_tex, "վեկտորի երկարությունը)",)')
swap('TextMobject("(Area of", "parallelogram", ")$\\\\times$")', 'TextMobject("(", "Զուգահեռագծի", "մակերեսը)$\\\\times$")')
swap('words[0].highlight_by_tex("parallelogram", BLUE)', 'words[0].highlight_by_tex("Զուգահեռագծի", BLUE)')
swap("""                "(Component of $%s$"%matrix_to_tex_string(list("xyz")),
                "perpendicular to", v_tex, "and", w_tex, ")\"""", """                "($%s$-ի՝"%matrix_to_tex_string(list("xyz")),
                v_tex, "\\\\unskip-ին և", w_tex, "\\\\unskip-ին ուղղահայաց բաղադրիչը)\"""")
swap('TextMobject("Perpendicular to", v_tex, "and", w_tex)', 'TextMobject("Ուղղահայաց է", v_tex, "և", w_tex, "վեկտորներին")')
swap('TextMobject("Length = (Area of ", "parallelogram", ")")', 'TextMobject("Երկարությունը $=$", "զուգահեռագծի", "մակերեսը")')
swap('word.highlight_by_tex("parallelogram", BLUE)', 'word.highlight_by_tex("զուգահեռագծի", BLUE)')
text("Next video: Change of basis", "Հաջորդ տեսանյութը. «Հենքի փոփոխություն»")

# TextMobject([a, b]) breaks in some commits of August 2016; TextMobject(*[a, b]) always works
for name in "TextMobject", "TexMobject":
    code = code.replace(name + "([", name + "(*[")

# The longer title has three lines and must stay below the heading
swap("        for chapter, rect in (chapter5, left_rect), (chapter7, right_rect):\n", "        Group(chapter5, chapter7).scale(0.75)\n        for chapter, rect in (chapter5, left_rect), (chapter7, right_rect):\n")

(HERE / "chapter8p2_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote chapter8p2_hy.py")
