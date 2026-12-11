import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw import Diagram
from r2_b2 import hull
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "extracted", "redrawn", "R4")
os.makedirs(OUT, exist_ok=True)
S = 32
B = 34


def sv(d, n):
    d.save(os.path.join(OUT, n + ".png"))


def ambush():
    # Table 444 x 426 (measured; size not printed).
    d = Diagram(444, 426)
    d.rect(0, 0, 102, 104, fill="white"); d.rect(339, 0, 444, 104, fill="white")
    d.rect(0, 340, 102, 426, fill="white"); d.rect(339, 340, 444, 426, fill="white")
    for (x, y, t) in ((51, 52, "Deployment\nzone A"), (391, 52, "Deployment\nzone B"), (51, 383, "Deployment\nzone C"), (391, 383, "Deployment\nzone D")):
        d.text(x, y, t, 32, bold=True)
    d.line(102, 54, 339, 54)
    d.text(220, 76, "60cm", S)
    d.line(49, 104, 49, 340)
    d.text(90, 228, "60cm", S)
    sv(d, "nem-ambush")


def capture_hulk():
    # Table 508 x 375 (measured; size not printed).
    d = Diagram(508, 375)
    d.line(0, 32, 508, 32); d.line(0, 343, 508, 343)
    d.dim(118, 3, 118, 29, None); d.text(160, 16, "15cm", S)
    d.dim(118, 346, 118, 372, None); d.text(160, 359, "15cm", S)
    hull(d, 275, 184, 20, 8, flip=False)
    d.arrow(260, 184, 290, 184)
    d.text(340, 184, "The Hulk", B, bold=True)
    sv(d, "nem-capture-hulk")


def death_governor():
    # Picture 403 x 400. The black square is the playing area, the border the 20cm margin (extracted-file reading).
    d = Diagram(403, 400)
    d.rect(31, 25, 375, 370)
    d.circle(200, 190, 25)
    d.text(215, 250, "Defender's\ndeployment area", B, bold=True)
    d.dim(375, 85, 403, 85, None)
    d.text(375, 125, "20cm", 26)
    sv(d, "nem-death-governor")


def great_armada():
    # Table 487 x 320 (measured; size not printed).
    d = Diagram(487, 320)
    d.rect(0, 0, 54, 320, fill="white")
    d.text(25, 160, "Chaos Deployment Zone", 30, bold=True, rotate=90)
    d.circle(367, 160, 65)
    d.circle(367, 160, 28)
    d.text(380, 78, "Imperial Deployment Zone", 28, bold=True)
    d.dim(54, 160, 302, 160, "80cm", size=S, both=True)
    d.dim(0, 253, 54, 253, None); d.text(27, 282, "20cm", 28)
    d.dim(367, 188, 367, 225, None)
    d.text(367, 248, "15cm (ships on standby)", 28)
    sv(d, "nem-great-armada")


def gunnery_practice():
    # Table 330 x 315 (measured; size not printed).
    d = Diagram(330, 315)
    d.text(172, 30, "Asteroids' Entry Edge\n(divide it into 10 equal parts)", 28, bold=True)
    hull(d, 167, 160, 14, 6, flip=True)
    d.text(167, 192, "Your ship", S)
    d.arrow(275, 75, 275, 250)
    d.text(250, 162, "Asteroids' moving direction", 26, rotate=90)
    sv(d, "nem-gunnery-practice")


def guns_naravona():
    # Table 630 x 377 (measured; size not printed).
    d = Diagram(630, 377)
    d.rect(0, 0, 630, 52, fill="white"); d.rect(0, 327, 630, 377, fill="white")
    d.text(315, 26, "Defender's Deployment Zone\n(place the battlestation in the middle)", 30, bold=True)
    d.text(315, 352, "Attacker's Deployment Zone", 30, bold=True)
    d.rect(5, 55, 130, 324, dash=True)
    d.rect(430, 55, 625, 324, dash=True)
    d.dim(413, 52, 413, 327, None)
    d.text(372, 200, "80cm", 32)
    d.text(262, 182, "Naravona\nPassage", S)
    sv(d, "nem-guns-naravona")


if __name__ == "__main__":
    for f in (ambush, capture_hulk, death_governor, great_armada, gunnery_practice, guns_naravona):
        f()
