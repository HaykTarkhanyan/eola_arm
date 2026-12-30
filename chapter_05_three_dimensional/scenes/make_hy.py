"""Build footnote_hy.py from Grant's file. All wording lives here, so a changed translation is one line. Under 1 s.

The wording is the team's, read from their finished clips (drive_2/Chapter 5/animations), which are newer than their code.
Every swap must match the expected number of times, otherwise the script stops: a change can't get lost silently.
Run: python -I -X utf8 make_hy.py
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "footnote_original.py").read_text(encoding="utf-8")


def swap(old, new, count=1):
    global code
    found = code.count(old)
    if found != count:
        raise SystemExit(f"expected {count} match(es), found {found}: {old!r}")
    code = code.replace(old, new)


# Python 2 needs the coding line. Armenian strings stay plain "...", not u"...": this manim refuses unicode strings.
code = "#!/usr/bin/env python2\n# -*- coding: utf-8 -*-\n" + code

swap(r'"Lisa:"', r'"Լիզա."')
swap(r'''"Well, where's my dad?\\\\ \\\\"''', r'"Բա որտե՞ղ է հայրս։\\\\ \\\\"')
swap(r'"Frink:"', r'"Ֆրինք."')
swap('''"""Well, it should be obvious to even the most 
            dimwitted individual who holds an advanced degree 
            in hyperbolic topology that Homer Simpson has stumbled
            into...(dramatic pause)..."""''',
     '''"""Դե, ինչպես պարզ է հիպերբոլական տոպոլոգիայից
            գիտական աստիճան ունեցող անգամ ամենաթանձրամիտ
            անձնավորությանը, Հոմըր Սիմփսընը հայտնվել է...
            (դրամատիկ դադար)..."""''')
swap(r'"the third dimension."', r'"եռաչափ տարածությունում։"')

swap(r'"Quick footnote here..."', r'"Մի փոքրիկ ծանոթագրություն..."')
swap(r'"Peak outside flatland"', r'"Դուրս գանք հարթությունից"')
swap(r'"Three-dimensional transformation"', r'"Երեք չափանի ձևափոխություն"')
swap(r'TextMobject("Input")', r'TextMobject("Մուտք")', 2)
swap(r'TextMobject("Output")', r'TextMobject("Ելք")', 2)
swap(r'"Transformation"', r'"Ձևափոխություն"')
swap(r'"Input vector"', r'"Սկզբնական վեկտոր"')
swap(r'"Output vector"', r'"Ստացված վեկտոր"')
swap(r'"First transformation"', r'"Առաջին ձևափոխություն"')
swap(r'"Second transformation"', r'"Երկրորդ ձևափոխություն"')
# Random in Grant's file. These are the numbers in his video, where they also stand next to the 3D footage
swap("np.random.random_integers(-5, 5, (3, 3))", "np.array([[0, -2, 2], [5, 1, 5], [1, 4, -1]])")
swap(r'"Computer graphics"', r'"Համակարգչային գրաֆիկա"')
swap(r'"Robotics"', r'"Ռոբոտաշինություն"')
swap('''"""
            Next video: The determinant
        """''', r'"Հաջորդ տեսանյութը. «Որոշիչ»"')

# Two scenes of this video come from Grant's other files: the end of show_composition in chapter4.py (0:37 - 0:43)
# and NameDeterminant from chapter5.py, shown inside the frame of NextVideo (4:32 - 4:45).
code = code.rstrip() + '''

class CompositionOfRotationAndShear(LinearTransformationScene):
    CONFIG = {
        "foreground_plane_kwargs" : {
            "x_radius" : SPACE_WIDTH,
            "y_radius" : 2*SPACE_WIDTH,
            "secondary_line_ratio" : 0
        },
    }
    def construct(self):
        self.setup()
        words = TextMobject([
            "Պտույտի",
            "և",
            "շեղման",
            "«համադրություն»"
        ])
        words.split()[0].highlight(YELLOW)
        words.split()[2].highlight(PINK)
        words.split()[3].submobject_gradient_highlight(YELLOW, PINK)
        words.add_background_rectangle()
        words.to_edge(UP)

        self.apply_transposed_matrix([[0, 1], [-1, 0]], run_time = 2)
        self.apply_transposed_matrix([[1, 0], [1, 1]], run_time = 2)
        self.play(
            ApplyMethod(self.plane.fade),
            Write(words),
            Animation(self.i_hat),
            Animation(self.j_hat),
        )
        self.dither()

def get_det_text(matrix, determinant = None):
    parens = TexMobject(["(", ")"])
    parens.scale(2)
    parens.stretch_to_fit_height(matrix.get_height())
    l_paren, r_paren = parens.split()
    l_paren.next_to(matrix, LEFT, buff = 0.1)
    r_paren.next_to(matrix, RIGHT, buff = 0.1)
    det = TextMobject("\\\\textenglish{det}").next_to(l_paren, LEFT, buff = 0.1)
    det.add_background_rectangle()
    det_text = VMobject(det, l_paren, r_paren)
    if determinant is not None:
        eq = TexMobject("=")
        eq.next_to(r_paren, RIGHT, buff = 0.1)
        result = TexMobject(str(determinant))
        result.next_to(eq, RIGHT, buff = 0.2)
        det_text.add(eq, result)
    return det_text

'''
chapter6 = (HERE / "name_determinant_original.py").read_text(encoding="utf-8")
for old, new in [('["The", "``determinant\'\'", "of a transformation"]', 'TextMobject(*["Ձևափոխության", "«որոշիչը»"])'),
                 # Part 0 is the black background, 1 and 2 are the two words
                 ('self.title.split()[1].split()[1].highlight(YELLOW)', 'self.title.split()[2].highlight(YELLOW)')]:
    if chapter6.count(old) != 1:
        raise SystemExit(f"not found once: {old!r}")
    chapter6 = chapter6.replace(old, new)
code += chapter6

# This commit of the library breaks on TextMobject([a, b]); TextMobject(*[a, b]) works
for name in "TextMobject", "TexMobject":
    code = code.replace(name + "([", name + "(*[")

(HERE / "footnote_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote footnote_hy.py")
