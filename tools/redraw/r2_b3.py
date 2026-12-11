import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw import Diagram
from r2_b1 import OUT


def bairsten():
    # Proportions measured from the source picture (868 x 405). Table size not printed.
    tw, th = 868, 405
    d = Diagram(tw, th)
    d.line(60, 0, 60, th)
    d.line(808, 0, 808, th)
    d.text(30, 205, "Attacker's Table Edge", 36, bold=True, rotate=90)
    d.text(838, 235, "Defender's Reserve Edge", 36, bold=True, rotate=90)
    d.rect(487, 105, 727, 303)
    d.text(570, 255, "Defender's\nDeployment\nArea", 36, bold=True)
    d.circle(656, 178, 39)
    d.dim(5, 17, 60, 17, None)
    d.text(30, 42, "15cm", 30)
    d.dim(727, 5, 727, 102, None)
    d.text(690, 54, "30cm", 30)
    d.dim(727, 102, 865, 102, None)
    d.text(762, 128, "30cm", 30)
    d.dim(5, 354, 638, 354, "150cm", size=32)
    d.dim(808, 374, 865, 374, None)
    d.text(836, 395, "15cm", 30)
    d.save(os.path.join(OUT, "m16-bairsten-prime.png"))


def belis():
    # Proportions measured from the source picture (887 x 422). Table size not printed.
    tw, th = 887, 422
    d = Diagram(tw, th)
    d.rect(212, 2, 647, 209)
    d.text(300, 47, "Defender's\nDeployment\nArea", 36, bold=True)
    d.circle(477, 100, 63)
    d.dim(197, 5, 197, 205, None)
    d.text(165, 100, "30cm", 30)
    d.dim(215, 219, 645, 219, "60cm", size=32)
    d.line(0, 362, tw, 362)
    d.text(445, 387, "Attacker's Deployment Area", 36, bold=True)
    d.dim(250, 364, 250, 410, None)
    d.text(218, 390, "15cm", 30)
    d.save(os.path.join(OUT, "m16-belis-corona-battle.png"))


def crown_belt():
    # Proportions measured from the source picture (873 x 412). Table size not printed.
    tw, th = 873, 412
    d = Diagram(tw, th)
    d.line(60, 0, 60, th)
    d.line(813, 0, 813, th)
    d.text(30, 205, "Attacker's Table Edge", 36, bold=True, rotate=90)
    d.text(843, 205, "Defender's Table Edge", 36, bold=True, rotate=90)
    d.rect(537, 0, 607, 147)
    d.text(572, 74, "Radioactive\nAsteroid Field", 28, bold=True, rotate=90)
    d.circle(532, 334, 22)
    d.circle(532, 334, 17)
    d.text(600, 334, "Orbital\nDock", 30)
    d.dim(547, 152, 547, 307, None)
    d.text(582, 232, "30cm", 30)
    d.dim(2, 350, 60, 350, None)
    d.text(30, 374, "15cm", 30)
    d.dim(813, 358, 871, 358, None)
    d.text(842, 382, "15cm", 30)
    d.save(os.path.join(OUT, "m16-crown-belt.png"))


def wolf_packs():
    # Proportions measured from the source picture (1042 x 790). Table size not printed.
    tw, th = 1042, 790
    d = Diagram(tw, th)
    d.line(0, 203, tw, 203)
    d.line(0, 590, tw, 590)
    d.text(522, 160, "Wolf Pack Deployment zone", 44, bold=True)
    d.text(522, 627, "Wolf Pack Deployment Zone", 44, bold=True)
    d.dim(52, 4, 52, 201, "45cm", size=34)
    d.dim(52, 592, 52, 788, "45cm", size=34)
    d.save(os.path.join(OUT, "privateer-s1-wolf-packs.png"))


if __name__ == "__main__":
    bairsten(); belis(); crown_belt(); wolf_packs()
