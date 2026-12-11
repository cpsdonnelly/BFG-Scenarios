import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw import Diagram
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "extracted", "redrawn", "R2")
os.makedirs(OUT, exist_ok=True)


def evacuation():
    # Proportions measured from the source picture (490 x 260). No table size printed. Four arrows at the right-hand end.
    d = Diagram(490, 260)
    d.text(14, 130, "Convoy entry on this edge", 50, bold=True, rotate=90)
    d.dim(329, 0, 329, 87, "45cm", size=44)
    d.dim(329, 173, 329, 260, "45cm", size=44)
    d.dim(337, 93, 490, 93, "60cm", size=44)
    d.dim(337, 167, 490, 167, "60cm", size=44)
    d.save(os.path.join(OUT, "m04-evacuation.png"))


def ahriman():
    # Proportions measured from the source picture (740 x 377). Table size not printed.
    d = Diagram(740, 377)
    d.rect(77, 97, 677, 285)
    d.text(377, 191, "ENEMY MARKERS MAY NOT BE PLACED\nWITHIN 60CM OF EACH OTHER", 46, bold=True)
    d.dim(175, 285, 175, 377, "30cm", size=44)
    d.text(18, 190, "1", 60, bold=True)
    d.text(722, 190, "6", 60, bold=True)
    d.text(360, 32, "2-3", 60, bold=True)
    d.text(360, 347, "4-5", 60, bold=True)
    d.save(os.path.join(OUT, "m06-ahriman.png"))


def antioc2():
    # Proportions measured from the source picture (745 x 388). Table size not printed.
    tw, th = 745, 388
    d = Diagram(tw, th)
    d.line(0, 127, tw, 127, dash=True)
    d.dim(68, 0, 68, 127, None)
    d.text(175, 60, "1/3rd\nBoard width", 44)
    d.text(395, 68, "Asteroid Field", 52, bold=True)
    d.arrow(12, 376, 82, 308, width=7)
    d.arrow(733, 376, 663, 308, width=7)
    d.text(150, 282, "Force A enters\nvia this corner", 46, bold=True)
    d.text(594, 282, "Force B enters\nvia this corner", 46, bold=True)
    d.save(os.path.join(OUT, "m08-antioc-2.png"))


def execution_hour():
    # Proportions measured from the source picture (747 x 467). Table size not printed.
    tw, th = 747, 467
    d = Diagram(tw, th)
    d.circle(450, 235, 37)
    d.text(450, 182, "Belatis", 44, bold=True)
    d.dim(495, 232, tw - 45, 232, None)
    d.text(565, 218, "75cm", 44)
    d.line(607, 0, 607, th, dash=True)
    d.dim(612, 57, tw, 57, "45cm", size=44)
    d.text(676, 95, "Achilles and\nPegasus", 40)
    d.text(14, th / 2, "Imperial Table Edge", 46, bold=True, rotate=90)
    d.text(tw - 14, th / 2, "Chaos Table Edge", 46, bold=True, rotate=90)
    d.save(os.path.join(OUT, "m08-execution-hour.png"))


def macragge():
    # Proportions measured from the source picture (742 x 427). Table size not printed.
    tw, th = 742, 427
    d = Diagram(tw, th)
    d.rect(207, 0, 537, 74)
    d.text(292, 37, "Ultramarine\ndeployment\nzone", 36, bold=True)
    d.dim(380, 0, 380, 74, "30cm", size=40)
    d.dim(380, 74, 380, 317, "60cm", size=44)
    d.line(0, 317, tw, 317)
    d.text(tw / 2, 372, "Tyranid Deployment Zone", 52, bold=True)
    d.dim(0, 52, 207, 52, "45cm", size=44)
    d.dim(537, 52, tw, 52, "45cm", size=44)
    d.save(os.path.join(OUT, "m10-macragge.png"))


if __name__ == "__main__":
    evacuation(); ahriman(); antioc2(); execution_hour(); macragge()
