import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw import Diagram
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "extracted", "redrawn", "R1")


def kill_the_hive():
    # Short edges left and right. Tyranids set up 30cm from the left short edge, the Solblade 15cm from the right (text). Table size not printed.
    tw, th = 180, 107
    d = Diagram(tw, th)
    d.line(30, 0, 30, th, dash=True)
    d.line(tw - 15, 0, tw - 15, th, dash=True)
    d.dim(0, 10, 30, 10, "30cm", size=44)
    d.dim(tw - 15, 10, tw, 10, "15cm", size=40)
    d.text(15, th / 2 + 6, "TYRANID ENTRY", 46, bold=True, rotate=90)
    d.text(tw - 7.5, th / 2 + 6, "SOLBLADE EDGE", 40, bold=True, rotate=90)
    d.save(os.path.join(OUT, "wr-solblade-kill-the-hive.png"))


def tearing_flanks():
    tw, th = 180, 120   # 30 + 60 + 30 = 120; picture is 3:2
    d = Diagram(tw, th)
    d.line(0, 30, tw, 30)
    d.line(0, 90, tw, 90)
    x1, x2 = 54, 122     # sector divisions as drawn (about 30% and 68% of the width)
    for x in (x1, x2):
        d.line(x, 0, x, 30, dash=True)
        d.line(x, 90, x, th, dash=True)
    for lab, x in (("A", 27), ("B", 88), ("C", 151)):
        d.text(x, 15, lab, 64, bold=True)
        d.text(x, 105, lab + "'", 64, bold=True)
    xa = 66
    d.dim(xa, 0, xa, 30, "30cm", size=44)
    d.dim(xa, 30, xa, 90, "60cm", size=44)
    d.dim(xa, 90, xa, th, "30cm", size=44)
    d.dim(2, 88, tw - 2, 88, None, dash=True)
    d.text(130, 82, "Both fleets are deployed parallel to long table edge", 34, dy=0)
    d.save(os.path.join(OUT, "nem-tearing-flanks.png"))


def shattered_gate():
    tw, th = 180, 120
    d = Diagram(tw, th)
    d.line(0, 30, tw, 30, dash=True)
    d.line(0, 90, tw, 90, dash=True)
    d.text(90, 15, "30cm Deployment Zone", 44)
    d.text(90, 105, "30cm Deployment Zone", 44)
    d.circle(90, 60, 15, dash=True)
    d.hatch_circle(90, 60, 5)
    d.text(90, 60 - 15, "15cm Zone", 44, dy=-40)
    d.text(90, 60 + 15, "Webway Gate", 44, bold=True, dy=50)
    d.save(os.path.join(OUT, "wr-shattered-gate.png"))


def eisner():
    # Proportions measured from the source picture (445 x 278 units); it is not to scale and no table size is printed.
    tw, th = 445, 278
    d = Diagram(tw, th)
    d.dim(8, 52, 48, 12, None, dash=False)
    d.dim(437, 52, 397, 12, None, dash=False)
    d.text(72, 42, "deployment", 44)
    d.text(368, 42, "deployment", 44)
    px, py = 218, 224
    d.circle(px, py, 46)
    d.circle(px, py, 22)
    d.circle(px, py, 10, fill="white")
    d.disc(px + 3, py - 13, 2.2)
    d.arrow(285, 200, px + 7, py - 17)
    d.text(285, 192, "Event Horizon", 44, dx=60, dy=-35)
    d.save(os.path.join(OUT, "wr-eisner-incident.png"))


def treasure_fleet():
    # Proportions measured from the source picture (485 x 263 units). Table size not printed. "4-5" is printed "+5" (proposed reading, review item E2).
    tw, th = 485, 263
    d = Diagram(tw, th)
    cx, cy = tw / 2, th / 2
    d.circle(cx, cy, 110)
    d.circle(cx - 20, cy, 40)
    d.text(cx - 20, cy, "Planet", 32, bold=True, dy=95)
    d.text(cx + 62, cy - 4, "Gravity\nWell\n20cm", 40, bold=True)
    d.text(14, cy, "6", 52, bold=True)
    d.text(tw - 14, cy, "1", 52, bold=True)
    d.text(cx, 11, "4-5", 44, bold=True)
    d.text(cx, th - 11, "2-3", 44, bold=True)
    d.save(os.path.join(OUT, "m04-treasure-fleet.png"))


def patrol_war_b():
    # Table 180 x 120 from the two arrows (90cm centre to left point, 60cm centre to top point).
    tw, th = 180, 120
    d = Diagram(tw, th)
    d.line(0, 60, 90, 0); d.line(90, 0, 180, 60); d.line(180, 60, 90, 120); d.line(90, 120, 0, 60)
    for lab, x, y in (("A", 14, 14), ("B", 166, 14), ("C", 14, 106), ("D", 166, 106)):
        d.text(x, y, lab, 70, bold=True)
    d.dim(0, 60, 90, 60, "90cm")
    d.dim(90, 60, 90, 0, "60cm")
    d.save(os.path.join(OUT, "tv-patrol-war-b.png"))


def patrol_war_a():
    tw, th = 180, 120
    d = Diagram(tw, th)
    d.text(0, th / 2, "1", 70, bold=True, dx=45)
    d.text(tw, th / 2, "6", 70, bold=True, dx=-45)
    d.text(tw / 2, 0, "2-3", 70, bold=True, dy=45)
    d.text(tw / 2, th, "4-5", 70, bold=True, dy=-45)
    d.text(tw / 2, th / 2, "D6 ROLL", 70, bold=True)
    d.save(os.path.join(OUT, "tv-patrol-war-a.png"))


if __name__ == "__main__":
    kill_the_hive(); tearing_flanks(); shattered_gate(); eisner(); treasure_fleet(); patrol_war_b(); patrol_war_a()
