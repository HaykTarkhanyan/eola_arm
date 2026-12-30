"""Build cramer_hy.py from Grant's file. All wording lives here, so a changed translation is one line. Under 1 s.

Every swap must match the expected number of times, otherwise the script stops: a change can't get lost silently.
Run: python -I -X utf8 make_hy.py
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "cramer_original.py").read_text(encoding="utf-8")


def swap(old, new, count=1):
    global code
    found = code.count(old)
    if found != count:
        raise SystemExit(f"expected {count} match(es), found {found}: {old!r}")
    code = code.replace(old, new)


# --- The opening quote. The library reads the names as separate parts, so they get their colours ("Kramer" and "Cramer" are the same in Armenian)
swap('"Jerry": YELLOW', '"Ջերի": YELLOW')
swap('"Kramer": BLUE', '"Կրամեր": BLUE')
swap('"Jerry: Ah, you\'re crazy!"', '"Ջերի. Օ՜, դու խենթ ես։"')
swap(r'''                "Kramer:",
                "{} Am I? Or am I so sane that\\\\",
                "you just blew your mind?",''', r'''                "Կրամեր.",
                "{} Խե՞նթ եմ։ Թե՞ այնքան խելացի եմ, \\\\",
                "որ ուղեղդ պայթեց։",''')
swap('"Jerry: It\'s impossible!"', '"Ջերի. Սա անհնա՜ր է։"')
swap(r'''                "Kramer:", "{} Is it?! Or is it so possible\\\\",
                "your head is spinning like a top?",''', r'''                "Կրամեր.", "{} Անհնա՞ր է։ Թե՞ այնքան հնարավոր է, \\\\",
                "որ գլուխդ հոլի պես պտտվում է։",''')

# --- Before the main part
swap(r'"Let the computer \\\\ handle it"', r'"Թող համակարգիչը \\\\ հաշվի"')
# Fewer letters than in English: the library would write them in 1 s instead of 2
swap('rule_text = brace.get_text("``Cramer\'s rule\'\'")', 'rule_text = brace.get_text("«Կրամերի կանոն»")')
swap("            Write(rule_text),\n", "            Write(rule_text, run_time=2),\n")
swap('TextMobject("Prerequisites")', 'TextMobject("Ինչ է պետք նախապես իմանալ")')
swap(r'"words": "Not the most \\\\ computationally efficient"', r'"words": "Հաշվելու ամենաարդյունավետ \\\\ եղանակը չէ"')
swap('TextMobject("Gaussian Elimination")', 'TextMobject("Գաուսի մեթոդ")')
swap(r'"What?!?  Then why \\\\ learn it?"', r'"Ի՞նչ։ Էլ ինչո՞ւ \\\\ ենք սա սովորում"')

# --- Zero and nonzero determinant
swap('"No input lands here"', '"Ոչ մի վեկտոր չի գնում այստեղ"')
swap('"Many inputs lands here"', r'"Շատ վեկտորներ \\\\ են գնում այստեղ"')   # one line would cover the start of the vectors
swap('TextMobject("Input")', 'TextMobject("Մուտք")')
swap('TextMobject("Output")', 'TextMobject("Ելք")')

# --- Dot products and orthonormal matrices
swap(r'''"What's next is wrong, \\\\ but helpful"''', r'"Հաջորդ միտքը սխալ է, \\\\ բայց օգտակար"')
# One letter more than in English: without the time the library would write it in 2 s instead of 1
swap(r'''        "words": "Not at all \\\\ True",
        "word_height": 4,
''', r'''        "words": "Բոլորովին \\\\ ճիշտ չէ",
        "word_height": 4,
        "write_time": 1,
''')
swap('''        "word_height": 4,
        "opacity": 0.7,
''', '''        "word_height": 4,
        "opacity": 0.7,
        "write_time": 2,
''')
swap('''        words.set_width(FRAME_WIDTH - 2 * MED_LARGE_BUFF)
        self.play(Write(words))
''', '''        words.set_width(FRAME_WIDTH - 2 * MED_LARGE_BUFF)
        self.play(Write(words, run_time=self.write_time))
''')
swap(r'''            "\\text{If }",
''', r'''            "\\text{\\textarmenian{Եթե }}",
''')
swap(r'''            "\\text{ for all }", v_tex, "\\text{ and }", w_tex,
''', r'''            "\\text{\\textarmenian{ ցանկացած }}", v_tex, "\\text{\\textarmenian{ և }}", w_tex,
            "\\text{\\textarmenian{ վեկտորների համար}}",
''')
# As wide as the frame otherwise
swap('''        bottom_words = TextMobject(
            "$T$", "is",''', '''        top_words.scale(0.9)
        bottom_words = TextMobject(
            "$T$", "is",''')
swap('''            "$T$", "is", "``Orthonormal\'\'"
''', '''            "ապա $T$-ն", "«օրթոնորմալ»", "է"
''')
swap('set_color_by_tex("Orthonormal", BLUE)', 'set_color_by_tex("«օրթոնորմալ»", BLUE)')
swap('TextMobject("Orthonormal")', 'TextMobject("Օրթոնորմալ")')
# Two lines: next to the tip of the vector there are 5 units up to the edge. The second place is prepared by Grant but never shown
swap('TextMobject("Mystery input vector")', r'TextMobject("Անհայտ \\\\ մուտքային վեկտոր")', 2)
swap(r'"But that\'s a super \\\\ specific case"'.replace("\\'", "'"), r'"Բայց դա շատ \\\\ մասնավոր դեպք է"')
# Four narrow lines: three wide ones would push the bubble over the small picture on the left
swap(r'''            "Now ask about \\\\ other geometric \\\\ views of",
            "$x$", "and", "$y$"
        )
''', r'''            "Հիմա փնտրենք \\\\ ", "$x$", "-ի և~", "$y$",
            "-ի ուրիշ \\\\ երկրաչափական \\\\ մեկնաբանություն",
            arg_separator=""
        )
        teacher_words.scale(0.85)
''')

# --- Areas. The Armenian "area" is more than twice as long as the English one, and the picture has little room for it:
# matrix and equation on the left, vector labels on the right, the first column below. So the words are a bit smaller and 0.5 further to
# the right, and "signed" stands above "area" instead of before it
WORDS, SCALED_BY = 0.85, 1.15
swap(r'"\\text{Area}", "=", "1", "\\times",', r'"\\text{\\textarmenian{Մակերեսը}}", "=", "1", "\\times",')
# Yellow comes last: the library colours every part that contains the letter, and there is an "x" in "\text"
swap('''            "Area": YELLOW,
            "x": X_COLOR,
            "y": Y_COLOR,
''', '''            "x": X_COLOR,
            "y": Y_COLOR,
            "Մակերեսը": YELLOW,
''')
swap('''        area_words.next_to(
            area_arrow.get_start(), UL, SMALL_BUFF,
            submobject_to_align=area_words[0]
        )
''', f'''        area_words.scale({WORDS})
        area_words.next_to(
            area_arrow.get_start(), UL, SMALL_BUFF,
            submobject_to_align=area_words[0]
        )
        area_words.shift(0.5 * RIGHT)
''')
swap("area_arrow_direction = 1.5 * DOWN + RIGHT if self.index == 0 else DR", "area_arrow_direction = 1.45 * DOWN + RIGHT if self.index == 0 else DR")
swap(r'"Run with \\\\ me here..."', r'"Մի քիչ \\\\ համբերեք..."')
swap('''        signed = TextMobject("Signed")
        signed.match_color(area_words[0])
        signed.next_to(area_words, LEFT)
''', f'''        signed = TextMobject("Նշանով")
        signed.scale({WORDS})
        signed.match_color(area_words[0])
        signed.next_to(area_words[0], UP, SMALL_BUFF)
''')
swap('''            area_words.rect.stretch_to_fit_width, area_words.get_width(),
            {"about_edge": RIGHT},
''', '''            area_words.rect.stretch_to_fit_height, area_words.get_height(),
            {"about_edge": DOWN},
''')
swap('''            area_words.rect.stretch_to_fit_width, self.area_words[1:].get_width(),
            {"about_edge": RIGHT},
''', '''            area_words.rect.stretch_to_fit_height, self.area_words[1:].get_height(),
            {"about_edge": DOWN},
''')
swap('        apply_words = TextMobject("Apply")\n', '        apply_words = TextMobject("Կիրառենք")\n        apply_words.scale(0.8)\n')
# "det" is found by its text later, so it stays a part of its own
swap(r'TextMobject("All areas get scaled by", "$\\det(A)$")', r'''TextMobject(
            "Բոլոր մակերեսները բազմապատկվում են~", "$\\det(A)$", "-ով",
            arg_separator=""
        )''')
swap("        area_scale_words.scale(1.5)\n", f"        area_scale_words.scale({SCALED_BY})\n")
swap("        det_A.target.scale(1.0 / 1.5)\n", f"        det_A.target.scale({WORDS} / {SCALED_BY})\n")
# The equation below keeps its English size and its right end, because he shows a calculation next to it later (10:19)
swap('''        h_line = Line(LEFT, RIGHT).match_width(det)
''', f'''        for part in equals, det, coord:
            part.target.scale(1 / {WORDS})
        area.target.scale(0.95)
        h_line = Line(LEFT, RIGHT).set_width(max(area.target.get_width(), det.target.get_width()))
''')
swap("        coord_equation.to_edge(LEFT)\n", "        coord_equation.to_edge(LEFT, buff=MED_SMALL_BUFF)\n")

# --- The end
swap('TextMobject("``Cramer\'s Rule\'\'")', 'TextMobject("«Կրամերի կանոն»")')
swap('''        words.add_background_rectangle()
        self.play(Write(words))
        self.wait()


class CramersYEvaluation''', '''        words.add_background_rectangle()
        self.play(Write(words, run_time=2))
        self.wait()


class CramersYEvaluation''')
swap('brace.get_text("Mystery input")', 'brace.get_text("Անհայտ մուտք")')
swap(r'"Try thinking \\\\ it through!"', r'"Փորձեք \\\\ ինքներդ \\\\ մտածել"')   # three lines, or the bubble covers the picture on the left
swap(r'"Are you pausing \\\\ and pondering?"', r'"Դադար տվե՞լ եք, \\\\ մտածո՞ւմ եք"')

# --- Not translation. Most scenes were made in April 2018, with an older library than the one of March 2019.
# Transform(a, b).update(1) without begin() is an AttributeError now; become() does the same. Grant changed two other places in the same way
swap("            Transform(brace_group, new_group).update(1)\n", "            brace_group.become(new_group)\n")
swap("ip, lambda m: Transform(m, self.get_input_parallelogram(input_vect_mob)).update(1)", "ip, lambda m: m.become(self.get_input_parallelogram(input_vect_mob))")

# The second student speaks in his video. The library's default was the second one then and is the third one now
swap('''            target_mode="sassy",
            added_anims=[self.teacher.change, "guilty"]
''', '''            student_index=1,
            target_mode="sassy",
            added_anims=[self.teacher.change, "guilty"]
''')

# "det" beside these matrices has the size of the other letters in his video. The public library makes it twice as big (2 is its default),
# and then the equation is too wide for the calculation that follows it
swap("denom_det_text = get_det_text(matrix_mobject_copy)", "denom_det_text = get_det_text(matrix_mobject_copy, initial_scale_factor=1)")
swap("num_det_text = get_det_text(top_matrix_mobject)", "num_det_text = get_det_text(top_matrix_mobject, initial_scale_factor=1)")

(HERE / "cramer_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote cramer_hy.py")
