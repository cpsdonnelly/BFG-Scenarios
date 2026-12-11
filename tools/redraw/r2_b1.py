import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from draw import Diagram
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "extracted", "redrawn", "R2")
os.makedirs(OUT, exist_ok=True)


def station(d, x, y, s=1.0):
    d.poly([(x - 62 * s, y - 9 * s), (x + 62 * s, y - 9 * s), (x + 62 * s, y + 9 * s), (x - 62 * s, y + 9 * s)])
    d.poly([(x - 7 * s, y - 52 * s), (x + 7 * s, y - 52 * s), (x + 7 * s, y + 52 * s), (x - 7 * s, y + 52 * s)])
    d.poly([(x - 25 * s, y - 52 * s), (x + 25 * s, y - 52 * s), (x + 25 * s, y - 45 * s), (x - 25 * s, y - 45 * s)])
    d.poly([(x - 25 * s, y + 45 * s), (x + 25 * s, y + 45 * s), (x + 25 * s, y + 52 * s), (x - 25 * s, y + 52 * s)])


def ship(d, x, y, s=1.0, flip=False):
    """Ship silhouette, nose to the left."""
    pts = [(-22, 0), (-8, -7), (6, -8), (10, -30), (16, -30), (16, -6), (26, -4), (26, 4), (16, 6), (16, 30), (10, 30), (6, 8), (-8, 7)]
    f = -1 if flip else 1
    d.poly([(x + f * px * s, y + py * s) for px, py in pts])


def prayen():
    # Proportions measured from the source picture (970 x 565); the picture is landscape with the attacker's strip on the right.
    tw, th = 970, 565
    d = Diagram(tw, th)
    d.rect(815, 0, tw, th, fill="white")
    d.text(892, th / 2, "Attacker's Deployment Area", 52, bold=True, rotate=90)
    d.rect(235, 112, 722, 416)
    d.circle(355, 283, 36)
    station(d, 597, 273, 0.95)
    d.dim(403, 282, 525, 282, None)
    d.text(465, 246, "15cm", 46)
    d.save(os.path.join(OUT, "fm01-assault-on-prayen.png"))


def resvar():
    # Proportions measured from the source picture (967 x 425).
    tw, th = 967, 425
    d = Diagram(tw, th)
    d.rect(0, 0, 130, th, fill="white")
    d.rect(842, 0, tw, th, fill="white")
    d.text(65, th / 2 - 20, "Attacker's Deployment Area", 46, bold=True, rotate=90)
    d.text(905, th / 2, "Defender's Table Edge", 46, bold=True, rotate=90)
    d.dim(7, 390, 122, 390, None)
    d.text(215, 390, "15cm", 46)
    d.arrow(130, 203, 276, 203)
    d.text(200, 178, "60cm", 46)
    ship(d, 305, 203, 1.4)
    d.save(os.path.join(OUT, "fm01-pursuit-at-resvar-six.png"))


def port_maw():
    # Portrait, proportions measured from the source picture (385 x 624). Attacker at the top, planet at the bottom.
    tw, th = 385, 624
    d = Diagram(tw, th, box=(1000, 1340))
    d.line(0, 42, tw, 42)
    d.text(tw / 2 + 40, 19, "Attacker deployment", 36, bold=True)
    d.dim(22, 0, 22, 42, None)
    d.text(58, 21, "15cm", 40)
    d.dim(215, 42, 215, 199, None)
    d.text(252, 137, "60cm", 40)
    d.line(0, 199, tw, 199)
    d.line(0, 245, tw, 245)
    d.line(0, 222, tw, 222, dash=True)
    d.text(312, 210, "Area to be mined", 26, bold=True)
    d.dim(12, 203, 12, 242, None)
    d.text(54, 234, "15cm", 26)
    pcx, pcy, pr, cr = 215, 545, 34, 110
    ang = math.degrees(math.asin((th - pcy) / cr))
    d.arc(pcx, pcy, cr, 180 - ang, ang)
    d.circle(pcx, pcy, pr)
    d.dim(215, 222, 215, pcy - pr, None, both=False)
    d.text(252, 372, "75cm", 40)
    d.text(pcx + 50, 489, "Defender\ndeployment", 36, bold=True)
    d.dim(pcx - pr - 3, 541, pcx - cr + 4, 531, None)
    d.text(152, 562, "30cm", 40)
    d.dim(pcx, pcy + pr, pcx, th, None)
    d.text(254, 603, "15cm", 40)
    d.save(os.path.join(OUT, "fo28-port-maw-blockade.png"))


def circle_label(d, x, y, r, text, size=34, dashed=True, fill="white"):
    d.circle(x, y, r, fill=fill)
    if dashed:
        d.circle(x, y, r - 1.5, dash=True, width=3)
    d.text(x, y, text, size, bold=True)


def numitor():
    # Proportions measured from the source picture (631 x 403). Table size not printed.
    tw, th = 631, 403
    d = Diagram(tw, th, box=(1760, 1130))
    d.circle(421, 144, 48)
    d.text(419, 214, "Namub", 44, bold=True)
    d.dim(421, 5, 421, 147, "40cm", size=40, both=True)
    d.dim(421, 150, 628, 150, "60cm", size=40)
    for (x, y, r, t) in ((0, 2, 66, "Cruiser\nGroup\nBaruch\nenters here"), (315, -1, 70, "Cruiser\nGroup One\nenters here"),
                         (504, -1, 70, "Cruiser\nGroup Two\nenters here"), (603, 194, 60, "Warmaster\nBale enters\nhere"),
                         (621, 375, 60, "Battlegroup\nSankara\nenters here")):
        d.circle(x, y, r, dash=True, fill="white")
        d.text(x, y, t, 26, bold=True)
    d.arrow(46, 35, 123, 79, width=8)
    d.arrow(313, 62, 313, 142, width=8)
    d.arrow(503, 62, 503, 142, width=8)
    d.arrow(568, 199, 484, 199, width=8)
    d.arrow(583, 325, 498, 282, width=8)
    d.save(os.path.join(OUT, "m12-numitor.png"))


def cold_passage():
    # Proportions measured from the source picture (635 x 399). Table size not printed.
    tw, th = 635, 399
    d = Diagram(tw, th, box=(1700, 1100))
    d.circle(0, 197, 56, dash=True, fill="white")
    d.text(-8, 197, "Warp\nGate", 36, bold=True)
    d.circle(312, 9, 52, dash=True, fill="white")
    d.text(312, 12, "Imperial\nBattleships", 24, bold=True)
    d.arrow(288, 49, 260, 72, width=8)
    d.circle(445, 194, 34, fill="white")
    d.text(445, 194, "Chaos\nFlotilla", 28, bold=True)
    d.circle(630, 192, 32, fill="white")
    d.text(630, 192, "Faithful", 26, bold=True)
    d.arrow(598, 192, 480, 192)
    d.text(540, 178, "50cm", 40)
    d.save(os.path.join(OUT, "m13-cold-passage.png"))


def cerberus2():
    # Proportions measured from the source picture (736 x 383). Table size not printed.
    tw, th = 736, 383
    d = Diagram(tw, th)
    d.rect(50, 0, 686, 53)
    d.rect(50, 330, 686, th)
    d.text(368, 27, "Fleet A", 52, bold=True)
    d.text(368, 357, "Fleet B", 52, bold=True)
    d.dim(0, 23, 50, 23, "15cm", size=34)
    d.dim(686, 23, tw, 23, "15cm", size=34)
    d.dim(668, 4, 668, 49, None)
    d.text(640, 27, "15cm", 34)
    d.dim(0, 360, 50, 360, "15cm", size=34)
    d.dim(686, 360, tw, 360, "15cm", size=34)
    d.dim(68, 334, 68, 379, None)
    d.text(112, 357, "15cm", 34)
    d.save(os.path.join(OUT, "m14-cerberus-2-warp-space.png"))


if __name__ == "__main__":
    prayen(); resvar(); port_maw(); numitor(); cold_passage(); cerberus2()
