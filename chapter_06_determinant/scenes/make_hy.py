"""Build chapter5_hy.py from Grant's file. All wording lives here, so a changed translation is one line. Under 1 s.

Every swap must match the expected number of times, otherwise the script stops: a change can't get lost silently.
Run: python -I -X utf8 make_hy.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "chapter5_original.py").read_text(encoding="utf-8")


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

# Opening quote
swap(r'"``The purpose of computation is \\\\"', r'"«Հաշվարկի նպատակն \\\\"')
swap('"insight"', '"ըմբռնումն"')
swap('", not "', '" է, ոչ թե "')
swap('"numbers."', '"թվերը"')
swap("""\"''",""", '"»։",')
swap('"-Richard Hamming"', '"-Ռիչարդ Հեմինգ"')

# How much is space stretched
text("Y'all know about linear transformations, right?", r"Գծային ձևափոխությունները \\\\ արդեն գիտեք, չէ՞")
swap('"Generally stretches space"', '"Հիմնականում ձգում է տարածությունը", scale_factor = 1.25')      # 1.5 runs off the picture
swap('"Generally squishes space"', '"Հիմնականում սեղմում է տարածությունը", scale_factor = 1.25')
text("Exactly how much are things being stretched?", r"Կոնկրետ որքանո՞վ է \\\\ ամեն ինչ ձգվում")
swap('self.add_title(["How much are", "areas", "scaled?"])', 'self.add_title(TextMobject("Քանի՞ անգամ են", "մակերեսները", "փոխվում").scale(1.2))')
swap("hma, areas, scaled = self.title.split()[1].split()", "background, hma, areas, scaled = self.title.split()")
swap('TextMobject("Area")', 'TextMobject("Մակերես").scale(0.65)')      # to fit into the blob
swap(r'"\\text{Area}"', r'"\\text{\\textarmenian{Մակերես}}"')
swap('"Beauty now, uses later"', r'"Հիմա՝ գեղեցկությունը, \\\\ կիրառությունները՝ հետո"')
swap('"New area $=$"', '"Նոր մակերեսը $=$"')
swap("equation.arrange_submobjects(RIGHT, buff = 0.2)", "equation.arrange_submobjects(RIGHT, buff = 0.2)\n            equation.scale(0.8)")
text("This square gives you everything you need.", r"Այս քառակուսին տալիս է \\\\ այն ամենը, ինչ պետք է")

# The determinant. TextMobject instead of a list: this commit breaks on lists, and the title then has parts 0 (background), 1 and 2
swap("""["The", "``determinant''", "of a transformation"],""", 'TextMobject("Ձևափոխության", "«որոշիչը»"),')
swap("self.title.split()[1].split()[1].highlight(YELLOW)", "self.title.split()[2].highlight(YELLOW)")
swap('TextMobject("det")', r'TextMobject("\\textenglish{det}")')
text("Just the visual understanding for now", r"Առայժմ՝ միայն \\\\ պատկերավոր ըմբռնումը")

# Negative determinants
text("What I've said so far is not quite right...", r"Մինչև հիմա ասածս \\\\ այնքան էլ ճիշտ չէ...")
text("How can you scale area by a negative number?", r"Ինչպե՞ս կարելի է մակերեսը \\\\ բազմապատկել բացասական թվով")
swap('("Front", plane1), ("Back", plane2)', '("Առջևի կողմ", plane1), ("Հետևի կողմ", plane2)')
swap('if word == "Back":', 'if word == "Հետևի կողմ":')
swap('"Feels like flipping space"', '"Կարծես շրջում է տարածությունը"')
# In his video the second flip goes to (2, 1) and (-1, -2), not to the numbers in his file
swap('"t_matrix" : [[-2, 1], [2, 1]]', '"t_matrix" : [[2, 1], [-1, -2]]')
# The library of this commit asks the labels for "expression", which its TexMobject no longer has
swap("i_label, j_label = self.get_basis_vector_labels()", "i_label, j_label = self.get_basis_vector_labels()\n        i_label.expression, j_label.expression = i_label.args[0], j_label.args[0]")
# "j is to the left of i" is "j i-from left is": i moves from the last place to the second, and its colour with it
swap(r'''"$\\hat{\\jmath}$",
            "is to the",
            "left",
            "of",
            "$\\hat{\\imath}$",''', r'''"$\\hat{\\jmath}$-ն",
            "$\\hat{\\imath}$-ից",
            "ձախ",
            "է",''')
swap(r'''"$L(\\hat{\\jmath})$",
            "is to the \\\\",
            "\\emph{right}",
            "of",
            "$L(\\hat{\\imath})$",''', r'''"$L(\\hat{\\jmath})$-ն",
            "$L(\\hat{\\imath})$-ից \\\\",
            "աջ",
            "է",''')
swap("words1.split()[-1].highlight(X_COLOR)", "words1.split()[1].highlight(X_COLOR)")
swap("words2.split()[-1].highlight(X_COLOR)", "words2.split()[1].highlight(X_COLOR)")
swap('"Orientation has been reversed"', '"Կողմնորոշումը շրջվել է"')
text("Why does negative area relate to orientation-flipping?", r"Ի՞նչ կապ ունի բացասական \\\\ մակերեսը կողմնորոշման \\\\ շրջվելու հետ")
swap('"Det"', '"Որոշիչ"')
swap('"time"', '"ժամանակ"')

# Three dimensions
text("What about 3D transformations?", r"Իսկ եռաչափ \\\\ ձևափոխություննե՞րը")
swap("""\"``Parallelepiped''\"""", '"«Զուգահեռանիստ»"')
swap(r'''"Volume of this\\\\",
            "parallelepiped"''', r'''"Այս",
            "զուգահեռանիստի \\\\",
            "ծավալը"''')
text("Columns must be linearly dependent", r"Սյուներն անպայման \\\\ գծորեն կախված են")
text("What would det$(M) < 0$ mean?", r"Իսկ ի՞նչ կնշանակի \\\\ $\\det(M) < 0$")

# Computing it
swap(r'"How do you \\\\ compute this?"', r'"Իսկ ինչպե՞ս \\\\ հաշվել սա"')
swap('"Quiz time!"', '"Հարցերի ժամա՛նակն է"')
swap('"Explain in one sentence"', '"Բացատրեք մեկ նախադասությամբ"')
text("Next video: Inverse matrices, column space and null space", r"\\mbox{Հաջորդ տեսանյութը. «Հակադարձ մատրիցներ, սյուների տարածություն և միջուկ»}")

# From his next chapter (chapter6.py): the title of the scene inside the frame of the next video
code = code.rstrip() + '''

class LinearSystemTitle(Scene):
    def construct(self):
        title = TextMobject("«Գծային հավասարումների համակարգ»")
        title.scale_to_fit_width(2*SPACE_WIDTH - 2)
        title.to_edge(UP)
        self.play(Write(title))
        self.dither()
'''

# This commit of the library breaks on TextMobject([a, b]); TextMobject(*[a, b]) works
for name in "TextMobject", "TexMobject":
    code = code.replace(name + "([", name + "(*[").replace(name + "(list(", name + "(*list(")

(HERE / "chapter5_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote chapter5_hy.py")
