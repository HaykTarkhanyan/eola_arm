"""Build chapter8_hy.py from Grant's file. All wording lives here, so a changed translation is one line. Under 1 s.

Every swap must match the expected number of times, otherwise the script stops: a change can't get lost silently.
Run: python -I -X utf8 make_hy.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "chapter8_original.py").read_text(encoding="utf-8")
code = re.sub(r"[ \t]+\n", "\n", code)   # his file has spaces at the ends of lines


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

# "det" comes from his chapter5.py, where it would be written in Armenian letters. The copy is the one of chapter 6, plus background_rect
swap("from eola.chapter5 import get_det_text, RightHandRule\n", """from eola.chapter5 import RightHandRule

def get_det_text(matrix, determinant = None, background_rect = True):
    parens = TexMobject("(", ")")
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
""")

# Opening quote and what this video covers
swap("\"``Every dimension is special.''\"", '"«Ամեն չափողականություն յուրահատուկ է»։"')
swap('"-Jeff Lagarias"', '"-Ջեֆ Լագարիաս"')
swap('''        title = TextMobject("""
            Last video: Dot products and duality
        """)
''', r'''        title = TextMobject("\\mbox{Նախորդ տեսանյութը. «Սկալյար արտադրյալ և երկակիություն»}")
        title.scale_to_fit_width(2*SPACE_WIDTH - 2)
''')
swap('"Two part chapter"', '"Երկու տեսանյութ այս թեմայով"')
swap('"This video: Standard introduction"', '"Այս տեսանյութը. սովորական ներածություն"')
swap('TextMobject("Next video: Deeper understanding with ", "linear transformations")',
     r'TextMobject("Հաջորդ տեսանյութը. ավելի խորը պատկերացում \\\\", "գծային ձևափոխությունների", "միջոցով")')
swap('highlight_by_tex("linear transformations", BLUE)', 'highlight_by_tex("գծային ձևափոխությունների", BLUE)', 2)
swap("        steps = Group(step_1, step_2)\n", "        steps = Group(step_1, step_2)\n        steps.scale(0.9)\n")

# The cross product in two dimensions
swap('TextMobject("Area of parallelogram")', 'TextMobject("Զուգահեռագծի մակերեսը").scale(0.9)')
swap('TextMobject("Positive")', 'TextMobject("Դրական")')
swap('TextMobject("Negative")', 'TextMobject("Բացասական")')
swap(r'"How do you \\\\ compute this?"', r'"Իսկ ինչպե՞ս \\\\ հաշվել սա"')
text("Prerequisite: Understanding determinants", r"\\mbox{Նախապես պետք է հասկանալ, թե ինչ է որոշիչը}")

# With the determinant. Two lines for the remark in red: there are 8 units of space on the right of the matrix
swap("""        cross_background = BackgroundRectangle(cross_product)

        disclaimer = TextMobject("$^*$ See ``Note on conventions'' in description")
""", r"""        cross_background = BackgroundRectangle(cross_product)

        disclaimer = TextMobject("$^*$ Տե՛ս «Նշանակումների մասին» \\\\ բաժինը նկարագրության մեջ")
""")
swap("""            det_text.get_corner(UP+RIGHT), RIGHT, buff = 0
        )
""", """            det_text.get_corner(UP+RIGHT), RIGHT, buff = 0
        )
        disclaimer.shift(0.3*DOWN)
""")
swap('"Linear transformation"', '"Գծային ձևափոխություն"')
swap(r'"Where $\\hat\\%smath$ lands"%char', r'"$\\hat\\%smath$-ն գնում է այստեղ"%char')
swap('        area_words = det_text_brace.get_text("Area of this parallelogram")\n', """        area_words = det_text_brace.get_text("Այս զուգահեռագծի մակերեսը")
        area_words.scale(0.75) # leaves the picture on the left otherwise
        det_text_brace.put_at_tip(area_words)
""")
# "v x w is negative" is "v x w-n negative is": the verb comes last
swap(r'''            TexMobject(v_tex, "\\times", w_tex, "\\text{ is }", word)
            for word in "\\text{positive}", "\\text{negative}"''',
     r'''            TexMobject(v_tex, "\\times", w_tex, "\\text{\\textarmenian{-ն }}", word, "\\text{\\textarmenian{ է}}")
            for word in "\\text{\\textarmenian{դրական}}", "\\text{\\textarmenian{բացասական}}"''')
swap(r'highlight_by_tex("\\text{positive}", GREEN)', r'highlight_by_tex("\\text{\\textarmenian{դրական}}", GREEN)')
swap(r'highlight_by_tex("\\text{negative}", RED)', r'highlight_by_tex("\\text{\\textarmenian{բացասական}}", RED)')
text(r"\\centering Play with the idea if you wish to understand it", r"\\centering Խաղացեք այս գաղափարի հետ, \\\\ եթե ուզում եք այն հասկանալ")
swap('"More perpendicular"', '"Գրեթե ուղղահայաց"')
swap('"Similar direction"', '"Նման ուղղություններ"')
swap(r'arrow = TextMobject("\\Rightarrow")', r'arrow = TextMobject("$\\Rightarrow$")')
swap(r'cross_is = TexMobject(v_tex, "\\times", w_tex, "\\text{ is }")', r'cross_is = TexMobject(v_tex, "\\times", w_tex, "\\text{\\textarmenian{-ն}}")')
swap('TextMobject("bigger")', 'TextMobject("մեծ է")')
swap('TextMobject("smaller")', 'TextMobject("փոքր է")')
text("That was technically not the cross product", r"Խիստ ասած՝ սա դեռ \\\\ վեկտորական արտադրյալը չէր")

# In three dimensions. These two stand next to 3D footage: only the middle 7 units of the picture are visible
swap('''            "Area of ", "parallelogram", " $=$ ", "$2.5$",
            arg_separator = ""
        )
''', '''            "Զուգահեռագծի", " մակերեսը", " $=$ ", "$2{,}5$",
            arg_separator = ""
        )
        words.scale_to_fit_width(6.5)
''')
swap('words.highlight_by_tex("parallelogram", BLUE)', 'words.highlight_by_tex("Զուգահեռագծի", BLUE)')
swap('words.highlight_by_tex("$2.5$", BLUE)', 'words.highlight_by_tex("$2{,}5$", BLUE)')
swap('        v_cash, w_cash, p_cash = ["$%s$"%tex for tex in texs]\n', "")
start, end = code.index('        vector = brace.get_text("vector")\n'), code.index("        perpendicular.next_to(length_words, DOWN, buff = LARGE_BUFF)\n")
code = code[:start] + r'''        vector = brace.get_text("վեկտոր")
        vector.highlight(P_COLOR)
        # The lines of his video: "With length 2.5", "Perpendicular to the parallelogram". His file has others
        length_words = TextMobject("Երկարությունը՝", "$2{,}5$")
        length_words.highlight_by_tex("$2{,}5$", BLUE)
        length_words.next_to(vector, DOWN, buff = MED_BUFF)
        perpendicular = TextMobject("\\centering Ուղղահայաց է \\\\", "զուգահեռագծին")
        perpendicular.highlight_by_tex("զուգահեռագծին", BLUE)
        perpendicular.next_to(length_words, DOWN, buff = MED_BUFF)
        for words in length_words, perpendicular:
            words.shift((cross_product.get_center()-words.get_center())[0]*RIGHT)
''' + code[end:].split("\n", 1)[1]
swap('TextMobject("Area", "=4")', 'TextMobject("Մակերեսը", "$=4$")')
swap("area_words.scale(2)", "area_words.scale(1.4) # his is 2, the Armenian word is longer")

# The determinant trick and what comes next
swap('"This gets weird..."', r'"Հիմա մի քիչ \\\\ տարօրինակ կլինի..."')
swap("\"$^*$ See ``Note on conventions'' in description\"", r'"\\centering $^*$ Տե՛ս «Նշանակումների մասին» \\\\ բաժինը նկարագրության մեջ"')
swap('"Some number"', '"Ինչ-որ թիվ"')
swap(r'''"\\centering Sure, it's a \\\\", "notational", "trick"''', r'"\\centering Այո, սա պարզապես \\\\", "նշանակումների", "հնարք է"')
swap(r'''            "\\centering but there is a\\\\",
            "reason", "for doing it"''', r'''            "\\centering բայց դա անելու \\\\",
            "պատճառ", "կա"''')
swap('words.highlight_by_tex("reason", YELLOW)', 'words.highlight_by_tex("պատճառ", YELLOW)')
swap('TextMobject("Remember ", "duality", "?", arg_separator = "")', r'TextMobject("\\centering Հիշո՞ւմ եք \\\\ ", "երկակիությունը", arg_separator = "")')
text("Next video: Cross products in the light of linear transformations",
     r"Հաջորդ տեսանյութը. «Վեկտորական արտադրյալը \\\\ գծային ձևափոխությունների տեսանկյունից»")
swap("        title.scale_to_fit_height(1.2)\n", """        title.scale_to_fit_height(1.2)
        if title.get_width() > 2*SPACE_WIDTH - 1:
            title.scale_to_fit_width(2*SPACE_WIDTH - 1)
""")
swap('"Vector:"', '"Վեկտոր՝"')
swap('"Dual transform:"', '"Երկակի ձևափոխություն՝"')

(HERE / "chapter8_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote chapter8_hy.py")
