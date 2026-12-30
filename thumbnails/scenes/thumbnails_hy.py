#!/usr/bin/env python2
# -*- coding: utf-8 -*-
# Armenian thumbnails, drawn like Grant's. 6, 7, 13 and 14 come from his thumbnails.py (thumbnails_original.py), the others are measured from
# his pictures on YouTube. 5, 10 and 11 are only the words here: make_png.py lays them over a frame of the video.
from mobject.tex_mobject import TexMobject
from mobject import Mobject
from mobject.vectorized_mobject import *
from animation.animation import Animation
from animation.transform import *
from animation.simple_animations import *
from topics.geometry import *
from topics.characters import *
from topics.functions import *
from topics.number_line import *
from topics.numerals import *
from scene import Scene
from mobject.svg_mobject import *
from mobject.tex_mobject import *

from eola.matrix import *
from eola.two_d_space import *
from eola.chapter9 import Jennifer, You

def get_title(*lines, **kwargs):
    title = VGroup(*[
        line if isinstance(line, TextMobject) else TextMobject(line)
        for line in lines
    ])
    for line in title.split():
        line.scale(kwargs.get("scale", 2.5))
    title.arrange_submobjects(DOWN, buff = kwargs.get("buff", 0.4))
    if title.get_width() > 13:
        title.scale_to_fit_width(13)
    title.to_edge(UP, buff = kwargs.get("edge", 0.4))
    if kwargs.get("background", True):
        for line in title.split():
            line.add_background_rectangle()
    return title

class Thumb05(Scene):
    def construct(self):
        self.add(get_title("Եռաչափ", "ձևափոխություններ", background = False))

class Thumb06(LinearTransformationScene):
    def construct(self):
        self.plane.fade()
        self.add_unit_square()
        self.plane.set_stroke(width = 6)
        VMobject(self.i_hat, self.j_hat).set_stroke(width = 10)
        self.square.set_fill(YELLOW, opacity = 0.7)
        self.square.set_stroke(width = 0)
        self.apply_transposed_matrix(self.t_matrix, run_time = 0)
        self.add(get_title("Որոշիչ", scale = 3))

class Thumb07(LinearTransformationScene):
    CONFIG = {
        "include_background_plane" : False,
        "t_matrix" : [[3, 1], [2, -1]]
    }
    def construct(self):
        self.plane.fade()
        for mob in self.get_mobjects():
            mob.set_stroke(width = 6)
        self.apply_transposed_matrix(self.t_matrix, run_time = 0)
        title = get_title("Հակադարձ մատրիցներ", "Ռանգ", "Միջուկ", buff = 0.7)
        title.center()
        self.add(title)

class Thumb08(Scene):
    def construct(self):
        matrix = Matrix([[3, 1], [4, 1], [5, 9]])
        matrix.scale_to_fit_height(4.9)
        matrix.shift(0.7*DOWN)
        self.add(matrix, get_title("Ոչ քառակուսի մատրիցներ"))

class Thumb09(Scene):
    def construct(self):
        plane = NumberPlane(x_radius = 2*SPACE_WIDTH, y_radius = 2*SPACE_HEIGHT)
        plane.fade(0.6)
        v, w = np.array([4., 1, 0]), np.array([2., -1, 0])
        proj = v*np.dot(v, w)/float(np.dot(v, v))
        line = Line(-3*v, 3*v, color = WHITE)
        v_arrow = Vector(v, color = YELLOW)
        w_arrow = Vector(w, color = MAROON_B).fade(0.4)
        proj_arrow = Vector(proj, color = MAROON_B)
        drop = Line(w, proj, color = GREY)
        for mob in v_arrow, w_arrow, proj_arrow:
            mob.set_stroke(width = 6)
        v_label = TexMobject("\\vec{\\textbf{v}}").highlight(YELLOW)
        v_label.next_to(v, DOWN+RIGHT, buff = 0.1)
        w_label = TexMobject("\\vec{\\textbf{w}}").highlight(MAROON_B)
        w_label.next_to(w, DOWN, buff = 0.15)
        everything = VGroup(plane, line, w_arrow, v_arrow, drop, proj_arrow, v_label, w_label)
        everything.scale(1.345)
        everything.shift(2.32*LEFT+0.95*DOWN)
        self.add(*everything.split())
        self.add(get_title("Սկալյար արտադրյալ", "Երկակիություն"))

class Thumb10(Scene):
    def construct(self):
        self.add(get_title("Վեկտորական արտադրյալ", background = False))

class Thumb11(Scene):
    def construct(self):
        self.add(get_title("Վեկտորական արտադրյալը", "որպես ձևափոխություն", background = False))

class Thumb12(LinearTransformationScene):
    CONFIG = {
        "t_matrix" : [[2, -0.5], [1, 2]],
        "foreground_plane_kwargs" : {
            "x_radius" : 2*SPACE_WIDTH,
            "y_radius" : 2*SPACE_WIDTH,
            "secondary_line_ratio" : 0
        },
        "background_plane_kwargs" : {
            "color" : GREY,
            "secondary_color" : DARK_GREY,
            "axes_color" : "#BBBBBB",
            "y_radius" : 2*SPACE_HEIGHT,
        },
    }
    def construct(self):
        self.apply_transposed_matrix(self.t_matrix, run_time = 0)
        i_end, p_end = np.array([2, -0.5, 0]), np.array([3.5, 2.5, 0])
        area = Polygon(ORIGIN, i_end, i_end+p_end, p_end)
        area.set_stroke(YELLOW, width = 3)
        area.set_fill(YELLOW, opacity = 0.7)
        p_arrow = Vector(p_end, color = MAROON_B)
        for mob in self.i_hat, self.j_hat, p_arrow:
            mob.set_stroke(width = 8)
        self.add(area, self.i_hat, self.j_hat, p_arrow)
        VGroup(*self.get_mobjects()).shift(DOWN)
        self.add(get_title("Կրամերի կանոն"))

class Thumb13(Scene):
    def construct(self):
        you = You()
        jenny = Jennifer()
        you.change_mode("erm")
        jenny.change_mode("speaking")
        you.shift(LEFT)
        jenny.shift(2*RIGHT)

        vector = Vector([3, 2])
        vector.center().shift(2*DOWN)
        vector.set_stroke(width = 8)
        vector.tip.scale_in_place(2)

        you.coords = Matrix([3, 2])
        jenny.coords = Matrix(["5/3", "1/3"])
        for pi in jenny, you:
            pi.bubble = pi.get_bubble("speech", width = 3, height = 3)
            if pi is you:
                pi.bubble.shift(MED_BUFF*RIGHT)
            else:
                pi.coords.scale(0.8)
                pi.bubble.shift(MED_BUFF*LEFT)
            pi.bubble.add_content(pi.coords)
            pi.add(pi.bubble, pi.coords)
            pi.look_at(vector)

        self.add(you, jenny, vector)
        self.add(get_title("Հենքի փոփոխություն", background = False, edge = 0.3))

class Thumb14(LinearTransformationScene):
    CONFIG = {
        "foreground_plane_kwargs" : {
            "x_radius" : 2*SPACE_WIDTH,
            "y_radius" : 2*SPACE_HEIGHT,
            "secondary_line_ratio" : 1

        },
        "include_background_plane" : False,
    }
    def construct(self):
        v_tex = "\\vec{\\textbf{v}}"
        eq = TexMobject("A", v_tex, "=", "\\lambda", v_tex)
        eq.highlight_by_tex(v_tex, YELLOW)
        eq.highlight_by_tex("\\lambda", MAROON_B)
        eq.scale(3)
        eq.add_background_rectangle()
        eq.shift(2*DOWN)

        vectors = TextMobject("Սեփական", "վեկտորներ")
        values = TextMobject("Սեփական", "արժեքներ")
        vectors[0].highlight(YELLOW)
        values[0].highlight(MAROON_B)
        title = get_title(vectors, values)

        self.add_vector([-1, 1], color = YELLOW, animate = False)
        self.apply_transposed_matrix([[3, 0], [1, 2]])
        self.plane.fade()
        self.remove(self.j_hat)
        self.add(eq, title)
        self.dither(2)

class Thumb16(Scene):
    def construct(self):
        f = lambda x : (x**3 - 9*x)/20.
        g = lambda x : -(x**2)/8.+1
        axes = VGroup(NumberLine(x_min = -7, x_max = 7), Line(3*DOWN, 1.2*UP))
        for y in -2, -1, 1:
            axes.add(Line(y*UP+0.1*LEFT, y*UP+0.1*RIGHT))
        graph = FunctionGraph(lambda x : f(x)+g(x), x_min = -4, x_max = 4, color = PINK)
        everything = VGroup(axes, graph)
        for x in np.linspace(-4, 4, 20):
            first = Line(x*RIGHT, x*RIGHT+f(x)*UP, color = RED)
            second = Line(x*RIGHT+f(x)*UP, x*RIGHT+(f(x)+g(x))*UP, color = YELLOW)
            if f(x)*g(x) < 0:
                second.shift(0.03*RIGHT)
            dot = Dot(x*RIGHT+(f(x)+g(x))*UP, radius = 0.05, color = PINK)
            everything.add(first, second, dot)
        everything.scale(1.11)
        everything.shift(1.2*DOWN)
        self.add(*everything.split())
        self.add(get_title("Աբստրակտ վեկտորական", "տարածություններ"))
