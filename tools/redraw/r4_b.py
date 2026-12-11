import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from draw import Diagram
from r2_b2 import hull
from r4_a import OUT, sv, S, B


def kravertus():
    # Table 700 x 378 (measured; size not printed).
    d = Diagram(700, 378)
    d.circle(190, 45, 45)
    d.text(300, 40, "Kravertus II", B, bold=True)
    d.line(200, 90, 200, 308)
    d.text(262, 190, "60cm", S)
    d.line(200, 308, 700, 308)
    d.text(470, 288, "120cm", S)
    hull(d, 190, 312, 14, 5)
    d.text(262, 335, "Arbitrum", B, bold=True)
    d.text(648, 205, "Chaos\nescape\nedge", B, bold=True)
    sv(d, "nem-kravertus")


def line_gehenna():
    # Table 608 x 388 (measured; size not printed).
    d = Diagram(608, 388)
    d.rect(0, 0, 88, 388, fill="white"); d.rect(184, 0, 260, 388, fill="white"); d.rect(508, 0, 608, 388, fill="white")
    d.text(45, 50, "2nd Defender's\nfleet\ndeployment", 24, bold=True)
    d.circle(40, 185, 33)
    d.text(40, 232, "Gehenna II", S, bold=True)
    d.text(222, 46, "1st Defenders\nfleet deployment", 24, bold=True)
    d.text(560, 190, "Attacker's\nfleet deployment", 24, bold=True)
    d.dim(90, 187, 508, 187, "65cm", size=S)
    d.dim(90, 342, 184, 342, "20cm", size=S)
    d.dim(184, 342, 260, 342, "15cm", size=S)
    sv(d, "nem-line-gehenna")


def longest_travel():
    # Table 490 x 320 (measured; size not printed).
    d = Diagram(490, 320)
    d.line(0, 60, 490, 60); d.line(0, 260, 490, 260)
    d.dim(105, 3, 105, 58, "45cm", size=S)
    d.dim(105, 262, 105, 317, "45cm", size=S)
    d.text(250, 167, "Expedition Passage", B, bold=True)
    sv(d, "nem-longest-travel")


def recon_force():
    # Table 483 x 320 (measured; size not printed). Zones are the four corners outside the diamond.
    d = Diagram(483, 320)
    pts = [(0, 162), (242, 4), (483, 162), (242, 320)]
    for i in range(4):
        d.line(pts[i][0], pts[i][1], pts[(i + 1) % 4][0], pts[(i + 1) % 4][1])
    d.text(98, 14, "90cm", S)
    d.text(26, 102, "60cm", S)
    d.text(58, 60, "Deployment\nzone 1", 26, bold=True)
    d.text(395, 62, "Deployment\nzone 2", 26, bold=True)
    d.text(395, 270, "Deployment\nzone 3", 26, bold=True)
    d.text(68, 272, "Deployment\nzone 4", 26, bold=True)
    sv(d, "nem-recon-force")


def shadow_comet():
    # Table 285 x 295 (the black square; measured, size not printed).
    d = Diagram(285, 295)
    d.line(208, -20, 208, 335, dash=True)
    d.text(122, 118, "Defender's\ndeployment area", 24, bold=True)
    d.arrow(60, 175, 206, 175)
    d.line(60, 168, 60, 182)
    d.text(130, 195, "45cm", 28)
    d.text(248, 106, "Comet\npath", 24)
    d.text(142, 278, "Attacker's deployment area\n(10cm to comet)", 22, bold=True)
    sv(d, "nem-shadow-comet")


def titan_clash():
    # Table 631 x 420 (measured; 30 + 60 + 30 = 120cm, so 180cm wide at the same scale).
    d = Diagram(631, 420)
    d.line(0, 105, 631, 105); d.line(0, 313, 631, 313)
    d.dim(113, 3, 113, 103, "30cm", size=S)
    d.dim(113, 107, 113, 311, "60cm", size=S)
    d.dim(113, 315, 113, 417, "30cm", size=S)
    sv(d, "nem-titan-clash")


if __name__ == "__main__":
    for f in (kravertus, line_gehenna, longest_travel, recon_force, shadow_comet, titan_clash):
        f()
