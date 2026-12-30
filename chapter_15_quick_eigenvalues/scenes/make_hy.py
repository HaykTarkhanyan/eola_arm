"""Build quick_eigen_hy.py from Grant's file. All wording lives here, so a changed translation is one line. Under 1 s.

Every swap must match the expected number of times, otherwise the script stops: a change can't get lost silently.
Run: python -I -X utf8 make_hy.py

This video was made with the ManimGL of May 2021, not with the library of 2016. Two things differ from the other chapters:
- Grant writes plain words with Text(), which goes through Pango and the font CMU Serif. That font has no Armenian letters, so our words are
  TexText(): LaTeX with the ArmTeX fonts, the same letters as in the other chapters. The size (font_size) means the same in both.
- The parts of a TexText are joined without a space between them, so the spaces are written out.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "quick_eigen_original.py").read_text(encoding="utf-8")

# Where the examples start in OUR video. Set it when the edit is finished and render ExamplesStart again
EXAMPLES_AT = "4{:}53"


def swap(old, new, count=1):
    global code
    found = code.count(old)
    if found != count:
        raise SystemExit(f"expected {count} match(es), found {found}: {old!r}")
    code = code.replace(old, new)


# Who the video is for
swap(r'''TexText("I'm assuming you know\\\\ what eigenvalues are.")''', r'TexText("Ենթադրում ենք, որ գիտեք, \\\\ թե ինչ են սեփական արժեքները")')
swap('Text("Not this!")', 'TexText("Ո՛չ այսպես")')
swap(r'''TexText("Examples start\\\\at", " 4:53")''', r'TexText("Օրինակները \\\\ սկսվում են ", "$' + EXAMPLES_AT + r'$", "-ին")')
swap("words[-1].set_color(YELLOW)\n        self.play(Write(words, run_time=1))", "words[1].set_color(YELLOW)\n        self.play(Write(words, run_time=1))")
swap('Text("Introduction", font_size=48)', 'TexText("Ներածություն", font_size=48)')
swap(r'TexText("The goal is\\\\rediscovery")', r'TexText("Նպատակն է \\\\ ինքնուրույն բացահայտել")')
swap('Text("Quick recap")', 'TexText("Արագ հիշենք")')
swap('Text("Quick review")', 'TexText("Արագ հիշենք")')

# He added these three labels over the picture in the edit
swap("        self.play(Write(array))\n        self.add(span_line, vector, array)\n", r'''        matrix_words = TexText("Գծային ձևափոխություն", font_size=40)
        matrix_words.next_to(mat_mob, DOWN)
        vector_words = TexText("Սեփական \\\\ վեկտոր", color=YELLOW, font_size=40)
        value_words = VGroup(TexText("Սեփական \\\\ արժեք", font_size=40), Tex("\\lambda", font_size=72))
        value_words.arrange(DOWN, buff=SMALL_BUFF)
        for words in matrix_words, vector_words, value_words:
            words.set_stroke(BLACK, 8, background=True)
        self.play(FadeIn(matrix_words))
        self.play(Write(array))
        self.add(span_line, vector, array)
''')
swap('''            path_arc=0,
        )
        self.wait()

        self.remove(mat_mob)
''', '''            path_arc=0,
        )
        vector_words.next_to(array, DOWN, SMALL_BUFF)
        value_words.next_to(two_times, LEFT, submobject_to_align=value_words[0])
        self.play(FadeIn(vector_words))
        self.wait()
        self.play(FadeIn(value_words))
        self.wait(2)

        self.remove(mat_mob)
''')

# From the definition to the determinant. "Scalar product" is a number times a vector here, not the dot product; words of chapter 14
# Two lines, or the left one touches the edge of the small picture the scene is shown in
swap('Text("Matrix product", ', r'TexText("Մատրիցով \\\\ բազմապատկում", ')
swap('Text("Scalar product", ', r'TexText("Սկալյարով \\\\ բազմապատկում", ')
swap('Text("Identity matrix", ', 'TexText("Միավոր մատրից", ')
swap('Text("Non-zero vector", ', 'TexText("Ոչ զրոյական վեկտոր", ')

# The usual computation
swap('Text("Find the eigenvalues of ", t2c={"eigenvalues": TEAL})',
     'TexText("Գտեք այս մատրիցի սեփական արժեքները՝", tex_to_color_map={"սեփական արժեքները": TEAL})')
# Also added in the edit
swap("        self.add(task)\n", '''        self.add(task)
        way = TexText("(ավանդական եղանակով)", font_size=40)
        way.next_to(task, DOWN, LARGE_BUFF)
        way.set_x(0)
        self.play(FadeIn(way))
        self.wait(2)
        self.play(FadeOut(way))
''')
# "of" + matrix: in Armenian the matrix comes first
swap('''            Text("Characteristic polynomial of", font_size=30, fill_color=BLUE),
            mat.copy()
''', '''            mat.copy(),
            TexText("մատրիցի բնութագրիչ բազմանդամը", font_size=30, fill_color=BLUE),
''')
swap(r"\\,=\\, \\text{roots}", r"\\,=\\, \\text{\\textarmenian{արմատներ}}")

# Three facts
swap('Text("Quick?", ', 'TexText("Արա՞գ", ')
swap(r'TexText("=", " $m$", "\\quad (mean)")', r'TexText("$=$", " $m$", "\\quad (միջին)")')
swap(r'TexText("=", " $p$", "\\quad (product)")', r'TexText("$=$", " $p$", "\\quad (արտադրյալ)")')
swap('''Text("(We'll get to this...)", ''', 'TexText("(Սրան դեռ կհասնենք...)", ')
swap(r"\\text{mean}", r"\\text{\\textarmenian{միջին}}", 2)

# Added in the edit, above the finished formula. The matrix of the second fact ends just above it
swap("        self.play(ShowCreation(rect))\n        self.wait()\n", '''        self.play(ShowCreation(rect))
        self.wait()
        words = TexText("Հեշտ է նորից արտածել", font_size=40)
        words.next_to(rect, UP, MED_SMALL_BUFF)
        self.play(FadeIn(words))
        self.wait(2)
        self.play(FadeOut(words))
        self.wait()
''')

# Area. In the video it says "Scale by", in his file "Stretch by". The line rises to the right, so a word after the number would run over it:
# the last part stands where Grant's number stood
swap(r'''Tex("\\text{Stretch by }", f"\\lambda_{i}", color=color, font_size=30)''',
     r'''Tex("\\text{\\textarmenian{Ձգում }}", f"\\lambda_{i}", "\\text{\\textarmenian{ անգամ}}", color=color, font_size=30)''')
swap("                index_of_submobject_to_align=1,\n", "                index_of_submobject_to_align=2,\n")

# Bubbles, and the words around the song
swap('randy, "Is that better?", ', 'randy, TexText("Սա ավելի լա՞վ է"), ')
swap(r'TexText("Outstanding\\\\channel")', r'TexText("Հիանալի \\\\ ալիք է")')
swap('Text("mean", color=WHITE)', 'TexText("միջին", color=WHITE)')
swap('Text("product", color=WHITE)', 'TexText("արտադրյալ", color=WHITE)')
swap('Text("plus", color=YELLOW)', 'TexText("գումարած", color=YELLOW)')
swap('Text("minus", color=YELLOW)', 'TexText("հանած", color=YELLOW)')
swap('Text("Same example from before")', 'TexText("Նորից նախորդ օրինակը")')

# "Try another!" was added in the edit, under the matrix of the second example
swap('''    matrix = [[3, 1], [4, 1]]

    def construct(self):
''', '''    matrix = [[3, 1], [4, 1]]
    words = None

    def construct(self):
''')
swap("    matrix = [[2, 7], [1, 8]]\n", '    matrix = [[2, 7], [1, 8]]\n    words = "Փորձեք ևս մեկը"\n')
swap("        self.add(mat)\n        self.wait()\n\n        mean_eq", '''        self.add(mat)
        if self.words:
            words = TexText(self.words, font_size=40)
            words.next_to(mat, DOWN, LARGE_BUFF)
            self.add(words)
        self.wait()

        mean_eq''')
swap("        self.play(FadeOut(diag_rects))\n\n        last_part", '''        self.play(FadeOut(diag_rects))
        if self.words:
            self.wait()
            self.play(FadeOut(words))

        last_part''')

# Pauli matrices. His file stops here with "name 'group' is not defined": a slip after the video was made
swap("        lhss, matrices = self.get_lhss_and_matrices(colors)\n\n        self.add(lhss)\n",
     "        lhss, matrices = group = self.get_lhss_and_matrices(colors)\n\n        self.add(lhss)\n")
swap('Text("Pauli spin matrices")', r'TexText("Պաուլիի սպինային \\\\ մատրիցներ")')
swap('            "Wait, why?",\n', '            TexText("Սպասեք, ինչո՞ւ"),\n')
swap('''TexText("Here's the thing...")''', 'TexText("Բանն այն է, որ...")')
# The third student changed twice in the same moment (bubble away, new pose). That crashes when the two poses are drawn with different
# numbers of points, as in our files of the poses. Now the bubble goes away with the new pose
swap('''            added_anims=[self.get_student_changes("sassy", "plain", "hesitant")],
''', '''            added_anims=[self.get_student_changes("sassy", "plain", None)],
            bubble_removal_kwargs={"target_mode": "hesitant"},
''')
swap(r'TexText("Somewhat\\\\self-defeating")', r'TexText("Օրինակը մի քիչ \\\\ ինքն իր դեմ է խոսում")')
swap(r'''TexText("There's still a\\\\good example here")''', r'TexText("Բայց այստեղ \\\\ լավ օրինակ կա")')
# Added in the edit
swap('''        self.play(TransformMatchingShapes(true_lhss.copy(), row1))
        self.wait()
''', '''        self.play(TransformMatchingShapes(true_lhss.copy(), row1))
        self.wait()
        words = TexText("Որո՞նք են սեփական արժեքները", font_size=40)
        words.next_to(row1, DOWN, MED_LARGE_BUFF)
        words.shift_onto_screen()
        self.play(FadeIn(words))
        self.wait(2)
        self.play(FadeOut(words))
''')
swap('Text("Already diagonal!", ', 'TexText("Արդեն անկյունագծային է", ')

# Quadratic formula
swap(r'TexText("takes less to\\\\remember than")', r'TexText("ավելի հեշտ է \\\\ հիշել, քան")')
# These two labels were added in the edit
swap("        self.play(FadeIn(form2, DOWN))\n        self.wait()\n", '''        self.play(FadeIn(form2, DOWN))
        self.wait()
        mean = TexText("միջին", color=MEAN_COLOR)
        mean.next_to(form1[0], DOWN, MED_LARGE_BUFF)
        product = TexText("արտադրյալ", color=PROD_COLOR)
        product.next_to(form1[-1], DOWN)
        product.match_y(mean)
        self.play(FadeIn(mean))
        self.play(FadeIn(product))
        self.wait()
''')
swap('TexText("Matrix")', 'TexText("Մատրից")')
swap(r'TexText("Characteristic\\\\polynomial")', r'TexText("Բնութագրիչ \\\\ բազմանդամ")')
swap('TexText("Eigenvalues")', 'TexText("Սեփական արժեքներ")')
swap(r'TexText("Never could\\\\have worked!")', r'TexText("Այսպես երբեք \\\\ չէր ստացվի")')

# The title at 6:50 is not in his file
code = code.rstrip() + r'''


class QuantumTitle(Scene):
    def construct(self):
        title = TexText("Օրինակ \\\\ քվանտային մեխանիկայից", font_size=72)
        self.play(Write(title, run_time=1))
        self.wait()
'''

(HERE / "quick_eigen_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote quick_eigen_hy.py")
