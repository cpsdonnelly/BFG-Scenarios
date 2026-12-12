"""R4 part 2: Tournament Mission Pack (tp-*) and Advanced Scenarios (adv-*) maps. Table sizes are not printed; each table is drawn at the crop's measured proportions."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw import Diagram
from r4_a import OUT, sv, S, B

TH = 380


def two_strips(name, asp, top, bot, cm_top, cm_bot, box=(1980, 1320), grey=False):
    tw = round(TH * asp)
    d = Diagram(tw, TH, box=box)
    ty, by = round(TH * top), round(TH * (1 - bot))
    if grey:
        d.rect(0, 0, tw, ty, fill=(205, 205, 205)); d.rect(0, by, tw, TH, fill=(205, 205, 205))
    d.line(0, ty, tw, ty); d.line(0, by, tw, by)
    x = round(tw * 0.27)
    if cm_top:
        d.dim(x, 2, x, ty - 2, cm_top, size=S)
    if cm_bot:
        d.dim(x, by + 2, x, TH - 2, cm_bot, size=S)
    if not grey:
        d.text(round(tw * 0.62), ty // 2, "Deployment Zone", B, bold=True)
        d.text(round(tw * 0.60), (by + TH) // 2, "Deployment Zone", B, bold=True)
    return d, tw, ty, by


def std(name, asp, top, bot, cm):
    d, *_ = two_strips(name, asp, top, bot, cm, cm)
    sv(d, name)


def black_hole():
    std("adv-black-hole", 1.51, .185, .197, "30cm")


def capture_station():
    d, tw, ty, by = two_strips("adv-capture-station", 1.50, .16, .148, "20cm", "20cm")
    cx, cy = tw // 2, TH // 2
    d.circle(cx, cy + 10, 6, fill="white"); d.line(cx - 34, cy + 10, cx + 34, cy + 10)
    d.poly([(cx - 8, cy + 6), (cx, cy - 34), (cx + 8, cy + 6)], fill="white")
    d.line(cx - 8, cy + 6, cx, cy - 34); d.line(cx + 8, cy + 6, cx, cy - 34); d.line(cx - 8, cy + 6, cx + 8, cy + 6)
    sv(d, "adv-capture-station")


def road_to_hell():
    d, tw, ty, by = two_strips("adv-road-to-hell", 1.51, .185, .195, "30cm", "30cm")
    y = round(TH * .51); xl, xc, xr = round(tw * .31), round(tw * .505), round(tw * .694)
    for x in (xl, xr):
        for r in (26, 17, 8):
            d.circle(x, y, r)
    d.disc(xc, y, 4)
    d.dim(xl + 28, y, xc - 5, y, "30cm", size=S - 4)
    d.dim(xc + 5, y, xr - 28, y, "30cm", size=S - 4)
    sv(d, "adv-road-to-hell")


def wrecks():
    d, tw, ty, by = two_strips("adv-wrecks-o-plenty", 1.50, .158, .15, "20cm", "20cm")
    cx, cy = tw // 2, TH // 2
    d.line(0, cy, tw, cy, dash=True)
    d.circle(cx, cy, 20, fill="white")
    f = TH / 650.0
    import math
    for dx, dy in [(-14, -74), (53, -59), (83, 0), (53, 61), (-14, 78), (-75, 38), (-75, -28)]:
        x, y = cx + dx * f, cy + dy * f
        pts = [(x + 15 * math.cos(math.radians(60 * k)), y + 15 * math.sin(math.radians(60 * k))) for k in range(6)]
        d.poly(pts, fill="white")
        for k in range(6):
            a, b = pts[k], pts[(k + 1) % 6]
            d.line(a[0], a[1], b[0], b[1])
    sv(d, "adv-wrecks-o-plenty")


def brace():
    d, tw, ty, by = two_strips("adv-brace-for-impact", 1.50, .16, .156, "20cm", "20cm", box=(1600, 1180))
    rows = {n: (63 + 51.8 * (n - 2) - 45) / 558.0 for n in range(2, 13)}
    for n, fy in rows.items():
        y = round(TH * fy)
        d.poly([(tw + 32, y - 9), (tw + 32, y + 9), (tw + 14, y)], fill="white")
        d.line(tw + 32, y - 9, tw + 32, y + 9); d.line(tw + 32, y - 9, tw + 14, y); d.line(tw + 32, y + 9, tw + 14, y)
        d.text(tw + 62, y, str(n), S)
    for n, fx in ((5, .688), (7, .148), (11, .848)):
        y = round(TH * rows[n]); x = round(tw * fx)
        d.line(tw - 2, y, x + 26, y, dash=True)
        d.circle(x, y, 15, fill="white")
        d.poly([(x + 22, y - 5), (x + 22, y + 5), (x + 14, y)], fill="black")
    sv(d, "adv-brace-for-impact")


def grid3x2(name, asp, labels, size):
    tw = round(TH * asp)
    d = Diagram(tw, TH)
    for i in (1, 2):
        d.line(round(tw * i / 3), 0, round(tw * i / 3), TH)
    d.line(0, TH // 2, tw, TH // 2)
    if labels:
        for r, who in enumerate(("A", "B")):
            for c in range(3):
                d.text(round(tw * (c + .5) / 3), round(TH * (r * .5 + .25)), "%d\nPlayer %s" % (c + 1, who), size, bold=True)
    else:
        d.text(round(tw / 6), 22, "2'", S); d.text(22, round(TH / 4), "2'", S)
    sv(d, name)


def space_power():
    tw = round(TH * 1.95); d = Diagram(tw, TH)
    d.line(round(tw * .159), 0, tw, round(TH * .704))
    d.line(0, round(TH * .286), round(tw * .848), TH)
    d.dim(2, 12, round(tw * .159), 12, "45cm", size=S)
    d.arrow(12, 2, 12, round(TH * .286) - 4); d.arrow(12, round(TH * .286) - 4, 12, 2)
    sv(d, "tp-a3-space-power")


def manna(name, asp, top, bot):
    d, *_ = two_strips(name, asp, top, bot, None, "30cm", grey=True)
    sv(d, name)


if __name__ == "__main__":
    black_hole(); brace(); capture_station(); road_to_hell()
    grid3x2("adv-unexpected-encounter", 1.50, True, 34)
    wrecks()
    manna("tp-a1-manna", 1.93, .244, .236); manna("tp-a2-road-to-hell", 1.92, .247, .239)
    space_power()
    std("tp-a4-edge-of-warp", 1.65, .194, .197, "30cm"); std("tp-a5-scavenger-hunt", 1.64, .2, .2, "30cm")
    std("tp-a6-black-hole", 1.65, .2, .2, "30cm")
    std("tp-b1-sink-bismark", 1.63, .203, .2, "30cm"); std("tp-b2-supply-run", 1.63, .2, .2, "30cm")
    grid3x2("tp-b3-unexpected-encounter", 1.65, False, 34)
    std("tp-b4-derelict-base", 1.63, .2, .2, "30cm")
    for n in ("tp-b5-research-platform", "tp-b6-retrieve-salvage", "tp-c1-protect-salvage", "tp-c2-brace-for-impact",
              "tp-c3-wrecks", "tp-c4-neutron-star", "tp-c5-shepard-moon", "tp-c6-hide-seek"):
        std(n, 1.63, .2, .2, "20cm")
