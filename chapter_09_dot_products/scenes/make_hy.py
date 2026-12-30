"""Build chapter7_hy.py from Grant's file. All wording lives here, so a changed translation is one line. Under 1 s.

Every swap must match the expected number of times, otherwise the script stops: a change can't get lost silently.
Run: python -I -X utf8 make_hy.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "chapter7_original.py").read_text(encoding="utf-8")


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

# The dots scene comes from his footnote2.py with English inside. A copy stands here, after the imports, so both scenes below use it
swap("from eola.footnote2 import TwoDTo1DTransformWithDots\n", """from eola.footnote2 import TwoDTo1DTransform

class TwoDTo1DTransformWithDots(TwoDTo1DTransform):
    def construct(self):
        line = NumberLine()
        self.add(line, *self.get_mobjects())
        offset = LEFT+DOWN
        vect = 2*RIGHT+UP
        dots = VMobject(*[
             Dot(offset + a*vect, radius = 0.075)
             for a in np.linspace(-2, 3, 18)
        ])
        dots.submobject_gradient_highlight(YELLOW_B, YELLOW_C)
        func = self.get_matrix_transformation(self.t_matrix)
        new_dots = VMobject(*[
            Dot(
                func(dot.get_center()),
                color = dot.get_color(),
                radius = dot.radius
            )
            for dot in dots
        ])
        words = TextMobject(
            "Հավասարահեռ կետերը մնում են հավասարահեռ"
        )
        words.next_to(line, UP, buff = MED_BUFF)

        self.play(Write(dots))
        self.apply_transposed_matrix(
            self.t_matrix,
            added_anims = [Transform(dots, new_dots)]
        )
        self.play(Write(words))
        self.dither()
""")

# Opening quote
swap(r'"\\small Calvin:"', r'"\\small Քելվին."')
swap('"You know, I don\'t think math is a science, I think it\'s a religion."', '"Գիտե՞ս, իմ կարծիքով մաթեմատիկան ոչ թե գիտություն է, այլ կրոն։"')
swap(r'"\\\\Hobbes:"', r'"\\\\Հոբս."')
swap('"A religion?"', '"Կրո՞ն"')
swap(r'"\\\\Calvin:"', r'"\\\\Քելվին."')
swap("""            "Yeah. All these equations are like miracles."
            "You take two numbers and when you add them, "
            "they magically become one NEW number! "
            "No one can say how it happens. "
            "You either believe it or you don't.",""", """            "Հա։ Այս բոլոր հավասարումները կարծես հրաշքներ լինեն։ "
            "Վերցնում ես երկու թիվ, գումարում ես իրար, "
            "և դրանք կախարդանքով դառնում են մեկ ՆՈՐ թիվ։ "
            "Ոչ ոք չի կարող ասել, թե ինչպես է դա լինում։ "
            "Կա՛մ հավատում ես, կա՛մ՝ ոչ։",""")

# The usual order of topics and the order here
swap('"Traditional ordering:"', '"Ավանդական հերթականությունը՝"')
swap("""            "Topic 1: Vectors",
            "Topic 2: Dot products",""", """            "Թեմա $1$։ Վեկտորներ",
            "Թեմա $2$։ Սկալյար արտադրյալ",""")
swap('"(everything else)"', '"(մնացած ամեն ինչը)"')
swap("        # topics.next_to(title, DOWN+RIGHT)\n", "        topics.shift(0.7*RIGHT) # the longer lines would come close to the Pi creature\n")
swap('"Essence of linear algebra"', '"Գծային հանրահաշվի հիմունքներ"')
# His numbers in this list run from 1 to 11. On the channel, and in our series, the numbers count the short videos too, so this video is part 9.
# Chapter 11 does the same with "Chapter 5" and "Chapter 7"
swap("""                "Chapter 1: Vectors, what even are they?",
                "Chapter 2: Linear combinations, span and bases",
                "Chapter 3: Matrices as linear transformations",
                "Chapter 4: Matrix multiplication as composition",
                "Chapter 5: The determinant",
                "Chapter 6: Inverse matrices, column space and null space",
                "Chapter 7: Dot products and duality",
                "Chapter 8: Cross products via transformations",
                "Chapter 9: Change of basis",
                "Chapter 10: Eigenvectors and eigenvalues",
                "Chapter 11: Abstract vector spaces",""", """                "Մաս $1$։ Վեկտորներ, ի՞նչ են դրանք",
                "Մաս $2$։ Գծային զուգակցություններ, գծային թաղանթ և հենք",
                "Մաս $3$։ Մատրիցները որպես գծային ձևափոխություն",
                "Մաս $4$։ Մատրիցների արտադրյալը որպես համադրություն",
                "Մաս $6$։ Որոշիչ",
                "Մաս $7$։ Հակադարձ մատրիցներ, սյուների տարածություն և միջուկ",
                "Մաս $9$։ Սկալյար արտադրյալ և երկակիություն",
                "Մաս $11$։ Վեկտորական արտադրյալը ձևափոխությունների տեսանկյունից",
                "Մաս $13$։ Հենքի փոփոխություն",
                "Մաս $14$։ Սեփական վեկտորներ և սեփական արժեքներ",
                "Մաս $16$։ Աբստրակտ վեկտորական տարածություններ",""")
swap(r'TextMobject("\\small " + text)', r'TextMobject("\\small \\mbox{" + text + "}")')
swap("        chapters.scale_to_fit_height(1.5*SPACE_HEIGHT)\n", """        chapters.scale_to_fit_height(1.5*SPACE_HEIGHT)
        if chapters.get_width() > 2*SPACE_WIDTH - 1.2:
            chapters.scale_to_fit_width(2*SPACE_WIDTH - 1.2)
""")
swap(r'''            "Only with" , "transformations",
            "\n can we truly understand",''', r'''            "Միայն", "ձևափոխությունների",
            "\n միջոցով կարող ենք \n իսկապես հասկանալ",''')
swap('words.highlight_by_tex("transformations", BLUE)', 'words.highlight_by_tex("ձևափոխությունների", BLUE)')
swap("""            "First, the ",
            "standard view...",""", """            "Բայց նախ՝ ",
            "սովորական մոտեցումը...",""")

# Numbers. In one line the label would run into the products next to it
swap('"Two vectors of the same dimension"', '"Նույն չափողականության երկու վեկտոր"')
swap('dot_product_words = TextMobject("Dot product")', r'dot_product_words = TextMobject("\\centering Սկալյար \\\\ արտադրյալ")')

# Geometry. \\textbf inside a text takes the Armenian font, so the names of the vectors need \\textenglish.
# The line with both lengths is much longer than his: small letters keep it from breaking in LaTeX, then it is scaled to the free width
swap(r'brace.get_text("$\\vec{\\textbf{%s}}$"%char)', r'brace.get_text("$\\vec{\\textenglish{\\textbf{%s}}}$"%char)')
swap("""        product = TextMobject(
            "=", """, """        product = TextMobject(
            "\\\\footnotesize $=$",""")
swap(r'"Length of projected $\\vec{\\textbf{%s}}$"%proj_char', r'"$\\vec{\\textenglish{\\textbf{%s}}}$-ի պրոյեկցիայի երկարությունը"%proj_char')
swap(r'"Length of $\\vec{\\textbf{%s}}$"%stable_char', r'"$\\vec{\\textenglish{\\textbf{%s}}}$-ի երկարությունը"%stable_char')
swap("product.scale(0.9)", "product.scale_to_fit_width(9.2)")
swap('TextMobject("Should be negative")', 'TextMobject("Պետք է բացասական լինի").scale(0.75)')
swap("""            "Similar directions",
            "Perpendicular",
            "Opposing directions\"""", """            "Նման ուղղություններ",
            "Ուղղահայաց",
            "Հակառակ ուղղություններ\"""")
swap("""        for word, sym in zip(words, [comp, equals, less_than]):
            word.add_background_rectangle()""", """        for word, sym in zip(words, [comp, equals, less_than]):
            word.scale(0.85) # the third one would leave the picture on the right
            word.add_background_rectangle()""")
swap('TextMobject("Line of symmetry")', 'TextMobject("Համաչափության առանցք").scale(0.7)', 2)
swap('TextMobject("Symmetry is broken")', 'TextMobject("Համաչափությունը խախտվեց").scale(0.8)')

# The student's question is in his video, in his file it is commented out
swap('''        # self.teacher_says("That's the standard intro")
        # self.dither()
        # self.student_says(
        #     """
        #     Wait, why are the
        #     two views connected?
        #     """,
        #     student_index = 2,
        #     pi_creature_target_mode = "raise_left_hand",
        #     width = 6,
        # )
''', r'''        self.student_says(
            "Սպասեք, իսկ ի՞նչ կապ \\\\ ունեն այս երկու \\\\ մոտեցումներն իրար հետ",
            student_index = 2,
            pi_creature_target_mode = "raise_left_hand",
            width = 6,
        )
''')
swap('''        answer = TextMobject("""
            The most satisfactory
            answer comes from""",
            "duality"
        )''', r'''        answer = TextMobject(
            "Ամենագոհացուցիչ պատասխանը \\\\ տալիս է",
            "երկակիությունը"
        )''')

# From two dimensions to one
swap('"Number line"', '"Թվային ուղիղ"')
swap("ShowCreation(number_line),\n            *[Animation(v) for v in self.i_hat, self.j_hat]",
     "ShowCreation(self.number_line), # without self it has no such name\n            *[Animation(v) for v in self.i_hat, self.j_hat]")
swap('"2d input"', '"երկչափ մուտք"')
swap('"1d output"', '"միաչափ ելք"')
swap('TextMobject("Linear", "functions are quite special")', 'TextMobject("Գծային", "ֆունկցիաները շատ յուրահատուկ են")')
swap('special_words.highlight_by_tex("Linear", BLUE)', 'special_words.highlight_by_tex("Գծային", BLUE)')
text("Definite watch Chapter 3 if you haven't already", r"Անպայման դիտեք $3$-րդ մասը, \\\\ եթե դեռ չեք դիտել")
swap('"Formal linearity properties"', '"Գծայնության ֆորմալ հատկությունները"')
swap('"We\'ll ignore these"', '"Սրանք կանտեսենք"')
swap('"Line of dots", "do not", "remain evenly spaced"', '"Հավասարահեռ կետերը", "չեն մնում", "հավասարահեռ"')
swap('words.highlight_by_tex("do not", RED)', 'words.highlight_by_tex("չեն մնում", RED)')
swap('"Always follow", i_tex, "and", j_tex', r'"Միշտ հետևեք \\\\", i_tex, "և", j_tex, "վեկտորներին"')
swap(r'''                "$\\hat\\%smath$ lands on"%char,
                str(int(vect.get_end()[0]))''', r'''                "$\\hat\\%smath$-ն գնում է"%char,
                "$%d$"%int(vect.get_end()[0]),
                "կետը"''')
swap('"Transformation matrix: "', '"Ձևափոխության մատրիցը՝"')

# 1 x 2 matrices. In his video the word for the vector is yellow in the first of these scenes, in his file it is maroon in both
swap('matrix.label = "Transform"', 'matrix.label = "Ձևափոխություն"')
swap('vector.label = "Vector"', 'vector.label = "Վեկտոր"')
swap('        "vector" : [4, 3],\n', '        "vector" : [4, 3],\n        "vector_label_color" : YELLOW,\n')
swap('        "vector" : ["x", "y"],\n', '        "vector" : ["x", "y"],\n        "vector_label_color" : MAROON_B,\n')
swap("vector.label.highlight(MAROON_B)", "vector.label.highlight(self.vector_label_color)")
swap(r'"$1\\times 2$ matrices"', r'"$1\\times 2$ մատրիցներ"')
swap('"2d vectors"', '"երկչափ վեկտորներ"')
text("What does this association mean geometrically?", r"Իսկ երկրաչափորեն \\\\ ի՞նչ է նշանակում այս կապը")
swap('"An example will clarify..."', r'"Օրինակով ավելի \\\\ պարզ կլինի..."')
swap('"Imagine you don\'t know this"', '"Պատկերացրեք, որ սա չգիտեք"')

# The projection
swap('"Projection matrix:"', '"Պրոյեկցիայի մատրիցը՝"')
swap(r'TextMobject("Where", "$\\hat{\\%smath}$"%char, "lands")', r'TextMobject("$\\hat{\\%smath}$-ն գնում է այստեղ"%char)')
swap("""            "Where do", i_tex, "and", j_tex, "land?"
        )
""", """            "Ո՞ւր են գնում ", i_tex, "-ն և ", j_tex, "-ն",
            arg_separator = ""
        )
        question.scale(0.85) # must end before the label of j
""")
swap('TextMobject("Matrix-vector product")', r'TextMobject("\\centering Մատրիցի և վեկտորի \\\\ արտադրյալ")')
swap('            TextMobject("Dot product")\n', '            TextMobject("Սկալյար արտադրյալ")\n')
swap(r'"What about \\\\ non-unit vectors"', r'"Իսկ ոչ միավոր \\\\ վեկտորնե՞րը"')
swap(r'''            "\\centering Associated\\\\", 
            "transformation"''', r'''            "\\centering Համապատասխան\\\\",
            "ձևափոխություն"''')
swap('words.highlight_by_tex("transformation", BLUE)', 'words.highlight_by_tex("ձևափոխություն", BLUE)')
swap(r'''            "\\centering Project\\\\",
            "then scale"''', r'''            "\\centering Պրոյեկտել,\\\\",
            "ապա ձգել"''')
text("Notice what happened here", r"Նկատեք, թե ինչ \\\\ եղավ այստեղ")

# A question mark outside math would come out as the Armenian one
swap('v.q_mark = TextMobject("?")', 'v.q_mark = TextMobject("$?$")')

# Duality
swap(r'''            "\\centering Any time you have a \\\\",
            "2d-to-1d linear transform..."''', r'''            "\\centering Ցանկացած երկչափից միաչափ \\\\",
            "գծային ձևափոխության..."''')
swap(r'''            "\\centering ...it's associated \\\\",
            "with some vector",''', r'''            "\\centering ...համապատասխանում է \\\\",
            "որոշակի վեկտոր",''')
swap('"Isn\'t this", "beautiful"', r'"Մի՞թե սա \\\\", "գեղեցիկ չէ"')
swap('"It\'s called", "duality"', r'"Սա կոչվում է \\\\", "երկակիություն"')
text(r"\\centering Some of you may remember an early video I did on graph duality",
     r"\\centering Ձեզնից ոմանք գուցե հիշում են գրաֆների \\\\ երկակիության մասին իմ հին տեսանյութը")
swap('TextMobject("Duality")', 'TextMobject("Երկակիություն")')
swap('TextMobject("Natural-but-surprising", "correspondence")', r'TextMobject("\\centering Բնական, բայց անսպասելի \\\\", "համապատասխանություն")')
swap("Group(duality, arrow, words).arrange_submobjects(buff = MED_BUFF)", "Group(duality, arrow, words).arrange_submobjects(buff = MED_BUFF).scale(0.9)")
swap('word = TextMobject("Transform")', 'word = TextMobject("Ձևափոխություն")')
text("You should learn a vector's personality", r"Պետք է ճանաչել \\\\ վեկտորի բնավորությունը")
swap(r'''            "What the vector",
            "\\\\ wants",
            "to be"''', r'''            "Այն, ինչ վեկտորն",
            "\\\\ ուզում է",
            "լինել"''')

# Next video. The last line of his scene opens a picture on the screen, there is none on the cloud machine
text("Next video: Cross products in the light of linear transformations",
     r"Հաջորդ տեսանյութը. «Վեկտորական արտադրյալը \\\\ գծային ձևափոխությունների տեսանկյունից»")
swap("        title.scale_to_fit_height(1.2)\n", """        title.scale_to_fit_height(1.2)
        if title.get_width() > 2*SPACE_WIDTH - 1:
            title.scale_to_fit_width(2*SPACE_WIDTH - 1)
""")
swap("        Group(title, rect).show()\n", "")

# Shown inside the frame of the next video. It is CrossAndDualWords from his next file (chapter8.py) with other letters: here v = u x w
code = code.rstrip() + '''

class CrossAndDualWords(Scene):
    def construct(self):
        v_tex, u_tex, w_tex = ["\\\\vec{\\\\textbf{%s}}"%s for s in "v", "u", "w"]
        vector_word = TextMobject("Վեկտոր՝")
        transform_word = TextMobject("Երկակի ձևափոխություն՝")

        cross = TexMobject(
            v_tex, "=", u_tex, "\\\\times", w_tex
        )
        for tex, color in zip([v_tex, u_tex, w_tex], [RED, ORANGE, MAROON_B]):
            cross.highlight_by_tex(tex, color)
        input_array_tex = matrix_to_tex_string(["x", "y", "z"])
        func = TexMobject("L\\\\left(%s\\\\right) = "%input_array_tex)
        matrix = Matrix(np.array([
            ["x", "y", "z"],
            ["u_1", "u_2", "u_3"],
            ["w_1", "w_2", "w_3"],
        ]).T)
        matrix.highlight_columns(WHITE, ORANGE, MAROON_B)
        parens = TexMobject("(", ")")
        parens.scale(2)
        parens.stretch_to_fit_height(matrix.get_height())
        l_paren, r_paren = parens.split()
        l_paren.next_to(matrix, LEFT, buff = 0.1)
        r_paren.next_to(matrix, RIGHT, buff = 0.1)
        det = TexMobject("\\\\text{det}")
        det.next_to(l_paren, LEFT, buff = 0.1)
        det_text = VMobject(det, l_paren, r_paren, matrix)
        dot_with_cross = TexMobject(
            "%s \\\\cdot ( "%input_array_tex,
            u_tex, "\\\\times", w_tex, ")"
        )
        dot_with_cross.highlight_by_tex(u_tex, ORANGE)
        dot_with_cross.highlight_by_tex(w_tex, MAROON_B)
        transform = Group(func, det_text)
        transform.arrange_submobjects()

        Group(transform, dot_with_cross).scale(0.7)
        Group(vector_word, cross).arrange_submobjects(
            RIGHT, buff = MED_BUFF
        ).center().shift(LEFT).to_edge(UP)
        transform_word.next_to(vector_word, DOWN, buff = MED_BUFF, aligned_edge = LEFT)
        transform.next_to(transform_word, DOWN, buff = MED_BUFF, aligned_edge = LEFT)
        dot_with_cross.next_to(func, RIGHT)

        self.add(vector_word)
        self.play(Write(cross))
        self.dither()
        self.play(FadeIn(transform_word))
        self.play(Write(transform))
        self.dither()
        self.play(Transform(det_text, dot_with_cross))
        self.dither()
'''

(HERE / "chapter7_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote chapter7_hy.py")
