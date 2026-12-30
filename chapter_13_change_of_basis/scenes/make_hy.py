"""Build chapter9_hy.py from Grant's file. All wording lives here, so a changed translation is one line. Under 1 s.

Every swap must match the expected number of times, otherwise the script stops: a change can't get lost silently.
Run: python -I -X utf8 make_hy.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "chapter9_original.py").read_text(encoding="utf-8")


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

# Opening quote. In Armenian "different things" comes before "the same name"; the colours stay with the words
swap(r'''"\\centering ``Mathematics is the art of giving the \\\\",
            "same name ",
            "to ",
            "different things",
            ".''",''', r'''"\\centering «Մաթեմատիկան",
            "տարբեր բաներին \\\\",
            "նույն անունը",
            "տալու արվեստն է»։",''')
swap('highlight_by_tex("same name ", BLUE)', 'highlight_by_tex("նույն անունը", BLUE)')
swap('highlight_by_tex("different things", MAROON_B)', r'highlight_by_tex("տարբեր բաներին \\\\", MAROON_B)')
swap(r'''"-Henri Poincar\\'e."''', '"-Անրի Պուանկարե"')

# Coordinates as scalars
swap(r'"Think of coordinates \\\\ as", "scalars"', r'"Կոորդինատները դիտարկենք \\\\ որպես", "սկալյարներ"')
swap('highlight_by_tex("scalars", YELLOW)', 'highlight_by_tex("սկալյարներ", YELLOW)')
swap('"Implicit assumptions"', '"Լռելյայն ենթադրություններ"')
swap('"-First coordinate"', '"-Առաջին կոորդինատ"')
swap('"-Second coordinate"', '"-Երկրորդ կոորդինատ"')
swap('"-Unit of distance"', '"-Երկարության միավոր"')
swap("""\"``Coordinate system''\"""", '"«Կոորդինատային համակարգ»"')
swap("""\"``Basis vectors''\"""", '"«Հենքային վեկտորներ»"')
text(r"\\centering What if we used different basis vectors", r"\\centering Իսկ ի՞նչ, եթե ընտրեինք \\\\ այլ հենքային վեկտորներ")

# Jennifer
swap('TextMobject("Jennifer")', 'TextMobject("Ջենիֆեր")')
swap('"Alternate basis vectors"', '"Այլ հենքային վեկտորներ"')
swap('"Different languages"', '"Տարբեր լեզուներ"')
swap('"Looks to be"', '"Կարծես՝"')
swap('''"Non, c'est"''', r'''"\\textenglish{%s}"%"Non, c'est"''')      # stays French, that is the joke
text(r"\\centering The grid is just a construct", r"\\centering Ցանցն ընդամենը \\\\ պայմանականություն է")
swap('"Space has no grid"', '"Տարածությունը ցանց չունի"')
text("This grid is also just a construct", r"Այս ցանցն էլ է \\\\ պայմանականություն")
swap('"Origin"', '"Սկզբնակետ"')

# Translating vectors
swap(r'"\\centering How do you translate \\\\ between coordinate systems?"',
     r'"\\small \\centering Ինչպե՞ս թարգմանել \\\\ մի կոորդինատային \\\\ համակարգից մյուսը"')
text("You've all watched chapter 3, right?", r"Երրորդ մասը \\\\ բոլորդ նայել եք, չէ՞")
# Two lines: one line would run into Jennifer's bubble
swap('"How", "we", "think of"', r'"\\centering Ինչպես ենք", "մենք \\\\", "պատկերացնում"')
swap('"How", "Jennifer", "thinks of"', r'"\\centering Ինչպես է", "Ջենիֆերը \\\\", "պատկերացնում"')
swap('''TextMobject("Jennifer's grid")''', 'TextMobject("Ջենիֆերի ցանցը")')
swap('"Our grid"', '"Մեր ցանցը"')
swap('''TextMobject("Jennifer's language")''', 'TextMobject("Ջենիֆերի լեզուն")')
swap('"Our language"', '"Մեր լեզուն"')
swap('TextMobject("Inverse")', 'TextMobject("Հակադարձ")')
text("What about the other way around?", r"Իսկ հակառակ \\\\ ուղղությա՞մբ")
swap('get_text("Inverse")', 'get_text("Հակադարձ")')
text(r"\\centering Inverse change of basis matrix", r"\\centering Հենքի փոփոխության \\\\ մատրիցի հակադարձը")
text(r"\\centering Written in our language", r"\\centering Գրված է \\\\ մեր լեզվով")
text(r"\\centering Same vector in her language", r"\\centering Նույն վեկտորը \\\\ նրա լեզվով")
swap('''"So that's translation"''', r'"\\centering Ահա այսպես \\\\ ենք թարգմանում"')
text("Jennifer's basis vectors, written in our coordinates", r"Ջենիֆերի հենքային վեկտորները՝ \\\\ գրված մեր կոորդինատներով")
swap('"Vector in her coordinates"', '"Վեկտորը նրա կոորդինատներով"')
swap(r'"Same vector in\\\\ our coordinates"', r'"Նույն վեկտորը\\\\ մեր կոորդինատներով"')

# Translating a matrix
text(r"\\centering Vectors aren't the only thing with coordinates", r"\\centering Միայն վեկտորները չեն, \\\\ որ ունեն կոորդինատներ")
swap('"Prerequisites"', '"Ինչ է պետք նախապես իմանալ"')
swap('"Linear transformations"', '"Գծային ձևափոխություններ"')
swap('"Matrix multiplication"', '"Մատրիցների բազմապատկում"')
swap(r'"$90^\\circ$ rotation"', r'"$90^\\circ$-ով պտույտ"')
swap(r'''"Follow", "our choice",
            "\\\\ of basis vectors"''', r'''"Հետևում ենք", "մեր ընտրած",
            "\\\\ հենքային վեկտորներին"''')
swap('highlight_by_tex("our choice", YELLOW)', 'highlight_by_tex("մեր ընտրած", YELLOW)')
swap(r'''"Record using \\\\",
            "our coordinates"''', r'''"Գրանցում ենք \\\\",
            "մեր կոորդինատներով"''')
swap('highlight_by_tex("our coordinates", YELLOW)', 'highlight_by_tex("մեր կոորդինատներով", YELLOW)')
swap('"Translate columns of"', '"Թարգմանենք սյունե՞րը"')
swap(r'''"\\centering Those columns still \\\\ represent ",
            "our basis", ", not ", "hers",''', r'''"\\centering Այդ սյուները դեռ \\\\ ",
            "մեր հենքն", " են ներկայացնում, \\\\ ոչ թե ", "նրանը",''')
swap('highlight_by_tex("our basis", BLUE)', 'highlight_by_tex("մեր հենքն", BLUE)')
swap('highlight_by_tex("hers", MAROON_B)', 'highlight_by_tex("նրանը", MAROON_B)')
swap(r'''("Vector in \\\\", "Jennifer's language")''', r'("Վեկտորը \\\\", "Ջենիֆերի լեզվով")')
swap(r'("Change of basis \\\\", "matrix")', r'("Հենքի փոփոխության \\\\", "մատրից")')
swap(r'("Same vector \\\\", "in", "our", "language")', r'("Նույն վեկտորը \\\\", "մեր", "լեզվով")')
swap(r'("Transformation matrix \\\\", "in", "our", "language")', r'("Ձևափոխության մատրիցը \\\\", "մեր", "լեզվով")')
swap(r'("Transformed vector \\\\", "in", "our", "language")', r'("Ձևափոխված վեկտորը \\\\", "մեր", "լեզվով")')
swap(r'("Inverse \\\\", "change of basis \\\\", "matrix")', r'("Հենքի փոփոխության \\\\", "մատրիցի հակադարձը")')
swap(r'("Transformed vector \\\\", "in", "her", "language")', r'("Ձևափոխված վեկտորը \\\\", "նրա", "լեզվով")')
swap(r'("Transformation matrix \\\\", "in", "her", "language")', r'("Ձևափոխության մատրիցը \\\\", "նրա", "լեզվով")')
swap('text.highlight_by_tex("our", BLUE)', 'text.highlight_by_tex("մեր", BLUE)')
swap('text.highlight_by_tex("her", MAROON_B)', 'text.highlight_by_tex("նրա", MAROON_B)')
# The first matrix stands at the left edge, its longer Armenian label would leave the picture
swap("            brace.put_at_tip(text)\n", "            brace.put_at_tip(text)\n            text.shift_onto_screen()\n")
swap('"How to translate a matrix"', '"Ինչպես թարգմանել մատրիցը"')
# The formula has to stay part 1, the code takes it apart. Without separator, so that no space comes before the comma
swap(r'''"\\centering An expression like",
            "$A^{-1} M A$",
            "\\\\ suggests a mathematical \\\\",
            "sort of empathy"''', r'''"\\centering Երբ տեսնում եք ",
            "$A^{-1} M A$",
            ", \\\\ մտածեք մաթեմատիկական \\\\ ",
            "ապրումակցման մասին",
            arg_separator = ""''')
text("Next video: Eigenvectors and eigenvalues", r"\\mbox{Հաջորդ տեսանյութը. «Սեփական վեկտորներ և սեփական արժեքներ»}")
swap("title.to_edge(UP, buff = MED_BUFF)", "title.scale_to_fit_width(2*SPACE_WIDTH - 2)\n        title.to_edge(UP, buff = MED_BUFF)")

# Not texts, only names in the code. Outside the scenes, so that check_hy.py does not take them for English on the screen
swap("V_COLOR = YELLOW\n", 'V_COLOR = YELLOW\nLABEL, B1_COORDS, B2_COORDS = "label", "b1_coords", "b2_coords"\n')
swap('hasattr(basis, "label")', "hasattr(basis, LABEL)")
swap('CONFIG["b1_coords"]', "CONFIG[B1_COORDS]")
swap('CONFIG["b2_coords"]', "CONFIG[B2_COORDS]")

# Room for the longer words, seen in the draft of 2026-12-30
swap("            words.next_to(rect, UP, buff =  MED_BUFF)", "            words.scale(0.85)\n            words.next_to(rect, UP, buff =  MED_BUFF)")
swap('        our_text = our_vector_brace.get_text(', '        matrix_text.scale(0.75)\n        matrix_brace.put_at_tip(matrix_text)\n        our_text = our_vector_brace.get_text(')
swap("                pi.bubble.shift(MED_BUFF*RIGHT)\n            else:", "                pi.coords.scale(0.8)\n                pi.bubble.shift(MED_BUFF*RIGHT)\n            else:")
swap('        words.highlight_by_tex("սկալյարներ", YELLOW)', '        words.highlight_by_tex("սկալյարներ", YELLOW)\n        words.scale(0.85)')

(HERE / "chapter9_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote chapter9_hy.py")
