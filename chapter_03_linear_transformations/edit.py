"""The edit of chapter 3: which take, which picture, where it waits. Every choice here was made by hand.

    python3 edit.py <project folder> <out.mp4> [low|full]        (`plan` instead of the mp4 prints the timeline, `files` the files it needs)
"""
import sys
from pathlib import Path
ROOT = Path(sys.argv[1]); QUALITY = sys.argv[3] if len(sys.argv) > 3 else "low"; SIZE = (854, 480) if QUALITY == "low" else (1920, 1080)
CH, TEAM = "chapter_03_linear_transformations", "drive_2/Chapter 3/animations"


def team(n):
    """The team's clip with this number; their file names hold notes to each other, so they are not written out here."""
    return next((ROOT/TEAM).glob(f"{n:02d} *.mp4")).relative_to(ROOT).as_posix()


FILES = {"grant": f"{CH}/original/original.mp4", "logo": "chapter_05_three_dimensional/renders/logos_from_chapter2.mp4", "contents": "drive/chapter_0_clips/TableOfContents.mp4",
         "music": "drive_2/Chapter 2/մոնտաժի ֆայլեր/Gakavik (Saradjian) - Komitas - Armen Babakhanian - Production by Hamazkayin - Hamazkayin Music (youtube).mp3",
         "voice1": "drive_2/Chapter 3/voiceover/1.ogg", "voice2": "drive_2/Chapter 3/voiceover/2.ogg", "room": "voice_for_youtube/room/ch3.wav",
         "rotation": f"{CH}/renders/hy_full/Describe90DegreeRotation.mp4", "shear": f"{CH}/renders/hy_full/DescribeShear.mp4", "next": f"{CH}/renders/hy_full/NextVideo.mp4",      # the team's 17 and 18 have oversized numbers, 22 no margin
         **{f"t{n:02d}": team(n) for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 19, 20, 23)}}
F = {k: ROOT/v for k, v in FILES.items()}
if sys.argv[2] == "files": print("\n".join(FILES.values())); sys.exit()
import numpy as np
sys.path.insert(0, str(ROOT/"editing"))
from assemble import SR, Beside, Shot, even, music_under, render, still, voice_track

# --- Voice: name, recording, from, to, pause after it
VOICE = [
    ("01", 1, 5.90, 6.71, 0.45),      # Ողջույն բոլորին
    ("02", 1, 7.32, 23.33, 0.75),      # Եթե ընտրելու լինենք
    ("03", 1, 37.41, 47.58, 0.55),      # Այս տեսանյութում: second take
    ("04", 1, 55.01, 61.31, 0.85),      # Մասնավորապես ցույց կտանք: second start
    ("05", 1, 77.89, 94.75, 0.60),      # Նախքան սկսելը: last take, with the next sentence in one breath
    ("07", 1, 95.53, 103.99, 0.70),      # Մասնավորապես գծային հանրահաշվի
    ("08", 1, 105.05, 110.09, 0.55),      # Այդ դեպքում ինչու
    ("09", 1, 155.84, 163.08, 0.60),      # Դե իրականում: third take
    ("10", 1, 163.71, 168.60, 0.50),      # Տեսեք
    ("11", 1, 169.70, 180.42, 0.75),      # Եթե ձևափոխությունը
    ("12", 1, 198.15, 208.33, 0.70),      # Այնուհետև: third start
    ("13", 1, 209.55, 225.73, 0.75),      # Եթե բոլոր վեկտորները
    ("14", 1, 259.19, 269.86, 0.80),      # Այսպիսով փոխանակ: take after the break
    ("15", 2, 12.91, 21.45, 0.50),      # Մասնավորապես: second start
    ("16", 1, 289.98, 298.49, 0.70),      # Երբեմն: second take, from the first recording
    ("17", 2, 33.35, 39.25, 0.50),      # Տարատեսակ
    ("18", 2, 42.43, 46.57, 0.80),      # Տպավորություն է: second start
    ("19", 2, 120.85, 136.85, 0.90),      # Ինչպես հավանաբար: last of five takes
    ("20", 2, 144.27, 155.26, 0.75),      # Պատկերավոր ասած: second start
    ("21", 2, 160.63, 164.53, 0.60),      # Օրինակ
    ("22", 2, 165.36, 171.21, 0.70),      # Իսկ այս օրինակում
    ("23", 2, 248.51, 265.75, 0.80),      # Ահա այս մեկը: last of four takes
    ("24", 2, 272.28, 280.65, 0.80),      # Ընդհանուր դեպքում: second start
    ("25", 2, 287.22, 292.77, 0.45),      # Որոշ: second take
    ("26", 2, 293.76, 296.17, 0.75),      # Ուրիշները
    ("27", 2, 298.84, 302.98, 0.50),      # Իսկ ի՞նչ եք կարծում: second start
    ("28", 2, 311.05, 323.39, 0.85),      # Պատկերացրեք: second start
    ("29", 2, 343.55, 351.32, 0.75),      # Պարզվում է: second take
    ("30", 2, 352.23, 361.53, 0.70),      # Դիտարկենք
    ("31", 2, 366.25, 377.52, 0.50),      # Եթե որևէ
    ("32", 2, 378.49, 386.56, 0.70),      # v-ն կգնա
    ("33", 2, 387.71, 398.56, 0.65),      # Այլ կերպ ասած
    ("34", 2, 402.79, 409.99, 0.75),      # Սա նշանակում է: second start
    ("35", 2, 440.47, 444.81, 0.45),      # Ահա թե ինչու: last take
    ("36", 2, 445.41, 455.42, 0.60),      # Օրինակ, մեր այս դեպքում: second take
    ("37", 2, 457.15, 469.21, 0.55),      # Նշանակում է
    ("38", 2, 470.33, 475.01, 0.70),      # Գումարելով
    ("39", 2, 484.32, 489.40, 1.00),      # Սա հարմար պահ է: second take
    ("40", 2, 566.69, 574.29, 0.50),      # Իհարկե: second take
    ("41", 2, 574.72, 585.56, 1.00),      # Սակայն: second take
    ("42", 2, 608.93, 622.56, 0.60),      # Եկեք գրենք: second take
    ("43", 2, 635.85, 642.82, 0.80),      # Գումարելով թվերը: last take
    ("44", 2, 645.60, 651.27, 0.75),      # Ես ձեզ տալիս եմ
    ("45", 2, 651.86, 657.30, 0.50),      # Այս ամենը
    ("46", 2, 658.05, 663.86, 0.60),      # Առաջին երկուսը
    ("47", 2, 720.81, 721.57, 0.80),      # Ուժեղ է, չէ՞: last of many
    ("48", 2, 722.85, 734.69, 0.75),      # Ընդունված է
    ("49", 2, 736.86, 755.61, 0.65),      # Եթե տրված է
    ("50", 2, 771.79, 776.78, 0.95),      # Սա ըստ էության: last take
    ("51", 2, 777.88, 783.45, 0.50),      # Եկեք տեսնենք
    ("52", 2, 785.48, 790.55, 0.75),      # Եվ հիշեք
    ("53", 2, 808.69, 819.09, 0.80),      # Միշտ հիշեք: last take
    ("54", 2, 825.63, 829.96, 0.55),      # Իսկ ի՞նչ կստանանք: second start
    ("55", 2, 830.84, 840.46, 0.75),      # Դա կլինի
    ("56", 2, 855.89, 863.85, 0.50),      # Կարող ենք: second take
    ("57", 2, 915.69, 922.98, 0.55),      # Ապա պահանջենք: last of five takes
    ("58", 2, 923.67, 934.21, 1.00),      # Բայց միթե
    ("59", 2, 951.13, 956.68, 0.60),      # Հիմա եկեք: last take
    ("60", 2, 957.85, 968.41, 0.60),      # Օրինակ
    ("61", 2, 969.27, 983.30, 0.95),      # Այսպիսով, with the next sentence in one breath
    ("63", 2, 1042.43, 1045.80, 0.50),      # Ահա մի հավես: last take
    ("64", 2, 1047.35, 1057.24, 0.65),      # Շեղման ժամանակ
    ("65", 2, 1058.12, 1067.35, 0.95),      # Եվս մեկ անգամ
    ("66", 2, 1070.68, 1080.28, 0.50),      # Ենթադրենք
    ("67", 2, 1081.53, 1084.41, 0.90),      # Կարող եք
    ("68", 2, 1114.87, 1128.64, 0.90),      # Տարբերակներից մեկը: third take
    ("69", 2, 1214.80, 1237.15, 1.00),      # Եթե i և j: last of five takes
    ("70", 2, 1291.47, 1301.58, 0.70),      # Այսպիսով: last take
    ("71", 2, 1302.67, 1310.32, 0.70),      # Ուրախություն բոլորիս
    ("72", 2, 1337.01, 1350.21, 0.85),      # Այս ձևափոխությունները: last take
    ("73", 2, 1352.85, 1360.82, 0.55),      # Այստեղից
    ("74", 2, 1361.83, 1367.24, 0.75),      # Հենց որ
    ("75", 2, 1370.95, 1384.73, 0.90),      # Մեզ սպասվող
    ("76", 2, 1471.39, 1475.38, 0.35),      # Դե իսկ հաջորդ: second take
    ("77", 2, 1475.69, 1476.49, 0.00),      # Մինչ հանդիպում
]
LOGO, QUOTE = 5.7, 13.6
LEAD, TAIL = LOGO+QUOTE+0.8, 11.0
voice, T = voice_track({1: F["voice1"], 2: F["voice2"]}, F["room"], VOICE, LEAD, TAIL)
V = lambda n, plus=0.0: T[n][0]+plus            # seconds after the beginning of a take, in the new video
E = lambda n, plus=0.0: T[n][1]+plus
W, H = SIZE; X, Y = (lambda v: int(round(v*W))), (lambda v: int(round(v*H))); total = len(voice)/SR


class Title:
    """Our yellow title over his English one, his picture below stays."""
    def __init__(self): self.top = still(F["t02"], 11.5, SIZE)[:Y(.125)]
    def __call__(self, f, t, s): f[:Y(.125)] = self.top; return f


class NoInset:
    """The small picture in the lower right corner still has English labels, so it goes."""
    def __call__(self, f, t, s): f[Y(.60):, X(.58):] = 0; return f


class InsideFrame:
    """The beginning of the next video, from his footage: it has no words, only our frame sits a little higher."""
    def __init__(self): self.g = Beside(F["grant"], 641.6, 650.0, SIZE)
    def close(self): self.g.close()
    def __call__(self, f, t, s):
        if t > 1.1:
            g = self.g.picture(min(641.7+(t-1.1), 649.8)); y0, y1, x0, x1 = Y(.150), Y(.880), X(.134), X(.870)
            k = min(1, (t-1.1)/.4); f[y0-Y(.0455):y1-Y(.0455), x0:x1] = (g[y0:y1, x0:x1]*k).astype(np.uint8)
        return f


# --- Picture: start, source, [(when, second of the source)], options. A shot lasts until the next one starts. Numbers t01 ... are the team's clips.
quote, intro = LOGO, LOGO+QUOTE
P = [
 (0, "logo", [(0, 0), (LOGO, 5.65)], dict(note="logo", fade_out=.3)),
 (quote, "t01", [(quote, 0), (quote+11.9, 11.9)], dict(note="quote", fade_out=.4)),
 (intro, "t02", [(intro, 0), (intro+6.4, 6.4), (E("02", -2.6), 6.45), (E("02", .4), 10.5)], dict(note="listen up")),
 (E("02", .4), "grant", [(E("02", .4), 28.7), (V("03", .6), 29.25), (V("03", 1.0), 29.7), (V("03", 2.2), 29.9), (V("03", 5.6), 32.3), (V("03", 6.9), 32.45), (E("04", .3), 42.9)], dict(note="grid, then matrix times vector", draw=Title)),
 (V("05", -.35), "t03", [(V("05", -.35), 0), (V("05", 2.8), 1.0), (V("05", 4.7), 2.4), (V("05", 6.7), 4.3), (V("05", 7.5), 5.05), (V("05", 9.6), 5.15), (E("05"), 11.35), (E("05", .55), 11.95), (V("07", 1.2), 12.1), (E("07", .35), 21.8)], dict(note="a transformation is a function")),
 (V("08", -.35), "t04", [(V("08", -.35), 0), (V("09", -.15), 6.25), (E("09", .3), 13.9)], dict(note="why this word")),
 (V("10", -.3), "t05", [(V("10", -.3), .1), (E("10"), 1.0), (V("11", 2.2), 3.0), (V("11", 5.0), 7.4), (V("11", 7.2), 8.2), (V("11", 9.8), 10.9), (E("11", .35), 12.6)], dict(note="one vector moves")),
 # all vectors, then only their tips; the points stand still for 7 s in his video and wait here a little shorter
 (V("12", -.4), "grant", [(V("12", -.4), 89.05), (V("12", .1), 89.5), (V("12", 5.4), 90.95), (V("12", 9.6), 95.3), (V("13", 5.6), 100.9), (V("13", 12.0), 103.65), (V("13", 14.8), 106.4), (V("14", 7.1), 113.75), (V("14", 10.4), 117.05), (E("14", .35), 117.1)], dict(note="all vectors, then points")),
 (V("15", -.45), "grant", [(V("15", -.45), 119.0), (V("15", 5.3), 121.3), (V("15", 8.3), 124.3), (E("15", .25), 126.4), (V("16", 1.6), 127.85), (V("16", 4.7), 130.95), (E("16", .35), 134.7)], dict(note="grid, with the old grid behind it")),
 # 23 s of voice over 16 s of picture: the extra time lies where his grid stands still; every movement runs at its own speed, because slowed-down thin lines look double
 (E("16", .35), "grant", [(E("16", .35), 134.95), (V("17", .7), 135.3), (V("17", 4.0), 138.6), (V("18", .3), 140.7), (V("18", 4.5), 144.9), (V("19", 2.4), 147.0), (V("19", 6.7), 151.3), (V("19", 12.3), 151.3)], dict(note="grids that bend")),
 (V("19", 12.3), "t06", [(V("19", 12.3), .1), (V("19", 14.6), 1.0), (E("19", .5), 2.9)], dict(note="linear: what does it mean")),
 (V("20", -.45), "t07", [(V("20", -.45), 0), (V("20", 3.4), 3.6), (V("20", 5.1), 4.5), (V("20", 7.6), 6.9), (V("20", 8.4), 7.3), (E("20", .4), 10.7)], dict(note="two properties")),
 (V("21", -.3), "t08", [(V("21", -.3), 0), (V("21", 2.5), 3.0), (V("21", 2.5), 4.2), (E("21", .4), 6.4)], dict(note="lines get curved")),
 (V("22", -.2), "t09", [(V("22", -.2), 0), (V("22", 3.0), 3.0), (V("22", 3.0), 4.1), (E("22", .5), 7.6)], dict(note="origin moves")),
 (V("23", -.2), "grant", [(V("23", -.2), 183.8), (V("23", .3), 183.8), (V("23", 3.2), 186.7), (V("23", 9.2), 189.5)], dict(note="looks linear")),
 (V("23", 9.2), "t10", [(V("23", 9.2), 0), (V("23", 11.6), 1.6), (V("23", 14.2), 4.4), (E("23", .5), 7.9)], dict(note="the diagonal shows it")),
 (V("24", -.3), "t11", [(V("24", -.3), 0), (V("24", 3.0), 3.1), (V("24", 4.4), 4.6), (V("24", 7.6), 7.4), (E("24", .4), 8.9)], dict(note="parallel and evenly spaced")),
 (V("25", -.35), "grant", [(V("25", -.35), 204.0), (V("25", 1.0), 204.0), (V("25", 3.5), 206.5), (V("26", -.15), 207.8)], dict(note="a rotation")),
 (V("26", -.15), "grant", [(V("26", -.15), 208.95), (E("26", .4), 211.8)], dict(note="a harder one")),
 (V("27", -.35), "t12", [(V("27", -.35), 0), (V("27", 1.9), 3.1), (V("27", 1.9), 4.6), (E("27"), 7.0), (V("28", 5.0), 8.6), (V("28", 7.6), 11.0), (V("28", 8.2), 11.9)], dict(note="how to describe it in numbers", fade_out=.35)),
 (V("29", -.4), "grant", [(V("29", -.4), 229.45), (V("29", .9), 230.0), (V("29", 3.6), 232.7), (V("29", 3.9), 233.6), (V("29", 4.8), 234.5), (V("29", 7.6), 237.3), (E("29", .35), 237.3)], dict(note="only i and j", fade_in=.35)),
 (V("30", -.35), "t13", [(V("30", -.35), 0), (V("30", 2.2), 3.0), (V("30", 4.4), 4.6), (V("30", 6.4), 6.1), (E("30", .2), 10.0), (V("31", .4), 12.9), (V("31", 4.0), 16.8), (V("32", 2.8), 18.1), (E("32"), 22.4), (V("33", .2), 22.7), (V("33", 2.8), 25.1),
   (V("36", 2.4), 25.7), (V("36", 4.4), 27.5), (V("36", 6.6), 27.8), (V("36", 9.0), 29.4), (V("37", 3.4), 29.9), (V("37", 7.2), 31.3), (V("37", 10.4), 32.5), (E("37"), 33.2), (V("38", .4), 34.3), (E("38"), 37.0), (E("39"), 37.9)], dict(note="the example with (-1, 2)")),
 (V("40", -.35), "t13", [(V("40", -.35), 13.1), (V("40", 3.6), 16.8), (V("41", -.1), 17.9)], dict(note="the same once more, only watching")),
 (V("41", -.1), "grant", [(V("41", -.1), 327.1), (V("41", 4.4), 331.6), (V("41", 5.8), 332.1)], dict(note="any vector")),
 (V("41", 5.8), "grant", [(V("41", 5.8), 332.75), (V("41", 8.6), 335.1)], dict(note="only i and j")),
 (V("41", 8.6), "t14", [(V("41", 8.6), .1), (E("41", .55), 3.2)], dict(note="without watching")),
 (V("42", -.4), "grant", [(V("42", -.4), 338.7), (V("42", 3.0), 340.6), (V("42", 6.0), 343.6), (V("42", 7.4), 345.2), (V("42", 11.2), 347.3), (E("42"), 350.6), (V("43", .3), 352.0)], dict(note="the same with x and y", draw=NoInset)),
 (V("43", .3), "grant", [(V("43", .3), 352.55), (V("43", 3.0), 353.4), (E("43"), 356.4), (V("44", .1), 359.4), (E("44", .4), 362.85)], dict(note="the sum, any vector")),
 (V("45", -.35), "t15", [(V("45", -.35), 0), (V("45", 3.2), 3.2), (E("45"), 5.3), (V("46", 2.8), 7.3), (E("46"), 9.4), (E("47", .2), 10.0), (V("48", 3.6), 12.7), (V("48", 6.4), 14.4), (V("48", 7.8), 15.9), (V("48", 9.8), 18.2), (V("48", 9.8), 20.4), (E("48", .1), 22.3),
   (V("49", 4.0), 23.3), (V("49", 6.0), 25.6), (V("49", 13.4), 25.95), (V("49", 16.6), 28.6), (E("49", .3), 32.2), (V("50", 1.0), 32.8), (E("50", .3), 36.9)], dict(note="2 x 2 matrix")),
 (V("51", -.35), "t16", [(V("51", -.35), 0), (V("51", 3.0), 3.4), (E("51"), 7.0), (V("52", 1.0), 8.8), (E("52", -.4), 13.0), (V("53", .5), 15.2), (V("53", 2.2), 16.6), (V("53", 4.2), 18.4), (V("53", 6.2), 20.3), (V("53", 8.6), 22.3), (E("53"), 22.9),
   (V("54", .9), 23.2), (V("54", 1.4), 23.7), (E("54"), 25.8), (V("55", .6), 26.0), (V("55", 4.0), 28.5), (V("55", 6.0), 28.9), (E("55"), 32.0), (V("56", 3.4), 32.6), (V("56", 6.4), 34.2), (V("57", 3.4), 34.7), (V("57", 6.0), 36.6), (E("57", .2), 36.95)], dict(note="the general case")),
 (V("58", -.3), "grant", [(V("58", -.3), 469.0), (E("58", .5), 480.3)], dict(note="where the intuition is")),
 (V("59", -.45), "rotation", [(V("59", -.45), 0), (E("59"), .95), (V("60", 1.4), 1.1), (V("60", 3.8), 4.1), (V("60", 5.0), 6.2), (V("60", 7.8), 10.4), (E("60", .3), 14.2), (V("61", 4.4), 16.1), (V("61", 6.6), 17.4), (V("61", 10.4), 21.3), (V("61", 12.6), 23.0), (E("61", .4), 25.2)], dict(note="rotation")),
 (V("63", -.45), "shear", [(V("63", -.45), .5), (V("63", 2.0), 4.1), (E("63", .2), 5.9), (V("64", 1.0), 6.6), (V("64", 2.8), 8.6), (V("64", 5.0), 10.7), (V("64", 5.7), 11.3), (V("64", 7.6), 13.0), (E("64"), 15.4), (V("65", 2.4), 17.2), (V("65", 5.8), 21.2), (E("65"), 23.9), (E("65", .45), 24.6)], dict(note="shear")),
 (V("66", -.45), "t20", [(V("66", -.45), 0), (V("66", 2.1), 2.6)], dict(note="the other way round")),
 (V("66", 2.1), "grant", [(V("66", 2.1), 541.0), (V("68", .5), 550.95), (V("68", 6.7), 557.15), (E("68", .4), 561.6)], dict(note="from the matrix to the picture")),
 # long sentence, short clip: the first vector goes when it is named, space collapses at սեղմվում է, then the line stays
 (V("69", -.45), "t19", [(V("69", -.45), 0), (V("69", 1.4), 1.2), (V("69", 4.2), 3.9), (V("69", 13.0), 3.95), (V("69", 16.4), 6.4), (V("69", 18.0), 7.6)], dict(note="columns on one line")),
 (V("70", -.45), "t11", [(V("70", -.45), 0), (V("70", 3.6), 3.4), (V("70", 4.6), 4.6), (V("70", 8.2), 7.6), (E("70", .3), 8.9)], dict(note="summary: the grid")),
 (V("71", -.4), "grant", [(V("71", -.4), 595.45), (V("71", .1), 595.9), (V("71", 5.2), 601.0), (E("71", .3), 602.6)], dict(note="a handful of numbers")),
 (V("72", -.35), "t15", [(V("72", -.35), 15.0), (V("72", 3.4), 16.5), (V("72", 4.8), 18.1), (V("72", 4.8), 20.4), (V("72", 6.5), 22.2)], dict(note="columns")),
 (V("72", 6.5), "t16", [(V("72", 6.5), 34.2), (V("72", 9.0), 35.4), (V("72", 10.6), 36.9)], dict(note="matrix times vector")),
 (V("73", -.45), "grant", [(V("73", -.45), 616.4), (V("73", .3), 616.4), (V("73", 6.2), 622.3), (E("74", .4), 627.4)], dict(note="every matrix is a transformation")),
 (V("75", -.35), "contents", [(V("75", -.35), 1.2), (V("75", 10.35), 11.9), (E("75", .4), 12.0)], dict(note="the parts of the series")),
 (V("76", -.5), "next", [(V("76", -.5), 0), (V("76", 1.4), 1.9)], dict(note="next video", draw=InsideFrame)),
 (E("77", 2.2), "t23", [(E("77", 2.2), 0), (E("77", 3.0), .8)], dict(note="the exact definition", fade_in=.4, fade_out=1.0)),
]
if sys.argv[2] == "plan":
    for i, (s, src, pts, o) in enumerate(P):
        e = P[i+1][0] if i+1 < len(P) else total; hold = e-pts[-1][0]
        sp = " ".join(f"{(b[1]-a[1])/(b[0]-a[0]):.2f}" if b[0]-a[0] > 1e-6 else "skip" for a, b in zip(pts, pts[1:]))
        bad = [f"{a[0]:.1f}" for a, b in zip(pts, pts[1:]) if b[0] < a[0]-1e-6 or b[1] < a[1]-1e-6]
        print(f"{int(s//60)}:{s%60:04.1f} {e-s:5.1f} s  {src:9s} {o['note']:34s} {sp}{f' | held {hold:.1f}' if hold > .3 else ''}{'  WRONG ORDER at '+', '.join(bad) if bad else ''}")
    print(f"length {int(total//60)}:{total%60:04.1f}; speech {sum(b-a for a, b in T.values()):.0f} s, last word ends {E('77'):.1f}"); sys.exit()

shots = []
for i, (s, src, pts, o) in enumerate(P):
    o = dict(o); e = P[i+1][0] if i+1 < len(P) else total; draw = o.pop("draw", None)
    shots.append(Shot(src, e-s, [(a-s, b) for a, b in pts], draw=draw() if draw else None, **o))
t = np.arange(len(voice))/SR
voice = even(voice, T, most=4.5)*np.interp(t, [intro-.6, intro+.2, total-1.5, total], [0, 1, 1, 0]).astype(np.float32)
music = music_under(F["music"], len(voice), [(0, intro+1, .3, 2.2), (E("77", -1.0), total, 2, 3)])
render(shots, F, voice+music, sys.argv[2], SIZE, crf=23 if QUALITY == "low" else 17, preset="veryfast" if QUALITY == "low" else "medium")
print(f"length {total:.1f} s")
