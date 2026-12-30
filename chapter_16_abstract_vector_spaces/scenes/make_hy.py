"""Build chapter11_hy.py from Grant's file. All wording lives here, so a changed translation is one line. Under 1 s.

Every swap must match the expected number of times, otherwise the script stops: a change can't get lost silently.
Run: python -I -X utf8 make_hy.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "chapter11_original.py").read_text(encoding="utf-8")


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

# Opening quote, with fixed line breaks
swap('''"``Such",
            "axioms,", 
            "together with other unmotivated definitions,", 
            "serve mathematicians mainly by making it",
            "difficult for the uninitiated",
            "to master their subject, thereby elevating its authority.''",''', r'''"«Այսպիսի",
            "աքսիոմները",
            "և մյուս չհիմնավորված \\\\ սահմանումները մաթեմատիկոսներին հիմնականում \\\\ ծառայում են նրանով, որ",
            "դժվարացնում են \\\\ անտեղյակների համար",
            "առարկայի յուրացումը՝ \\\\ դրանով իսկ բարձրացնելով դրա հեղինակությունը»։",''')
swap('highlight_by_tex("axioms,", BLUE)', 'highlight_by_tex("աքսիոմները", BLUE)')
swap('highlight_by_tex("difficult for the uninitiated", RED)', r'highlight_by_tex("դժվարացնում են \\\\ անտեղյակների համար", RED)')
swap('"-Vladmir Arnold"', '"-Վլադիմիր Առնոլդ"')

# What are vectors
swap(r'"Let\'s revisit ", "\\\\ an old question"'.replace("\\'", "'"), r'"Վերադառնանք", "\\\\ մի հին հարցի"')
swap('"What are ", "vectors", "?", arg_separator = ""', '"Ի՞նչ են", "վեկտորները"')
swap('question.highlight_by_tex("vectors", YELLOW)', 'question.highlight_by_tex("վեկտորները", YELLOW)')
swap('''"``Two-dimensional ", "vector", "''", ''', '"«Երկչափ ", "վեկտոր", "»",')
swap('two_d_vector.highlight_by_tex("vector", YELLOW)', 'two_d_vector.highlight_by_tex("վեկտոր", YELLOW)')
swap(r'"Consider higher \\\\ dimensions"', r'"Իսկ եթե չափերն \\\\ ավելի շա՞տ են"')
swap('"4D vector"', '"Քառաչափ վեկտոր"')
swap('"5D vector"', '"Հնգաչափ վեկտոր"')
swap('"100D vector"', '"$100$-չափանի վեկտոր"')
swap("words.arrange_submobjects(RIGHT, buff = LARGE_BUFF*2)", "words.arrange_submobjects(RIGHT, buff = 1.5*LARGE_BUFF)\n        words.scale(0.85)     # three titles in one row")
swap('get_text("%d numbers"%dim)', 'get_text("$%d$ թիվ"%dim)')
swap('TexMobject("%dD"%(i+1))', 'TextMobject(["Միաչափ", "Երկչափ", "Եռաչափ", "Քառաչափ"][i])')
swap('"Many possible coordinate systems"', '"Հնարավոր կոորդինատային համակարգերը շատ են"')
swap(r'''"Determinant", 
            "and", 
            "eigenvectors", 
            "don't \\\\ care about the coordinate system"''', r'''"Որոշիչը",
            "և",
            "սեփական վեկտորները",
            "\\\\ կախված չեն կոորդինատային համակարգից"''')
swap('highlight_by_tex("Determinant", YELLOW)', 'highlight_by_tex("Որոշիչը", YELLOW)')
swap('highlight_by_tex("eigenvectors", MAROON_B)', 'highlight_by_tex("սեփական վեկտորները", MAROON_B)')
swap(r'''"What exactly do\\\\ you mean by ``space''?"''', r'"Իսկ կոնկրետ ի՞նչ է \\\\ նշանակում «տարածություն»"')

# Functions as vectors
swap(r'''"There are other\\\\",
            "vectorish",
            "things..."''', r'''"Կան նաև ուրիշ\\\\",
            "վեկտորանման",
            "բաներ..."''')
swap('highlight_by_tex("vectorish", YELLOW)', 'highlight_by_tex("վեկտորանման", YELLOW)')
swap('"...like", "functions"', '"...օրինակ՝", "ֆունկցիաները"')
swap('highlight_by_tex("functions", PINK)', 'highlight_by_tex("ֆունկցիաները", PINK)')
swap('"New function"', '"Նոր ֆունկցիա"')
swap('TextMobject("Vector", "addition")', 'TextMobject("Վեկտորների", "գումարում")')
swap('TextMobject("Vector", "scaling")', 'TextMobject("Սկալյարով", "բազմապատկում")')
swap('"Linear transformations"', '"Գծային ձևափոխություններ"', 4)
swap('"Null space"', '"Միջուկ"', 2)
swap('"Dot products"', '"Սկալյար արտադրյալներ"', 3)
swap('"Eigen-everything"', '"Ամեն «սեփական» բան"')
text("Are these the same as ``linear operators''?", r"Սրանք նույն \\\\ «գծային օպերատորնե՞րն» են")
swap('"Yup!"', '"Այո՛"')
swap('''"""
            What does it mean for
            a transformation of functions
            to be """, "linear", "?",''', r'''"Ի՞նչ է նշանակում, որ \\\\ ֆունկցիաների ձևափոխությունը \\\\ ", "գծային", " է",''')
swap('words.highlight_by_tex("linear", BLUE)', 'words.highlight_by_tex("գծային", BLUE)')

# Linearity
swap('"Formal definition of linearity"', '"Գծայնության ֆորմալ սահմանումը"')
swap(r'"\\text{Additivity: }"', r'"\\text{\\textarmenian{Ադիտիվություն՝ }}"')
swap(r'"\\text{Scaling: }"', r'"\\text{\\textarmenian{Համասեռություն՝ }}"')
swap(r'''"Linear transformations\\\\",
            "preserve",
            "addition and \\\\ scalar multiplication",''', r'''"Գծային ձևափոխությունները\\\\",
            "պահպանում են",
            "գումարումն ու \\\\ սկալյարով բազմապատկումը",''')
swap("            # words.scale(0.8)\n", "            words.scale(0.8)     # the longer labels would push the formulas under the speech bubble\n")
swap('highlight_by_tex("preserve", YELLOW)', 'highlight_by_tex("պահպանում են", YELLOW)')
swap('''"""Calc students subconsciously
            know that""",''', r'''"Մաթանալիզ անցածներն \\\\ ենթագիտակցորեն գիտեն, \\\\ որ",''')
swap('"is linear"', '"գծային է"')
swap('"Derivative is linear"', '"Ածանցումը գծային է"')

# The derivative as a matrix
text("Let's describe the derivative with a matrix", r"Նկարագրենք ածանցումը \\\\ մատրիցով")
swap('"Infinitely many"', '"Անվերջ շատ"')
swap('"Our current space: ", "All polynomials"', '"Մեր տարածությունը՝", "բոլոր բազմանդամները"')
swap(r'"Already written as \\\\ a linear combination"', r'"Արդեն գրված է որպես \\\\ գծային զուգակցություն"')
# Smaller: in the edit, formulas stand to the left of this heading
swap('TextMobject("Basis functions")', 'TextMobject("Հենքային ֆունկցիաներ").scale(0.75)')
swap(r'"Linear algebra \\\\ concepts"', r'"Գծային հանրահաշվի \\\\ հասկացություններ"')
swap(r'"Alternate names when \\\\ applied to functions"', r'"Այլ անվանումներ \\\\ ֆունկցիաների դեպքում"')
swap('"Eigenvectors"', '"Սեփական վեկտորներ"', 2)
swap('"Linear operators"', '"Գծային օպերատորներ"')
swap('"Inner products"', '"Ներքին արտադրյալներ"')
swap('"Eigenfunctions"', '"Սեփական ֆունկցիաներ"')

# Vector spaces and axioms
text("Wait...so how does this relate to what vectors really are?", r"Սպասեք... սա ի՞նչ կապ ունի \\\\ այն հարցի հետ, թե իրականում \\\\ ինչ են վեկտորները")
text("There are many different vector-ish things", r"Կան բազմաթիվ տարբեր \\\\ վեկտորանման բաներ")
swap('"You as a mathematician"', '"Դուք՝ որպես մաթեմատիկոս"')
swap(r'"Does this make any sense \\\\ for functions too?"', r'"Իսկ սա իմաստ ունի՞ \\\\ նաև ֆունկցիաների համար"')
swap('"Vector spaces"', '"Վեկտորական տարածություններ"')
# His code picks random vectors and numbers. These are the ones in his video
swap("2*np.random.random(n_vectors)+0.5,", "[1.03, 0.54, 2.22, 1.77, 2.04, 2.28, 1.93, 2.49, 1.64, 1.31],")
swap("""            VGroup(*[
                Matrix(np.random.randint(-9, 9, 2))
                for x in range(4)
            ])
            for x in range(3)
""", """            VGroup(*map(Matrix, column))
            for column in [
                [[4, 7], [8, -7], [-1, 8], [-1, -7]],
                [[-2, 5], [8, -6], [6, -6], [-2, 0]],
                [[-5, -5], [3, -1], [-8, -6], [-6, -8]],
            ]
""")
text("I don't want to think about all y'all's crazy vector spaces", r"Չեմ ուզում մտածել \\\\ ձեր բոլոր խելահեղ վեկտորական \\\\ տարածությունների մասին")
swap('TextMobject("Rules for vectors addition and scaling")', r'TextMobject("\\mbox{Վեկտորների գումարման և սկալյարով բազմապատկման կանոնները}").scale(0.85)')
swap(r'''"\\text{There is a vector }", "\\textbf{0}",
                "\\text{ such that }", "\\textbf{0}+", v_tex,
                "=", v_tex, "\\text{ for all }", v_tex''', r'''"\\text{\\textarmenian{Գոյություն ունի }}", "\\textbf{0}",
                "\\text{\\textarmenian{ վեկտոր, որ }}", "\\textbf{0}+", v_tex,
                "=", v_tex, "\\text{\\textarmenian{ ցանկացած }}", v_tex, "\\text{\\textarmenian{-ի համար}}"''')
swap(r'''"\\text{For every vector }", v_tex, 
                "\\text{ there is a vector }", "-", v_tex,
                "\\text{ so that }", v_tex''', r'''"\\text{\\textarmenian{Ցանկացած }}", v_tex,
                "\\text{\\textarmenian{ վեկտորի համար գոյություն ունի }}", "-", v_tex,
                "\\text{\\textarmenian{ վեկտոր, որ }}", v_tex''')
swap("""\"``Axioms''\"""", '"«Աքսիոմներ»"')
# "Axioms rules-of-nature are": the verb is the last part, so the names of the parts change places
swap('''axioms, are, rules_of_nature = words = TextMobject(
            "Axioms", "are", "rules of nature"
        )''', '''axioms, rules_of_nature, are = words = TextMobject(
            "Աքսիոմները", "բնության օրենքներ", "են"
        )''')
swap('"an interface"', '"ինտերֆեյս"')
swap(r'''"I don't have to worry", "\\\\ about that madness!"''', r'"Պետք չէ մտածել", "\\\\ այդ խելահեղության մասին"')
swap(r'"So long as I", "\\\\ work abstractly"', r'"Քանի դեռ աշխատում եմ", "\\\\ աբստրակտ հասկացություններով"')
text("All the textbooks I found are pretty abstract.", r"Իմ գտած բոլոր դասագրքերը \\\\ բավականին աբստրակտ են")
text("For each new concept, contemplate it for 2d space with grid lines...", r"Ամեն նոր հասկացություն \\\\ նախ դիտարկեք երկչափ \\\\ տարածության մեջ՝ ցանցով...")
swap(r'''"...then in some different\\\\",
            "context, like a function space"''', r'''"...հետո՝ այլ միջավայրում,\\\\",
            "օրինակ՝ ֆունկցիաների \\\\ տարածության մեջ"''')
swap(r'''"Only then should you\\\\",
            "think from the axioms"''', r'''"Միայն դրանից հետո\\\\",
            "անցեք աքսիոմներին"''')
swap('"So...what are vectors?"', '"Ուրեմն... ի՞նչ են վեկտորները"')
text("The form they take doesn't really matter", r"Թե ինչ տեսք ունեն, \\\\ իրականում կարևոր չէ")
swap('"What is ", "3", "?"', '"Ի՞նչ է ", "$3$", "-ը"')
text("I still recommend thinking concretely", r"Բայց խորհուրդ ենք տալիս \\\\ մտածել կոնկրետ օրինակներով")
swap(r'''"Abstractness", "is the price\\\\"
            "of", "generality"''', r'''"Աբստրակտությունն \\\\",
            "ընդհանրության", "գինն է"''')
swap('highlight_by_tex("Abstractness", YELLOW)', r'highlight_by_tex("Աբստրակտությունն \\\\", YELLOW)')
swap('highlight_by_tex("generality", BLUE)', 'highlight_by_tex("ընդհանրության", BLUE)')
swap('''"That's all for now!"''', '"Առայժմ այսքանը"')
swap(r'"Good luck with \\\\ your future learning!"', r'"Հաջողություն \\\\ հետագա ուսման մեջ"')

# Not a text, only a name in the code. Outside the scenes, so that check_hy.py does not take it for English on the screen
swap("class Student(PiCreature):", 'COLOR_KEY = "color"\n\nclass Student(PiCreature):')
swap('kwargs["color"] = kwargs.get("color", default_color)', "kwargs[COLOR_KEY] = kwargs.get(COLOR_KEY, default_color)")

# Two scenes of the video that are not in this file of his
code = code.rstrip() + r'''

class GridLinesRemainParallel(LinearTransformationScene):
    # From his chapter3.py, shown again at 5:32 and 14:10
    CONFIG = {
        "show_basis_vectors" : False,
    }
    def construct(self):
        self.dither()
        self.apply_transposed_matrix([[3, 0], [1, 2]])
        self.dither()
        words = TextMobject(
            "Կոորդինատային ցանցի գծերը մնում են \\\\",
            "զուգահեռ", "և", "միմյանցից հավասարահեռ"
        )
        words.highlight_by_tex("զուգահեռ", YELLOW)
        words.highlight_by_tex("միմյանցից հավասարահեռ", GREEN)
        words.add_background_rectangle()
        words.shift(-words.get_bottom())
        self.play(Write(words))
        self.dither()

class DerivativesOfBasisFunctions(Scene):
    # Never committed by him, rebuilt from the video, 10:33 - 11:00: he takes the derivative of each
    # basis function and puts its coordinates into the next column of the matrix
    def construct(self):
        title = TextMobject("Մեր տարածությունը՝", "բոլոր բազմանդամները")
        title.to_edge(UP)
        title[1].highlight(BLUE)
        heading = TextMobject("Հենքային ֆունկցիաներ").scale(0.75)
        heading.next_to(title, DOWN, buff = MED_BUFF)
        heading.to_edge(RIGHT)
        h_line = Line(ORIGIN, RIGHT).scale(heading.get_width())
        h_line.next_to(heading, DOWN)

        colors = [X_COLOR, Y_COLOR, Z_COLOR, MAROON_B]
        terms = VGroup(*map(TexMobject, ["1", "x", "x^2", "x^3"]))
        terms.arrange_submobjects(DOWN, buff = 0.75*LARGE_BUFF, aligned_edge = LEFT)
        terms.to_edge(RIGHT, buff = 2*MED_BUFF)
        dots = TexMobject("\\vdots")
        dots.next_to(terms, DOWN, buff = MED_BUFF, aligned_edge = LEFT)
        names = [TexMobject("b_%d(x)"%i, "=") for i in range(4)]
        for i in range(4):
            names[i].highlight(colors[i])
            terms[i].highlight(colors[i])
            names[i].next_to(terms[i], LEFT)
        for i in 2, 3:
            names[i].shift(SMALL_BUFF*DOWN)

        matrix = Matrix([
            ["?", "?", "?", "?", "\\cdots"]
            for i in range(4)
        ] + [
            ["\\vdots"]*4 + ["\\ddots"]
        ])
        matrix.shift(2*LEFT)
        entries = matrix.get_mob_matrix()
        last_col = VGroup(*entries[:,-1])
        last_col_top = last_col.get_top()
        last_col.arrange_submobjects(DOWN, buff = 0.83)
        last_col.move_to(last_col_top, aligned_edge = UP+RIGHT)
        for i in range(4):
            VGroup(*entries[i,:4]).highlight(YELLOW)
        equals = TexMobject("=")
        equals.next_to(matrix, LEFT)
        deriv = TexMobject("\\dfrac{d}{dx}")
        deriv.next_to(equals, LEFT)

        self.add(title, heading, h_line, terms, dots, matrix, equals, deriv)
        self.add(*names)
        self.dither(3)
        results = [
            ("0", [0, 0, 0, 0]),
            ("1", [1, 0, 0, 0]),
            ("2x", [0, 2, 0, 0]),
        ]
        for i, (result, coords) in enumerate(results):
            name, term, color = names[i], terms[i], colors[i]
            array = Matrix(coords)
            row = VGroup(
                deriv.copy(), name[0].copy(), TexMobject("="),
                deriv.copy(), TexMobject("("), term.copy(), TexMobject(")"),
                TexMobject("="), TexMobject(result), TexMobject("="), array
            )
            for part in row[7], row[8], row[9], array:
                part.highlight(color)
            row.arrange_submobjects()
            row.shift(deriv.get_center() - row[0].get_center())
            old_name, old_term, old_matrix = name.copy(), term.copy(), matrix.copy()
            small_matrix = matrix.copy().scale(0.35)
            small_matrix.to_corner(UP+LEFT)
            small_matrix.shift(0.7*DOWN)     # under the title, which is longer in Armenian
            small_matrix.fade()

            self.play(
                Transform(matrix, small_matrix),
                FadeOut(equals),
                Transform(name, VGroup(row[1], row[2])),
                Transform(term, row[5]),
                FadeIn(row[3]), FadeIn(row[4]), FadeIn(row[6])
            )
            self.play(Write(row[7]), Write(row[8]))
            self.play(FadeIn(row[9]), FadeIn(array))
            self.dither()
            array.generate_target()
            array.target.next_to(old_matrix, RIGHT, buff = LARGE_BUFF)
            self.play(
                Transform(matrix, old_matrix),
                FadeIn(equals),
                Transform(name, old_name),
                Transform(term, old_term),
                MoveToTarget(array),
                *[FadeOut(row[j]) for j in [3, 4, 6, 7, 8, 9]]
            )
            new_entries = [
                TexMobject(str(coord)).highlight(color).move_to(entry)
                for coord, entry in zip(coords, entries[:4,i])
            ]
            self.play(
                FadeOut(array),
                *[
                    Transform(entry, new_entry)
                    for entry, new_entry in zip(entries[:4,i], new_entries)
                ]
            )
            self.dither()
'''

# Newer numpy does not see a group of letters as a list
swap("VGroup(*np.array(poly)[[10, 7, 4, 1]])", "VGroup(*[poly[i] for i in (10, 7, 4, 1)])")
swap("VGroup(*np.array(poly_result)[[6, 3, 0]])", "VGroup(*[poly_result[i] for i in (6, 3, 0)])")

# Room for the longer words, seen in the draft of 2026-12-30
swap("            words.next_to(ORIGIN, RIGHT).to_edge(UP)\n        self.add(words1)", "            words.scale(0.85)\n            words.next_to(ORIGIN, RIGHT).to_edge(UP)\n        self.add(words1)")
swap("            concepts.arrange_submobjects(DOWN, buff = 2*MED_BUFF, aligned_edge = LEFT)", "            concepts.scale(0.85)\n            concepts.arrange_submobjects(DOWN, buff = 2*MED_BUFF, aligned_edge = LEFT)")
swap("        words.scale(0.85)     # three titles in one row", "        words.scale_to_fit_width(2*SPACE_WIDTH - 1)     # three titles in one row")
swap("սկալյարով բազմապատկման կանոնները}\").scale(0.85)", "սկալյարով բազմապատկման կանոնները}\").scale_to_fit_width(2*SPACE_WIDTH - 1)")
swap('"Մաթանալիզ անցածներն', '"\\\\small Մաթանալիզ անցածներն')

(HERE / "chapter11_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote chapter11_hy.py")
