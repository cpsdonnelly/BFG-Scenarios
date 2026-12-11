import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from draw import Diagram
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "extracted", "redrawn", "R3")
os.makedirs(OUT, exist_ok=True)
S = 34
B = 36


def ell(d, cx, cy, rx, ry):
    pts = [(cx + rx * math.cos(a * math.pi / 18), cy + ry * math.sin(a * math.pi / 18)) for a in range(36)]
    d.poly(pts, fill="white")
    for i in range(len(pts)):
        d.line(pts[i][0], pts[i][1], pts[(i + 1) % len(pts)][0], pts[(i + 1) % len(pts)][1])


def another_day():
    # Table 663 x 467 (proportions measured from the crop; size not printed).
    d = Diagram(663, 467)
    d.line(0, 229, 22, 229)
    d.line(0, 229, 41, 132)
    d.text(105, 128, "Corsair Eldar\nentry zone", B, bold=True)
    d.dim(218, 229, 22, 229, "60cm", size=S, both=False)
    d.circle(238, 230, 18)
    d.text(318, 200, "Fio'O Ly'tan", B, bold=True)
    d.save(os.path.join(OUT, "dd-another-day.png"))


def barrage():
    # Table 682 x 448 (measured; printed picture is not 3:2).
    d = Diagram(682, 448)
    d.rect(632, 0, 682, 448)
    d.circle(128, 80, 83)
    d.text(112, 60, "Chaos\nDeployment\nZone", B, bold=True)
    d.line(128, 80, 682, 80)
    d.text(405, 56, "150cm", S)
    d.line(128, 80, 128, 448)
    d.text(176, 266, "120cm", S)
    d.text(176, 26, "10cm", S)
    d.text(556, 232, "Kor'vre Nua'ta\nTau Entry Zone", B, bold=True)
    d.text(600, 22, "20cm", S)
    d.save(os.path.join(OUT, "dd-barrage.png"))


def crossfire():
    # Table 593 x 419 (measured; printed picture is not 3:2).
    d = Diagram(593, 419)
    d.rect(567, 0, 593, 419)
    d.text(548, 16, "10cm", S)
    d.text(486, 50, "Tau Entry Zone", B, bold=True)
    d.circle(78, 212, 68)
    d.circle(77, 323, 16)
    d.text(77, 362, "Kor'el Tas'ka", B, bold=True)
    d.line(93, 323, 567, 323)
    d.text(311, 306, "150cm", S)
    d.rect(253, 164, 374, 249)
    d.text(313, 207, "Ork\ndeployment\nzone", B, bold=True)
    d.line(311, 0, 311, 164)
    d.text(344, 92, "60cm", S)
    d.line(374, 209, 567, 209)
    d.text(454, 192, "90cm", S)
    d.text(226, 207, "30cm", S)
    d.text(313, 270, "40cm", S)
    d.save(os.path.join(OUT, "dd-crossfire.png"))


def hunter_cadre():
    # Table 473 x 472 (square).
    d = Diagram(473, 472)
    d.text(236, 28, "Tau ships may enter\nfrom any board edge.", B, bold=True)
    d.rect(137, 135, 339, 337)
    d.text(238, 220, "Pirate fleet\n(all ships facing\nsame direction)", S, bold=True)
    d.line(0, 237, 137, 237)
    d.text(70, 218, "40cm", S)
    d.line(239, 337, 239, 472)
    d.text(280, 404, "40cm", S)
    d.save(os.path.join(OUT, "dd-hunter-cadre.png"))


def hunter_prey():
    # Table 593 x 592 (square).
    d = Diagram(593, 592)
    d.line(492, 2, 592, 2, ) ; d.line(592, 2, 592, 90)
    d.text(536, 20, "20cm", 28)
    d.text(552, 52, "20cm", 28)
    d.text(430, 58, "Tau Escape Zone", B, bold=True)
    d.circle(203, 427, 10, fill="white")
    d.text(219, 388, "Tau Mantis", B, bold=True)
    d.line(0, 425, 203, 425)
    d.text(100, 408, "40cm", S)
    d.line(202, 427, 202, 592)
    d.text(246, 511, "40cm", S)
    d.circle(404, 504, 10, fill="white")
    d.text(470, 432, "Novamarines\nDaedalus", B, bold=True)
    d.line(404, 504, 593, 504)
    d.text(496, 487, "40cm", S)
    d.line(405, 504, 405, 592)
    d.text(374, 548, "20cm", S)
    d.save(os.path.join(OUT, "dd-hunter-prey.png"))


def into_darkness():
    # Picture as printed (491 x 187, from the table's top edge). The printed picture is cut off at the bottom, so no bottom edge is drawn as a table edge.
    d = Diagram(491, 187)
    d.circle(89, 77, 76)
    ell(d, 189, 93, 16, 36)
    d.line(191, 0, 191, 95)
    d.line(0, 95, 191, 95)
    d.line(340, 0, 340, 137)
    d.line(0, 137, 340, 137)
    d.circle(342, 137, 11, fill="white")
    d.text(163, 34, "40cm", S)
    d.text(240, 55, "Dark Eldar\nCorsair", B, bold=True)
    d.text(380, 59, "60cm", S)
    d.text(66, 84, "60cm", S)
    d.text(150, 155, "100cm", S)
    d.text(420, 116, "Kor'vre Nua'ta", B, bold=True)
    d.save(os.path.join(OUT, "dd-into-darkness.png"))


def light_dark():
    # Table 593 x 402 (measured).
    d = Diagram(593, 402)
    d.rect(571, 0, 593, 402)
    d.text(492, 82, "Imperial Navy\nEscape Zone", B, bold=True)
    d.rect(155, 180, 237, 225)
    d.text(113, 140, "Imperial Fleet\ndeployment", B, bold=True)
    d.line(0, 205, 197, 205)
    d.text(75, 190, "60cm", S)
    d.line(197, 0, 197, 205)
    d.text(228, 93, "60cm", S)
    d.text(196, 243, "30cm", S)
    d.text(262, 200, "20cm", S)
    pts = [(310 + 35 * math.cos(a * math.pi / 20), 402 - 12 * math.sin(a * math.pi / 20)) for a in range(21)]
    d.poly(pts, fill="white")
    for i in range(20):
        d.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1])
    d.text(410, 366, "Kor'O Ry'zon\nTau Entry Zone", B, bold=True)
    d.line(0, 394, 275, 394)
    d.text(138, 376, "90cm", S)
    d.save(os.path.join(OUT, "dd-light-and-darkness.png"))


def silent_strike():
    # Picture as printed: 590 x 239 (the printed picture is not 3:2).
    d = Diagram(590, 239)
    d.rect(2, 44, 42, 192)
    d.text(97, 30, "Imperial Navy", B, bold=True)
    d.text(24, 180, "20cm", 24)
    d.rect(197, 85, 265, 155)
    d.text(236, 190, "30cm", S)
    d.text(318, 80, "Imperial Navy\nPatrol", B, bold=True)
    d.line(0, 122, 234, 122)
    d.text(132, 106, "80cm", S)
    d.line(234, 4, 234, 122)
    d.text(262, 30, "60cm", S)
    d.rect(547, 47, 590, 192)
    d.text(500, 40, "Tau Strike\nFleet", B, bold=True)
    d.text(568, 181, "20cm", 24)
    d.save(os.path.join(OUT, "dd-silent-strike.png"))


def stolen_goods():
    # Table 475 x 474 (square).
    d = Diagram(475, 474)
    d.rect(0, 0, 475, 22)
    d.text(122, 58, "Rogue Traders\nEscape Zone", B, bold=True)
    d.circle(237, 319, 12, fill="white")
    d.text(130, 318, "Rogue Traders", B, bold=True)
    d.circle(237, 400, 11, fill="white")
    d.text(345, 400, "Tau Orbital City", B, bold=True)
    d.line(237, 331, 237, 389)
    d.line(237, 411, 237, 474)
    d.text(274, 357, "20cm", S)
    d.text(274, 436, "20cm", S)
    d.text(98, 430, "Kor'Vre Sheva's\nentry point", B, bold=True)
    d.line(160, 448, 237, 472)
    d.line(237, 472, 475, 472)
    d.text(357, 455, "60cm", S)
    d.save(os.path.join(OUT, "dd-stolen-goods.png"))


if __name__ == "__main__":
    for f in (another_day, barrage, crossfire, hunter_cadre, hunter_prey, into_darkness, light_dark, silent_strike, stolen_goods):
        f()
