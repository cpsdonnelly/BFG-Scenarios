"""R5: Warp Rift maps (warp_rift_a and warp_rift_b). Coordinates are read off the crops (display pixels) and scaled into table units; table sizes are not printed unless a callout says so."""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from draw import Diagram
import r4_a
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "extracted", "redrawn", "R5")
S, B = 30, 32


class M:
    def __init__(s, box, TW=600, frame_box=(1980, 1320)):
        s.x0, s.y0, s.x1, s.y1 = box
        s.k = TW / float(s.x1 - s.x0)
        s.d = Diagram(TW, round((s.y1 - s.y0) * s.k), box=frame_box)

    def X(s, x): return (x - s.x0) * s.k
    def Y(s, y): return (y - s.y0) * s.k
    def L(s, v): return v * s.k

    def rect(s, a, b, c, e, **kw): s.d.rect(s.X(a), s.Y(b), s.X(c), s.Y(e), **kw)
    def line(s, a, b, c, e, **kw): s.d.line(s.X(a), s.Y(b), s.X(c), s.Y(e), **kw)
    def circ(s, x, y, r, **kw): s.d.circle(s.X(x), s.Y(y), s.L(r), **kw)
    def disc(s, x, y, r): s.d.disc(s.X(x), s.Y(y), s.L(r))
    def dim(s, a, b, c, e, t, size=S, **kw): s.d.dim(s.X(a), s.Y(b), s.X(c), s.Y(e), t, size=size, **kw)
    def arrow(s, a, b, c, e): s.d.arrow(s.X(a), s.Y(b), s.X(c), s.Y(e))
    def text(s, x, y, t, size=S, bold=False, rotate=0): s.d.text(s.X(x), s.Y(y), t, size, bold=bold, rotate=rotate)
    def poly(s, pts, fill=None):
        P = [(s.X(a), s.Y(b)) for a, b in pts]
        for i in range(len(P)):
            q = P[(i + 1) % len(P)]
            s.d.line(P[i][0], P[i][1], q[0], q[1])

    def save(s, name):
        s.d.save(os.path.join(OUT, name + ".png"))


def ring_text(m, cx, cy, s, size=26, rot=90):
    m.text(cx, cy, s, size, rotate=rot)


def convoy_battle():
    m = M((25, 50, 865, 680)); xs = [25, 182, 323, 548, 698, 865]
    for x in xs[1:-1]: m.line(x, 50, x, 680)
    m.dim(48, 123, 160, 123, "30cm"); m.dim(727, 120, 835, 120, "30cm")
    m.dim(195, 650, 305, 650, "30cm"); m.dim(572, 650, 682, 650, "30cm")
    m.text(100, 280, "Attacker\nGroup A", B, True); m.text(783, 285, "Attacker\nGroup B", B, True)
    m.text(432, 295, "Defender\nConvoy", B, True)
    m.arrow(40, 358, 165, 358); m.arrow(493, 362, 370, 362); m.arrow(840, 362, 718, 362)
    m.save("wr-convoy-battle")


def fall_of_arcianr():
    m = M((1012, 35, 1998, 678))
    m.rect(1910, 35, 1998, 678)
    m.circ(1098, 388, 80, dash=True); m.circ(1098, 388, 45)
    m.text(1098, 388, "Planet", S)
    m.dim(1157, 394, 1910, 394, "120cm")
    m.text(1172, 258, "Tyranid Force 1", S, True); m.line(1180, 288, 1132, 338)
    m.text(1140, 505, "20cm", S); m.line(1100, 450, 1090, 470)
    m.text(1768, 120, "Tau Fleet and Convoy\ndeployment zone", S, True); m.line(1775, 195, 1958, 368)
    m.text(1730, 598, "Tyranid Escape\nEdge", S, True); m.line(1745, 553, 1995, 395)
    m.save("wr-fall-of-arcianr")


def minor_a():
    m = M((20, 872, 788, 1640), TW=480)
    m.rect(535, 872, 785, 1125); m.rect(22, 1385, 272, 1640)
    m.text(660, 998, "A", 44, True); m.text(147, 1512, "B", 44, True)
    for x, y, t in ((452, 975, "30cm"), (653, 1163, "30cm"), (130, 1348, "30cm"), (348, 1500, "30cm")):
        m.text(x, y, t, S)
    m.save("wr-minor-engagement-a")


def minor_b():
    m = M((1000, 887, 1775, 1664), TW=480)
    m.rect(1192, 887, 1548, 1060); m.rect(1185, 1513, 1540, 1664)
    m.text(1370, 973, "A", 44, True); m.text(1362, 1590, "B", 44, True)
    for x, y, t in ((1622, 962, "15cm"), (1357, 1090, "45cm"), (1362, 1475, "45cm"), (1615, 1598, "15cm")):
        m.text(x, y, t, S)
    m.save("wr-minor-engagement-b")


def mobeel():
    m = M((8, 45, 965, 752), TW=640)
    m.line(12, 658, 965, 658)
    m.dim(881, 668, 881, 745, "15cm", rot=None)
    m.text(480, 700, "Imperial fleet initial deployment /\nReinforcement deployment zone", S, True)
    m.poly([(25, 175), (100, 170), (200, 205), (300, 290), (335, 350), (300, 370), (200, 340), (100, 290), (35, 220)])
    m.poly([(680, 385), (720, 300), (800, 275), (900, 265), (960, 290), (950, 350), (880, 390), (780, 410), (700, 405)])
    m.text(165, 232, "Asteroid field -\nimpassable to ships", 26, rotate=-33)
    m.text(810, 335, "Asteroid field -\nimpassable to ships", 26, rotate=20)
    for (x, y) in ((316, 365), (669, 403)):
        m.poly([(x, y - 14), (x + 14, y - 3), (x + 9, y + 13), (x - 9, y + 13), (x - 14, y - 3)])
    m.text(178, 393, "Fort Gaines", S, True); m.line(262, 392, 305, 372)
    m.text(797, 470, "Fort Morgan", S, True); m.line(735, 455, 680, 415)
    m.d.circle(m.X(487), m.Y(392), m.L(75), dash=True) if False else None
    ex, ey, rx, ry = 487, 392, 150, 47
    pts = [(ex + rx * math.cos(math.radians(a)), ey + ry * math.sin(math.radians(a))) for a in range(0, 360, 15)]
    m.poly(pts); m.text(ex, ey, "3 minefields here", S, True)
    m.d.disc(m.X(494), m.Y(226), 5); m.text(500, 155, "Orbital platform", S, True); m.line(499, 175, 499, 215)
    m.dim(370, 313, 686, 313, "at least 60cm", both=True)
    m.text(523, 270, "Distance between forts\nmust be at least 60cm", 26, True)
    cx, cy = 850, 135
    pts = []
    for a in range(0, 360, 15):
        x, y = 115 * math.cos(math.radians(a)), 62 * math.sin(math.radians(a))
        r = math.radians(-25); pts.append((cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)))
    m.poly(pts); m.text(850, 135, "Chaos fleet initial\ndeployment /\nreinforcement\ndeployment zone", 24, rotate=25)
    m.save("wr-mobeel-narrows")


def hunter_hunted():
    m = M((1025, 35, 1845, 455), TW=600, frame_box=(1650, 1150))
    m.line(1165, 35, 1165, 455); m.line(1025, 245, 1165, 245); m.line(1770, 35, 1770, 455)
    m.text(1095, 140, "1-3", B, True); m.text(1095, 345, "4-6", B, True)
    m.dim(1025, 400, 1165, 400, "20cm"); m.dim(1770, 400, 1845, 400, "10cm", size=26)
    m.text(985, 245, "Imperial Navy Deployment", S, True, rotate=90)
    m.text(1880, 245, "Space Wolves Deployment", S, True, rotate=-90)
    m.arrow(1525, 308, 1380, 308); m.text(1450, 338, "Direction of Captured Ship", S)
    m.poly([(1375, 247), (1425, 233), (1500, 233), (1500, 262), (1425, 262)])
    m.save("wr-space-wolf-hunter-hunted")


def wolf_hunt():
    m = M((20, 1015, 850, 1490), TW=620)
    m.line(20, 1135, 850, 1135); m.line(20, 1375, 850, 1375)
    m.dim(128, 1015, 128, 1135, "45cm"); m.dim(135, 1375, 135, 1490, "45cm")
    m.dim(20, 1355, 135, 1355, "45cm", size=26)
    m.text(410, 1082, "A", 44, True); m.text(433, 1435, "B", 44, True)
    m.text(443, 1254, "CONVOY ZONE", 40, True)
    m.text(50, 1245, "Jump Point", S, True, rotate=90); m.text(170, 1245, "Asteroid Field", S, True, rotate=90)
    m.save("wr-space-wolf-wolf-hunt")


def unknown_weapons():
    m = M((1018, 995, 1912, 1888), TW=520)
    m.rect(1157, 1133, 1768, 1742)
    m.text(1462, 1415, "Tyranid\nDeployment", 40, True)
    m.dim(1456, 995, 1456, 1133, "50cm"); m.dim(1018, 1445, 1157, 1445, "50cm")
    m.save("wr-unknown-weapons")


def who_goes_there():
    m = M((141, 232, 803, 593), TW=560, frame_box=(1700, 1180))
    m.dim(145, 205, 505, 205, "80cm"); m.dim(505, 205, 658, 205, "60cm")
    m.dim(145, 667, 808, 667, "180cm"); m.dim(860, 232, 860, 593, "120cm")
    m.text(100, 410, "Imperial deployment on baseline", S, True, rotate=90)
    m.circ(323, 385, 20); m.text(316, 333, "Large planet", S)
    m.circ(497, 391, 15); m.text(505, 337, "Small planet", S)
    for r in ((660, 245, 778, 300), (670, 340, 772, 432), (695, 485, 782, 562), (520, 515, 612, 580)):
        m.rect(*r, dash=True)
    m.text(752, 160, "Asteroid fields", S)
    m.save("wr-who-goes-there")


def srinagar():
    m = M((1052, 32, 2000, 607), TW=640, frame_box=(1800, 1200))
    m.rect(1195, 128, 1875, 462); m.line(1052, 530, 2000, 530); m.line(1945, 32, 1945, 530)
    m.text(1540, 52, "Sunward", B, True); m.text(1082, 275, "Sunward", B, True, rotate=90)
    m.text(1530, 190, "Defender Deployment Zone", B, True)
    m.disc(1475, 252, 10); m.disc(1527, 296, 14)
    m.text(1500, 568, "Attacker Deployment Zone 1-3", B, True)
    m.text(1972, 280, "Attacker Deployment Zone 4-6", B, True, rotate=-90)
    m.dim(1055, 390, 1195, 390, "30cm"); m.dim(1205, 462, 1205, 603, "30cm"); m.dim(1848, 538, 1848, 603, "15cm", size=26)
    m.save("wr-battle-of-srinagar")


def norduun():
    m = M((20, 770, 968, 1376), TW=640)
    for r in ((178, 773, 333, 857), (645, 775, 968, 857), (20, 1175, 178, 1376), (645, 1175, 968, 1376)):
        m.rect(*r)
    m.text(255, 815, "Convoy", B, True); m.arrow(292, 818, 328, 818)
    m.text(805, 817, "Chaos Force B", B, True); m.arrow(740, 840, 720, 848)
    m.d.arc(m.X(968), m.Y(820), m.L(25), 90, 270)
    m.text(930, 792, "Warp Gate", 24)
    m.text(99, 1245, "Chaos Force A", B, True); m.arrow(130, 1225, 170, 1190)
    m.text(800, 1250, "Imperial Forces", B, True); m.arrow(740, 1215, 700, 1195)
    m.dim(20, 790, 178, 790, "30cm", size=26); m.dim(178, 866, 333, 866, "30cm", size=26)
    m.dim(645, 800, 645, 857, "15cm", size=24); m.dim(645, 869, 968, 869, "60cm", size=26)
    m.dim(20, 1160, 178, 1160, "30cm", size=26); m.dim(178, 1190, 178, 1376, "45cm", size=24)
    m.dim(645, 1160, 968, 1160, "60cm", size=26); m.dim(640, 1190, 640, 1376, "45cm", size=24)
    m.save("wr-engagement-at-norduun")


def hyra():
    m = M((1006, 760, 1965, 1315), TW=640)
    m.rect(1062, 760, 1908, 870); m.rect(1062, 1208, 1908, 1315)
    m.dim(1062, 760, 1062, 870, "25cm", size=26); m.dim(1062, 1208, 1062, 1315, "25cm", size=26)
    m.dim(1890, 870, 1890, 1208, "70cm", size=26); m.dim(1908, 840, 1965, 840, "10cm", size=22)
    m.circ(1465, 1040, 70); m.circ(1465, 1040, 141, dash=True); m.text(1480, 1098, "HYRA", S, True)
    m.dim(1533, 1040, 1605, 1040, "20cm", size=22)
    for (x, y) in ((1265, 905), (1590, 980), (1790, 905), (1205, 1090), (1790, 1115)):
        m.circ(x, y, 20, dash=True)
    m.save("wr-fall-of-hyra")


def fleet_variant():
    m = M((8, 30, 982, 672), TW=640)
    m.rect(8, 346, 982, 431); m.rect(203, 517, 784, 672)
    m.text(495, 188, "Your opponent's table half", B, True)
    m.text(495, 390, "Escort and strike craft deployment zone", S, True)
    m.text(495, 607, "Cruiser and battleship deployment zone", S, True)
    m.dim(108, 346, 108, 431, "15cm", size=26); m.dim(497, 431, 497, 517, "15cm", size=26)
    m.dim(8, 607, 203, 607, "30cm", size=26); m.dim(784, 607, 982, 607, "30cm", size=26)
    m.save("wr-fleet-engagement-variant")


def scavengers():
    m = M((1050, 30, 1855, 480), TW=620, frame_box=(1800, 1200))
    m.rect(1050, 30, 1855, 142); m.rect(1050, 368, 1855, 480)
    m.line(1050, 142, 1855, 142, dash=True); m.line(1050, 368, 1855, 368, dash=True)
    m.text(1455, 86, "Deployment\nZone 1", B, True); m.text(1455, 424, "Deployment\nZone 2", B, True)
    m.dim(1030, 30, 1030, 142, "30cm", size=26); m.dim(1030, 142, 1030, 368, "60cm", size=26)
    m.text(1843, 313, "30cm", 26, rotate=90)
    m.save("wr-scavengers-assemble")


def ahbtospars():
    m = M((17, 805, 937, 1352), TW=640)
    m.line(743, 805, 743, 1352); m.line(785, 805, 785, 1352)
    m.line(743, 978, 785, 978); m.line(743, 1195, 785, 1195)
    for y, t in ((890, "A"), (1085, "B"), (1272, "C")):
        m.text(764, y, t, 34, True)
    m.text(803, 1075, "TYRANID FLEET", 26, True, rotate=-90) if False else m.text(803, 1075, "Tyranid fleet", 26, True, rotate=-90)
    m.text(903, 1085, "Solblade edge", 26, True, rotate=-90)
    m.circ(112, 1090, 40); m.circ(112, 1090, 75, dash=True)
    m.dim(150, 1085, 745, 1085, "90cm"); m.dim(150, 1135, 245, 1135, "45cm", size=24)
    m.circ(283, 1088, 33); m.text(295, 1027, "Tyranid 500pts", S, True)
    m.text(52, 1196, "30cm", S); m.line(58, 1178, 30, 1120)
    m.save("wr-solblade-ahbtospars-folly")


def sb_asteroids():
    m = M((1020, 795, 1938, 1337), TW=640)
    m.text(1063, 890, "30cm", S); m.text(1072, 1100, "Tyranid entry", S, True, rotate=-90)
    m.text(1902, 877, "15cm", S); m.text(1912, 1100, "Solblade edge", S, True, rotate=-90)
    m.save("wr-solblade-asteroids")


def do_not_falter():
    m = M((17, 53, 937, 600), TW=640)
    m.dim(350, 55, 350, 112, "15cm", size=26); m.text(474, 87, "Tyranid fleet", B, True)
    m.circ(487, 518, 45); m.circ(487, 518, 77, dash=True)
    m.save("wr-solblade-do-not-falter")


def let_them_burn():
    m = M((1022, 47, 1930, 557), TW=640)
    m.text(1473, 77, "Solblade entry", B, True); m.text(1473, 527, "Solblade entry", B, True)
    m.dim(1022, 302, 1070, 302, "30cm", size=24)
    m.text(1135, 340, "Tyranid deployment\nzone", S, True)
    m.save("wr-solblade-let-them-burn")


def master_node():
    m = M((22, 690, 965, 1222), TW=640)
    m.circ(492, 958, 47); m.circ(492, 958, 105); m.circ(492, 958, 140)
    m.dim(392, 957, 445, 957, "30cm", size=22); m.dim(598, 957, 632, 957, "15cm", size=22)
    m.text(655, 782, "Tyranid deployment\nzone", S, True); m.line(630, 825, 585, 880)
    m.text(40, 955, "Solblade entry", S, True, rotate=-90); m.text(941, 955, "Solblade entry", S, True, rotate=-90)
    m.save("wr-solblade-master-node")


if __name__ == "__main__":
    for f in (convoy_battle, fall_of_arcianr, minor_a, minor_b, mobeel, hunter_hunted, wolf_hunt, unknown_weapons,
              who_goes_there, srinagar, norduun, hyra, fleet_variant, scavengers, ahbtospars, sb_asteroids,
              do_not_falter, let_them_burn, master_node):
        f()
