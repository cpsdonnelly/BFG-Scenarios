import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw import Diagram
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "extracted", "redrawn", "R1")


def trap():
    # Table 180 x 120 from the text (set-up assumes 6x4 feet). Source picture: one line across the full length through the Station, 90cm each side.
    d = Diagram(180, 120)
    d.dim(0, 60, 90 - 4.5, 60, "90cm")
    d.dim(90 + 4.5, 60, 180, 60, "90cm")
    d.disc(90, 60, 4.5)
    d.text(90, 60, "Station", 52, bold=True, dy=-95)
    d.save(os.path.join(OUT, "wr-the-trap.png"))


def siege():
    # Source shows only a detail of the table centre: no table edges. Circles: 20cm and 60cm from the Primary Defence.
    d = Diagram(140, 140, frame=False, box=(1320, 1320))
    c = 70
    d.circle(c, c, 60, dash=True)
    d.circle(c, c, 20, dash=True)
    d.cross(c, c, r=3.2, th=1.5)
    d.text(c, c, "Primary\nDefence", 28, bold=True, dx=-98)
    d.text(c, c, "Defending ships", 46, bold=True, dy=330)
    d.text(c, c - 60, "Planetary Defences", 46, bold=True, dy=-50)
    import math
    a = math.radians(40)
    d.arrow(c + 3.5 * math.cos(a), c - 3.5 * math.sin(a), c + 59 * math.cos(a), c - 59 * math.sin(a))
    d.text(c + 40 * math.cos(a), c - 40 * math.sin(a), "60cm", 50, dx=125, dy=55)
    b = math.radians(-42)
    d.arrow(c + 3.5 * math.cos(b), c - 3.5 * math.sin(b), c + 19 * math.cos(b), c - 19 * math.sin(b))
    d.text(c + 19 * math.cos(b), c - 19 * math.sin(b), "20cm", 50, dx=125, dy=5)
    d.save(os.path.join(OUT, "m09-siege.png"))


def commerce():
    # Proportions measured from the source picture (653 x 360 units). No table size is printed.
    tw, th = 653, 360
    d = Diagram(tw, th)
    sw, t = tw / 6, 13
    for i in range(6):  # left to right: Turn 6 ... Turn 1; red (solid) and grey (open) alternate
        solid = (i % 2 == 0)
        for y0 in (0, th - t):
            d.rect(i * sw, y0, (i + 1) * sw, y0 + t, fill="black" if solid else "white")
        d.text((i + 0.5) * sw, 0, "Attacker Turn %d\ndeployment" % (6 - i), 34, dy=-110)
    d.dim(5 * sw, -9, tw, -9, "30cm", size=34)
    # convoy boxes on the left short edge
    y0, y1 = 148, 222
    d.rect(0, y0, 109, y1)
    d.rect(109, y0, 218, y1)
    d.text(54, (y0 + y1) / 2, "Convoy", 44, bold=True)
    d.text(163, (y0 + y1) / 2, "Convoy\nLeaders", 44, bold=True)
    d.dim(0, y0 - 18, 109, y0 - 18, "30cm", size=34)
    d.dim(109, y0 - 18, 218, y0 - 18, "30cm", size=34)
    d.dim(232, y0, 232, y1, "15cm", size=34)
    # escape corridor on the right short edge
    cy0, cy1 = 103, 257
    d.rect(tw - 28, cy0, tw, cy1, fill="white")
    d.text(tw - 110, (cy0 + cy1) / 2, "Escape\nCorridor", 44, bold=True)
    d.dim(tw - 14, t, tw - 14, cy0, "30cm", size=34)
    d.dim(tw - 14, cy1, tw - 14, th - t, "30cm", size=34)
    d.save(os.path.join(OUT, "wr-commerce-raiders.png"))


def cadian():
    # Proportions measured from the source picture (777 x 393 units). No table size is printed.
    tw, th = 777, 393
    d = Diagram(tw, th)
    xs = [229, 365, 508]
    for x in xs:
        d.line(x, 0, x, th, dash=True)
    d.dim(xs[0] + 8, 30, xs[1] - 8, 30, "30cm", size=44)
    d.dim(xs[1] + 8, 30, xs[2] - 8, 30, "30cm", size=44)
    d.dim(xs[2] + 8, 30, tw - 8, 30, "Fortress Zone", size=44)
    d.text(22, th / 2, "Chaos Board edge", 50, bold=True, rotate=90)
    d.text(tw - 30, th / 2, "Imperial Board edge", 50, bold=True, rotate=90)
    for i, x in enumerate(xs):
        d.text(x - 28, th / 2 + 12, "Patrol Route %d" % (i + 1), 50, bold=True, rotate=90)
    d.save(os.path.join(OUT, "m05-cadian-line.png"))


if __name__ == "__main__":
    trap(); siege(); commerce(); cadian()
