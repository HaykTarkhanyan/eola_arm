class DeterminantTrick(Scene):
    def construct(self):
        v_terms, w_terms = [
            ["%s_%d"%(s, d) for d in range(1, 4)]
            for s in "v", "w"
        ]
        v = Matrix(v_terms)
        w = Matrix(w_terms)
        v.highlight(V_COLOR)
        w.highlight(W_COLOR)
        matrix = Matrix(np.array([
            [
                TexMobject("\\hat{%s}"%s)
                for s in "\\imath", "\\jmath", "k"
            ],
            list(v.get_entries().copy()),
            list(w.get_entries().copy()),
        ]).T)
        colors = [X_COLOR, Y_COLOR, Z_COLOR]
        col1, col2, col3 = it.starmap(Group, matrix.get_mob_matrix().T)
        i, j, k = col1
        v1, v2, v3 = col2
        w1, w2, w3 = col3
        ##Really should fix Matrix mobject...
        j.shift(0.1*UP)
        k.shift(0.2*UP)
        Group(v2, w2).shift(0.1*DOWN)
        Group(v3, w3).shift(0.2*DOWN)
        ##

        for color, entry in zip(colors, col1):
            entry.highlight(color)
        det_text = get_det_text(matrix)
        equals = TexMobject("=")
        equation = Group(
            v, TexMobject("\\times"), w,
            equals, Group(det_text, matrix)
        )
        equation.arrange_submobjects()

        self.add(*equation[:-2])
        self.dither()
        self.play(Write(matrix.get_brackets()))
        for col, vect in (col2, v), (col3, w):
            col.save_state()
            col.move_to(vect.get_entries())
            self.play(
                col.restore,
                path_arc = -np.pi/2,
            )
        for entry in col1:
            self.play(Write(entry))
        self.dither()
        self.play(*map(Write, [equals, det_text]))
        self.dither()

        disclaimer = TextMobject("$^*$ See ``Note on conventions'' in description")
        disclaimer.scale(0.7)
        disclaimer.highlight(RED)
        disclaimer.next_to(equation, DOWN)
        self.play(FadeIn(disclaimer))
        self.dither()
        self.play(FadeOut(disclaimer))

        circle = Circle()
        circle.stretch_to_fit_height(col1.get_height()+1)
        circle.stretch_to_fit_width(col1.get_width()+1)
        circle.move_to(col1)
        randy = Randolph()
        randy.scale(0.9)
        randy.to_corner()
        randy.to_edge(DOWN, buff = SMALL_BUFF)
        self.play(FadeIn(randy))
        self.play(
            randy.change_mode, "confused",
            ShowCreation(circle)
        )
        self.play(randy.look, RIGHT)
        self.dither()
        self.play(FadeOut(circle))

        self.play(
            equation.to_corner, UP+LEFT,
            ApplyFunction(
                lambda r : r.change_mode("plain").look(UP+RIGHT),
                randy
            )
        )
        quints = [
            (i, v2, w3, v3, w2),
            (j, v3, w1, v1, w3),
            (k, v1, w2, v2, w1),
        ]
        last_mob = None
        paren_sets = []
        for quint in quints:
            for mob in quint:
                mob.t = mob.copy()
                mob.save_state()
            basis = quint[0]
            basis.t.scale(1/0.8)
            lp, minus, rp = syms = Group(*map(TexMobject, "(-)"))
            term = Group(
                basis.t, lp,
                quint[1].t, quint[2].t, minus,
                quint[3].t, quint[4].t, rp
            )
            term.arrange_submobjects()
            if last_mob:
                plus = TexMobject("+")
                syms.add(plus)
                plus.next_to(term, LEFT, buff = MED_BUFF/2)
                term.add_to_back(plus)
                term.next_to(last_mob, RIGHT, buff = MED_BUFF/2)
            else:
                term.next_to(equation, DOWN, buff = MED_BUFF, aligned_edge = LEFT)
            last_mob = term
            self.play(*it.chain(*[
                [mob.scale_in_place, 1.2]
                for mob in quint
            ]))
            self.dither() 
            self.play(*[
                Transform(mob.copy(), mob.t) 
                for mob in quint
            ] + [
                mob.restore for mob in quint
            ] + [
                Write(syms)
            ], 
                run_time = 2
            )
            self.dither()
            paren_sets.append(Group(lp, rp))
        self.dither()
        self.play(randy.change_mode, "pondering")
        for parens in paren_sets:
            brace = Brace(parens)
            text = brace.get_text("Some number")
            text.scale_to_fit_width(brace.get_width())
            self.play(
                GrowFromCenter(brace),
                Write(text, run_time = 2)
            )
        self.dither()
