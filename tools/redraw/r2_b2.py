import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw import Diagram
from r2_b1 import OUT


def hull(d, x, y, half, hh, flip=False):
    """Long ship silhouette, nose to the left unless flipped."""
    pts = [(-1, 0), (-0.85, -0.4), (0.6, -0.45), (1, -0.7), (1, 0.7), (0.6, 0.45), (-0.85, 0.4)]
    f = -1 if flip else 1
    d.poly([(x + f * px * half, y + py * hh) for px, py in pts])


ship = None


def cerberus3():
    # Proportions measured from the source picture (740 x 350). Table size not printed.
    tw, th = 740, 350
    d = Diagram(tw, th)
    d.rect(370, 0, 687, th)
    d.line(687, 0, 687, th)
    d.text(528, 155, "DEFENDERS\nDEPLOYMENT AREA", 34, bold=True)
    d.dim(687, 160, tw, 160, "30cm", size=34)
    d.arrow(72, 150, 8, 150)
    d.text(200, 138, "Each Attacking turn after the first,\nthe Attacker's set up area extends\nby 10cm along both of the long\nedges of the table until it reaches\nhalfway down each.", 28)
    d.text(215, 285, "Halfway down the\nlong table edge", 28)
    d.arrow(285, 292, 366, 292)
    d.save(os.path.join(OUT, "m14-cerberus-3-hold-the-line.png"))


def cerberus4():
    # Proportions measured from the source picture (854 x 443). Table size not printed.
    tw, th = 854, 443
    d = Diagram(tw, th)
    d.line(117, 0, 0, 113)
    d.line(744, 0, tw, 113)
    d.text(38, 24, "Fleet A", 34, bold=True)
    d.text(812, 24, "Fleet B", 34, bold=True)
    d.circle(431, 58, 33)
    d.text(432, 130, "Medium planet's centre is\nplaced halfway down the long\ntable edge and 20cm from\nthe table edge.", 30)
    cx, cy = 429, 322
    d.circle(cx, cy, 14)
    d.text(cx, 398, "Alurmen Craftworld\n(small planet). Centre is\n90cm from far table edge", 30)
    for (ex, ey, lx, ly) in ((117, 0, 215, 153), (4, 117, 150, 232), (740, 7, 650, 153), (852, 119, 690, 232)):
        d.arrow(cx + (ex - cx) * 0.0 + (14 if ex > cx else -14) * 0.6, cy - 12, ex, ey, width=2)
        d.text(lx, ly, "100cm", 30)
    d.save(os.path.join(OUT, "m14-cerberus-4-apotheosis.png"))


def gauntlet():
    # Proportions measured from the source picture (740 x 390). Table size not printed.
    tw, th = 740, 390
    d = Diagram(tw, th)
    d.line(0, 95, tw, 95)
    d.line(0, 287, tw, 287)
    d.text(tw / 2, 48, "ORK ENTRY POINT", 36, bold=True)
    d.text(tw / 2, 342, "ORK ENTRY POINT", 36, bold=True)
    hull(d, 505, 205, 42, 13)
    for (sx, sy) in ((488, 172), (520, 183), (540, 165)):
        hull(d, sx, sy, 14, 5)
    d.arrow(462, 194, 410, 194)
    d.dim(567, 194, 735, 194, "45cm", size=30)
    d.text(512, 250, "IMPERIAL\nCONVOY", 30)
    d.save(os.path.join(OUT, "m14-gauntlet.png"))


def parols_bait():
    # Proportions measured from the source picture (745 x 425). Table size not printed.
    tw, th = 745, 425
    d = Diagram(tw, th)
    d.line(70, 0, 70, th)
    d.text(36, th / 2, "PURSUING SHIPS", 34, bold=True, rotate=90)
    d.dim(75, 262, 312, 262, "60cm", size=32)
    hull(d, 370, 207, 45, 15, flip=True)
    d.text(372, 165, "FLEEING SHIP", 30)
    d.arrow(742, 105, 685, 105)
    d.arrow(742, 325, 685, 325)
    d.text(712, 215, "REINFORCING SHIPS", 34, bold=True, rotate=90)
    d.save(os.path.join(OUT, "m14-parols-bait.png"))


if __name__ == "__main__":
    cerberus3(); cerberus4(); gauntlet(); parols_bait()
