import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from draw import Diagram
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "extracted", "redrawn", "R3")
os.makedirs(OUT, exist_ok=True)
S = 34
B = 36


def sv(d, name):
    d.save(os.path.join(OUT, name + ".png"))


def space_hulk_convoy():
    # Table 333 x 278 (measured; size not printed).
    d = Diagram(333, 278)
    d.line(0, 104, 333, 104)
    d.line(0, 174, 333, 174)
    d.rect(13, 70, 70, 180, fill="white")
    d.rect(283, 60, 328, 180, fill="white")
    d.text(42, 125, "1-3 Imperial\nDeployment zone", 21, bold=True, rotate=90)
    d.text(305, 120, "4-6 Imperial\nDeployment zone", 21, bold=True, rotate=90)
    d.dim(77, 6, 77, 98, None)
    d.text(102, 48, "45cm", S)
    d.dim(77, 108, 77, 170, None)
    d.text(102, 139, "30cm", S)
    d.dim(77, 180, 77, 272, None)
    d.text(102, 226, "45cm", S)
    d.text(190, 48, "Enemy Deployment zone", 32)
    d.text(190, 226, "Enemy Deployment zone", 32)
    d.dim(13, 192, 70, 192, None)
    d.text(41, 212, "20cm", S)
    d.dim(283, 192, 328, 192, None)
    d.text(305, 212, "20cm", S)
    sv(d, "pk-space-hulk-convoy")


def defensive_ring():
    # Table 410 x 210 (measured; size not printed).
    d = Diagram(410, 210)
    pts = {1: (115, 106), 2: (161, 26), 3: (253, 26), 4: (300, 106), 5: (253, 186), 6: (161, 186)}
    c = (207, 106)
    order = [1, 2, 3, 4, 5, 6]
    for i in range(6):
        a, b = pts[order[i]], pts[order[(i + 1) % 6]]
        d.line(a[0], a[1], b[0], b[1])
        d.line(c[0], c[1], a[0], a[1])
    for k, (x, y) in pts.items():
        d.disc(x, y, 7)
    d.disc(c[0], c[1], 7)
    for k, (x, y) in pts.items():
        dx = -22 if k in (1, 2, 6) else 22
        d.text(x + dx, y - (8 if k in (2, 3) else (-8 if k in (5, 6) else 0)), str(k), S)
    d.text(207, 14, "60cm", 30)
    d.text(161, 92, "60cm", 30)
    d.text(253, 92, "60cm", 30)
    d.text(207, 198, "60cm", 30)
    sv(d, "tv-bbgm-defensive-ring")


def retrieval():
    # Table 415 x 195 (measured; size not printed).
    d = Diagram(415, 195)
    d.rect(51, 50, 364, 155)
    d.text(207, 102, "Derelicts placement", B, bold=True)
    d.dim(208, 0, 208, 50, None)
    d.text(240, 26, "30cm", S)
    sv(d, "tv-bbgm-retrieval")


def pirate_hulks():
    # Table 415 x 165 (measured; size not printed).
    d = Diagram(415, 165)
    for x in (133, 278):
        d.disc(x, 70, 16)
        d.text(x, 36, "Pirate base\nand fleet", 30, bold=True)
    d.dim(165, 85, 248, 85, "60cm", size=S)
    sv(d, "tv-pirate-hulks-revised")


def points_of_interest():
    # Table 405 x 205 (measured; size not printed).
    d = Diagram(405, 205)
    d.rect(0, 0, 405, 23, fill="white")
    d.text(280, 11, "Defender's deployment", 30, bold=True)
    d.rect(0, 180, 405, 205, fill="white")
    d.text(280, 193, "Attacker's deployment", 30, bold=True)
    d.dim(30, 0, 30, 23, None)
    d.text(48, 11, "15cm", 28)
    d.dim(8, 23, 8, 102, None)
    d.text(36, 62, "60cm", 28)
    nodes = [(100, 102), (200, 102), (305, 102), (156, 67), (260, 67), (156, 137), (260, 137)]
    d.dim(0, 102, 100, 102, "45cm", size=28)
    d.dim(100, 102, 200, 102, "45cm", size=28)
    d.dim(200, 102, 305, 102, "45cm", size=28)
    d.dim(305, 102, 405, 102, "45cm", size=28)
    d.dim(156, 67, 260, 67, "45cm", size=28)
    d.dim(156, 137, 260, 137, "45cm", size=28)
    d.line(260, 67, 305, 67, dash=True)
    d.line(260, 137, 305, 137, dash=True)
    d.dim(305, 67, 305, 102, None)
    d.dim(305, 102, 305, 137, None)
    d.text(333, 85, "20cm", 28)
    d.text(333, 120, "20cm", 28)
    for (x, y) in nodes:
        d.disc(x, y, 6)
    sv(d, "tv-points-of-interest")


def star_fort(a=True):
    if a:
        d = Diagram(407, 210)
        d.rect(0, 0, 104, 52, fill="white"); d.rect(0, 158, 104, 210, fill="white")
        d.text(52, 28, "Deployment\nzone 1", 28, bold=True)
        d.arrow(36, 44, 66, 44)
        d.text(52, 180, "Deployment\nzone 2", 28, bold=True)
        d.arrow(36, 166, 66, 166)
        d.dim(118, 0, 118, 52, None); d.text(146, 26, "30cm", 30)
        d.dim(118, 158, 118, 210, None); d.text(146, 184, "30cm", 30)
        d.dim(0, 74, 104, 74, "60cm", size=30)
        fx, fy, name = 210, 108, "tv-star-fort-assault-deployment-a"
        d.text(210, 198, "Deployment A", 28, bold=True)
    else:
        d = Diagram(430, 212)
        d.rect(313, 0, 430, 54, fill="white"); d.rect(313, 159, 430, 212, fill="white")
        d.text(371, 30, "Deployment\nzone 1", 28, bold=True)
        d.arrow(396, 44, 366, 44)
        d.text(371, 184, "Deployment\nzone 2", 28, bold=True)
        d.arrow(396, 168, 366, 168)
        d.dim(298, 0, 298, 54, None); d.text(268, 27, "30cm", 30)
        d.dim(298, 159, 298, 212, None); d.text(268, 186, "30cm", 30)
        d.dim(313, 74, 413, 74, "60cm", size=30)
        fx, fy, name = 205, 107, "tv-star-fort-assault-deployment-b"
        d.text(120, 198, "Deployment B", 28, bold=True)
    d.line(fx - 40, fy, fx, fy - 40); d.line(fx, fy - 40, fx + 40, fy)
    d.line(fx + 40, fy, fx, fy + 40); d.line(fx, fy + 40, fx - 40, fy)
    d.circle(fx, fy, 12)
    sv(d, name)


def torpedo_run():
    # Table 502 x 285 (measured; size not printed).
    d = Diagram(502, 285)
    d.line(0, 73, 502, 73)
    d.line(0, 217, 502, 217)
    d.dim(25, 0, 25, 73, "45cm", size=S)
    d.dim(25, 217, 25, 285, "45cm", size=S)
    d.text(85, 88, "Lone ship\nmust exit here", 32)
    d.arrow(78, 100, 6, 142)
    d.text(420, 88, "Lone ship\nstarts here", 32)
    d.arrow(437, 100, 495, 146)
    sv(d, "ws-torpedo-run")


if __name__ == "__main__":
    space_hulk_convoy(); defensive_ring(); retrieval(); pirate_hulks(); points_of_interest()
    star_fort(True); star_fort(False); torpedo_run()
