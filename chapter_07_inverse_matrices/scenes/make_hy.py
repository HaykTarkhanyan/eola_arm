"""Build chapter6_hy.py from Grant's file. All wording lives here, so a changed translation is one line. Under 1 s.

Every swap must match the expected number of times, otherwise the script stops: a change can't get lost silently.
Run: python -I -X utf8 make_hy.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "chapter6_original.py").read_text(encoding="utf-8")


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
swap("""            "To ask the",
            "right question\\\\\\\\",
            "is harder than to answer it." """, """            "Ճիշտ հարց",
            "տալն ավելի դժվար է, \\\\\\\\",
            "քան դրան պատասխանելը։" """)
swap("words[1].highlight(BLUE)\n        author", "words[0].highlight(BLUE)\n        author")
swap('"-Georg Cantor"', '"-Գեորգ Կանտոր"')

# What the video is about
swap('"Under the light of linear transformations"', '"Գծային ձևափոխությունների տեսանկյունից"')
swap("""            "Inverse matrices", 
            "Column space", 
            "Rank",
            "Null space",""", """            "Հակադարձ մատրիցներ",
            "Սյուների տարածություն",
            "Ռանգ",
            "Միջուկ",""")
swap(r'"Will you cover \\\\ computations?"', r'"Իսկ հաշվարկներ \\\\ կանելո՞ւ ենք"')
swap('"Well...uh...no"', '"Դե... հըմ... ոչ"')
swap("""                "Search",
                "``Gaussian elimination'' \\\\\\\\",
                "and",
                "``Row echelon form''",""", """                "Փնտրեք",
                "«Գաուսի մեթոդ» \\\\\\\\",
                "և",
                "«Աստիճանաձև տեսք»",""")
swap('Write("Let the computers do the computing")', 'Write(TextMobject("Թող համակարգիչները հաշվեն"))')      # his line crashes: a string is not a picture
swap('"Usefulness of matrices"', '"Մատրիցների օգտակարությունը"')
swap('"Unknown variables"', '"Անհայտ փոփոխականներ"')
swap('"Equations"', '"Հավասարումներ"')
swap('"Voltages"', '"Լարումներ"')
swap('"Stock prices"', '"Բաժնետոմսերի գներ"')
swap('"Machine learning parameters"', '"Մեքենայական ուսուցման պարամետրեր"')

# Systems of equations
swap('"Not allowed!"', '"Չի՛ կարելի"')
swap('"Throw variables on the left"', '"Փոփոխականները՝ ձախ կողմում"')
swap('"Lingering constants on the right"', '"Հաստատունները՝ աջ կողմում"')
swap('"Vertically align variables"', '"Նույն փոփոխականները՝ իրար տակ"')
swap('"Add zeros as needed"', '"Որտեղ պետք է, ավելացնում ենք զրոներ"')
swap("""TextMobject("``Linear system of equations''")
        title.scale(1.5)""", """TextMobject("«Գծային հավասարումների համակարգ»")
        title.scale_to_fit_width(2*SPACE_WIDTH - 2)""")
swap('"Coefficients"', '"Գործակիցներ"')
swap('"Variables"', '"Փոփոխականներ"')
swap('"Constants"', '"Հաստատուններ"')
swap('brace.get_text("Transformation")', 'brace.get_text("Ձևափոխություն")')
swap("""                "Each vector lands on\\\\\\\\",
                "exactly one vector\"""", """                "Յուրաքանչյուր վեկտոր հայտնվում է \\\\\\\\",
                "ճիշտ մեկ վեկտորի վրա\"""")
swap("""                "Every vector has \\\\\\\\",
                "been landed on\"""", """                "Յուրաքանչյուր վեկտորի վրա \\\\\\\\",
                "հայտնվում է որևէ վեկտոր\"""")
swap('"$A$ squishes things to a lower dimension"', '"$A$-ն սեղմում է տարածությունն ավելի ցածր չափողականության"')
swap('"$A$ keeps things 2D"', '"$A$-ն պահպանում է երկչափությունը"')

# The inverse
swap("""            "Let's start with \\\\\\\\",
            "the", "$\\\\det(A) \\\\ne 0$", "case\"""", """            "Սկսենք այն դեպքից, \\\\\\\\",
            "երբ", "$\\\\det(A) \\\\ne 0$\"""")
swap("""            "Playing a transformation in\\\\\\\\",
            "reverse gives a", "new transformation\"""", """            "Եթե ձևափոխությունը հետ տանք, \\\\\\\\",
            "կստանանք", "նոր ձևափոխություն\"""")
swap('"Transformation:"', '"Ձևափոխություն՝"')
swap('"Inverse transformation:"', '"Հակադարձ ձևափոխություն՝"')
swap(r'$90^\\circ$ Couterclockwise', r'$90^\\circ$ ժամսլաքին հակառակ')
swap(r'$90^\\circ$ Clockwise', r'$90^\\circ$ ժամսլաքի ուղղությամբ')
swap('Rightward shear', 'Շեղում դեպի աջ')
swap('Leftward shear', 'Շեղում դեպի ձախ')
swap('A.text = "Transformation"', 'A.text = "Ձևափոխություն"')
swap('"Inverse transformation"', '"Հակադարձ ձևափոխություն"')
swap('"Matrix multiplication"', '"Մատրիցների բազմապատկում"')
swap(r'"The transformation \\\\ that does nothing"', r'"Ոչինչ չփոխող \\\\ ձևափոխություն"')
text("There are methods to compute $A^{-1}$", r"$A^{-1}$-ը հաշվելու \\\\ մեթոդներ կան")
swap('"If you\'re curious..."', '"Եթե հետաքրքիր է..."')
swap('"Once you have this:"', '"Երբ սա արդեն ունենք՝"')
swap("""\"The ``do nothing'' matrix\"""", '"«Ոչինչ չփոխող» մատրիցը"')
swap(r'"One unique solution \\dots", "probably"', r'"Միակ լուծում \\dots", "հավանաբար"')
swap('"$A^{-1}$ exists"', '"$A^{-1}$-ը գոյություն ունի"')
swap('"$A^{-1}$ doesn\'t always exist"', r'"$A^{-1}$-ը միշտ չէ, \\\\ որ գոյություն ունի"')
swap('"No function does this"', '"Ոչ մի ֆունկցիա սա չի անում"')
swap('"Single vector"', '"Մեկ վեկտորը"')
swap("""            "Must map to \\\\\\\\",
            "multiple vectors\"""", """            "Պետք է \\\\\\\\ արտապատկերվի \\\\\\\\",
            "մի քանի վեկտորի\"""")
swap("""\"\"\"
            Solutions can still 
            exist when\"\"\"""", r'"Լուծումներ կարող են \\\\ լինել նաև, երբ"')
swap('"No solution exists"', '"Լուծում չկա"')
swap('"Solutions exist"', '"Լուծումներ կան"')

# Rank and column space
text("Some squishes feel ...squishier", r"Որոշ սեղմումներ \\\\ ավելի... սեղմող են")
swap("""            "New terminology: ",
            "rank\"""", """            "Նոր տերմին՝ ",
            "ռանգ\"""")
swap("""\"``Rank''\"""", '"«Ռանգ»"')
swap("""            "Number of\\\\\\\\", "dimensions \\\\\\\\", 
            "in the output\"""", """            "Ստացվող տարածության \\\\\\\\", "չափողականությունը\"""")
swap("""        arrow = DoubleArrow(LEFT, RIGHT)
        dims""", """        arrow = DoubleArrow(LEFT, RIGHT).shift(1.5*LEFT)
        dims""")
swap("""            "Set of all possible\\\\\\\\",
            "outputs",
            "$A\\\\vec{\\\\textbf{v}}$",""", """            "Բոլոր հնարավոր \\\\\\\\",
            "ելքերի",
            "$A\\\\vec{\\\\textbf{v}}$ \\\\\\\\",
            "բազմությունը",""")
swap("VMobject(*left_words[-1][1:]).highlight(YELLOW)", "VMobject(*left_words[2][1:]).highlight(YELLOW)")
swap("""TextMobject("``Column space''", "of $A$")""", 'TextMobject("$A$-ի", "«սյուների \\\\\\\\ տարածություն»")')
swap("right_words[0].highlight(left_words[1].get_color())", "right_words[1].highlight(left_words[1].get_color())")
swap(r'"Where $\\hat{\\%smath}$ lands"%char', r'"$\\hat{\\%smath}$-ն գնում է այստեղ"%char')
swap('TextMobject("Span", "of columns")', 'TextMobject("Սյուների", "գծային թաղանթ")')
swap("words[0][0].highlight(PINK)", "words[0][1].highlight(PINK)")
swap("""            TextMobject("``Column space''")
        )""", """            TextMobject("«Սյուների տարածություն»")
        )""")
swap('"Full rank"', '"Լրիվ ռանգ"')
swap("""            "Columns don't",
            "span \\\\\\\\",
            "full output space\"""", """            "Սյուների",
            "գծային թաղանթը \\\\\\\\",
            "ամբողջ տարածությունը չէ\"""")
swap(r'"\\text{Span}"', r'"\\text{\\textarmenian{Թաղանթ}}"')
swap("""column_space = TextMobject("``Column space''")""", 'column_space = TextMobject("«Սյուների տարածություն»")')
swap("""            "To solve", 
            "$A\\\\vec{\\\\textbf{x}} = \\\\vec{\\\\textbf{v}}$,\\\\\\\\",
            "$\\\\vec{\\\\textbf{v}}$", 
            "must be in \\\\\\\\ the",
            "column space.\"""", """            "Լուծելու համար",
            "$A\\\\vec{\\\\textbf{x}} = \\\\vec{\\\\textbf{v}}$,\\\\\\\\",
            "$\\\\vec{\\\\textbf{v}}$-ն",
            "պետք է պատկանի \\\\\\\\",
            "սյուների տարածությանը։\"""")
swap("""            "Number of dimensions \\\\\\\\ is called",
            "``rank''\"""", """            "Չափողականությունը \\\\\\\\ կոչվում է",
            "«ռանգ»\"""")
swap('TextMobject("Rank", "%d"%self.number)', 'TextMobject("Ռանգ", "$%d$"%self.number)')
swap('"When", "rank", "$=$", "number of columns",', '"Երբ", "ռանգը", "$=$", "սյուների քանակին",')
swap("""            "matrix is", "``full rank''\"""", """            "մատրիցը", "«լրիվ ռանգի» է\"""")

# Null space
swap('"is always in the", "column space"', '"միշտ պատկանում է", "սյուների տարածությանը"')
swap('TextMobject("Only")', 'TextMobject("Միայն")')
swap('TextMobject("lands on")', 'TextMobject("վեկտորն է գնում դեպի")')
swap("""\"``Null space''\"""", '"«Զրոյական \\\\\\\\ տարածություն»"')
swap("""\"``Kernel''\"""", '"«Միջուկ»"')
text("All vectors still land on the same spot", r"Բոլոր վեկտորները կրկին \\\\ հայտնվում են նույն կետում")
swap("""            "and the",
            "$\\\\vec{\\\\textbf{x}} + \\\\vec{\\\\textbf{n}}$\\\\\\\\",
            "land on the same spot\"""", """            "և",
            "$\\\\vec{\\\\textbf{x}} + \\\\vec{\\\\textbf{n}}$\\\\\\\\",
            "վեկտորները հայտնվում են նույն կետում\"""")
swap("""            "When $A$ is not", "full rank\"""", """            "Երբ $A$-ն", "լրիվ ռանգի", "չէ\"""")
swap("""            "If", "$%s$"%vec("v"), "is in the", 
            "column space", "of $A$\"""", """            "Եթե", "$%s$"%vec("v"), "վեկտորը պատկանում է $A$-ի \\\\\\\\",
            "սյուների տարածությանը\"""")
swap("""            "That's the high \\\\\\\\",
            "level overview\"""", """            "Սա ընդհանուր \\\\\\\\",
            "պատկերն էր\"""")
swap("""            "There is still \\\\\\\\",
            "much to learn\"""", """            "Դեռ շատ բան \\\\\\\\",
            "կա սովորելու\"""")
text("The goal is not to learn it all now", r"Նպատակը հիմա ամեն ինչ \\\\ սովորելը չէ")
text("Next video: Nonsquare matrices", "Հաջորդ տեսանյութը. «Ոչ քառակուսի մատրիցներ»")
swap(r'"What about \\\\ nonsquare matrices?"', r'"Իսկ ոչ քառակուսի \\\\ մատրիցնե՞րը"')

# TextMobject([a, b]) breaks in some commits of August 2016; TextMobject(*[a, b]) always works
for name in "TextMobject", "TexMobject":
    code = code.replace(name + "([", name + "(*[")

(HERE / "chapter6_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote chapter6_hy.py")
