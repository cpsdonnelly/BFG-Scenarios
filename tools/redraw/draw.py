"""Black-and-white deployment diagram helper in the style of reference/booklet_rules/media/scenarios_*.png.

Canvas 2240 x 1580. Table frame fitted into 1980 x 1320 (the booklet's 3:2 frame). Everything is
drawn at 2x and reduced, so lines are smooth. Coordinates are in table units (cm or any unit the
caller picks), origin top-left of the table, y down.
"""
import math
from PIL import Image, ImageDraw, ImageFont

SS = 2
W, H = 2240, 1580
FD = "/usr/share/fonts/truetype/dejavu/"
LW = 4  # line width at final size (booklet uses about 3-4 px)


class Diagram:
    def __init__(self, tw, th, frame=True, box=(1980, 1320), top_label=None, bottom_label=None):
        self.tw, self.th = tw, th
        self.k = min(box[0] / tw, box[1] / th)           # px per unit at final size
        self.ox = (W - tw * self.k) / 2
        self.oy = (H - th * self.k) / 2
        self.img = Image.new("RGB", (W * SS, H * SS), "white")
        self.d = ImageDraw.Draw(self.img)
        if frame:
            self.rect(0, 0, tw, th)
        if top_label:
            self.text(tw / 2, -0.0, top_label, 34, bold=True, dy=-60)
        if bottom_label:
            self.text(tw / 2, th, bottom_label, 34, bold=True, dy=60)

    # ---- coordinates
    def P(self, x, y):
        return ((self.ox + x * self.k) * SS, (self.oy + y * self.k) * SS)

    def L(self, n):
        return n * self.k * SS

    # ---- primitives
    def rect(self, x0, y0, x1, y1, fill=None, dash=False, width=LW):
        a, b = self.P(x0, y0), self.P(x1, y1)
        if dash:
            self.line(x0, y0, x1, y0, dash=True, width=width)
            self.line(x1, y0, x1, y1, dash=True, width=width)
            self.line(x1, y1, x0, y1, dash=True, width=width)
            self.line(x0, y1, x0, y0, dash=True, width=width)
            return
        self.d.rectangle([a, b], fill=fill, outline="black", width=width * SS)

    def line(self, x0, y0, x1, y1, dash=False, width=LW, dl=22, gl=16):
        a, b = self.P(x0, y0), self.P(x1, y1)
        self._line_px(a, b, dash, width, dl, gl)

    def _line_px(self, a, b, dash=False, width=LW, dl=22, gl=16):
        if not dash:
            self.d.line([a, b], fill="black", width=width * SS)
            return
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy)
        if n == 0:
            return
        ux, uy = dx / n, dy / n
        t = 0.0
        while t < n:
            e = min(t + dl * SS, n)
            self.d.line([(a[0] + ux * t, a[1] + uy * t), (a[0] + ux * e, a[1] + uy * e)], fill="black", width=width * SS)
            t = e + gl * SS

    def circle(self, cx, cy, r, dash=False, width=LW, fill=None):
        c = self.P(cx, cy)
        R = self.L(r)
        if fill is not None:
            self.d.ellipse([c[0] - R, c[1] - R, c[0] + R, c[1] + R], fill=fill)
        if not dash:
            self.d.ellipse([c[0] - R, c[1] - R, c[0] + R, c[1] + R], outline="black", width=width * SS)
            return
        seg = 2 * math.pi * R
        n = max(8, int(seg / ((22 + 16) * SS)))
        for i in range(n):
            a0 = 2 * math.pi * i / n
            a1 = a0 + 2 * math.pi / n * 0.58
            pts = [(c[0] + R * math.cos(a0 + (a1 - a0) * j / 6), c[1] + R * math.sin(a0 + (a1 - a0) * j / 6)) for j in range(7)]
            self.d.line(pts, fill="black", width=width * SS)

    def arrowhead(self, tip, frm, size=22):
        ang = math.atan2(tip[1] - frm[1], tip[0] - frm[0])
        s = size * SS
        p1 = (tip[0] - s * math.cos(ang - 0.35), tip[1] - s * math.sin(ang - 0.35))
        p2 = (tip[0] - s * math.cos(ang + 0.35), tip[1] - s * math.sin(ang + 0.35))
        self.d.polygon([tip, p1, p2], fill="black")

    def dim(self, x0, y0, x1, y1, label=None, size=52, both=True, gap=14, rot=None, dash=True):
        """Dashed double-headed dimension line with the label cut into the middle, as in the booklet."""
        a, b = self.P(x0, y0), self.P(x1, y1)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        ux, uy = math.cos(ang), math.sin(ang)
        if label:
            tw_, th_ = self._textsize(label, size, False)
            vertical = abs(uy) > abs(ux)
            half = (th_ if vertical else tw_) / 2 + gap * SS
            s1 = (mx - ux * half, my - uy * half)
            s2 = (mx + ux * half, my + uy * half)
            self._line_px(a, s1, dash, 3, 14, 9)
            self._line_px(s2, b, dash, 3, 14, 9)
            self.text_px(mx, my, label, size, rotate=90 if vertical else 0)
        else:
            self._line_px(a, b, dash, 3, 14, 9)
        self.arrowhead(a, b, 18)
        if both:
            self.arrowhead(b, a, 18)

    def arrow(self, x0, y0, x1, y1, width=LW):
        a, b = self.P(x0, y0), self.P(x1, y1)
        self.d.line([a, b], fill="black", width=width * SS)
        self.arrowhead(b, a, 24)

    def cross(self, x, y, r=1.0, th=0.45):
        c = self.P(x, y); R = self.L(r); T = self.L(th) / 2
        self.d.rectangle([c[0] - R, c[1] - T, c[0] + R, c[1] + T], fill="black")
        self.d.rectangle([c[0] - T, c[1] - R, c[0] + T, c[1] + R], fill="black")

    def hatch_circle(self, cx, cy, r, step=14, width=3):
        """Circle outline with diagonal hatching inside."""
        c = self.P(cx, cy); R = self.L(r)
        mask = Image.new("L", self.img.size, 0)
        md = ImageDraw.Draw(mask)
        md.ellipse([c[0] - R, c[1] - R, c[0] + R, c[1] + R], fill=255)
        lines = Image.new("L", self.img.size, 0)
        ld = ImageDraw.Draw(lines)
        s = step * SS
        n = int(2 * R / s) + 2
        for i in range(-n, n + 1):
            ld.line([(c[0] + i * s - R, c[1] + R), (c[0] + i * s + R, c[1] - R)], fill=255, width=width * SS)
        from PIL import ImageChops
        self.img.paste("black", (0, 0), ImageChops.multiply(mask, lines))
        self.circle(cx, cy, r)

    def poly(self, pts, fill="black", outline=None):
        self.d.polygon([self.P(x, y) for x, y in pts], fill=fill, outline=outline)

    def arc(self, cx, cy, r, a0, a1, width=LW):
        """Arc of a circle, angles in degrees clockwise from 3 o'clock (y down)."""
        c = self.P(cx, cy); R = self.L(r)
        self.d.arc([c[0] - R, c[1] - R, c[0] + R, c[1] + R], a0, a1, fill="black", width=width * SS)

    def disc(self, x, y, r):
        self.circle(x, y, r, fill="black")

    # ---- text
    def _font(self, size, bold):
        return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), size * SS)

    def _textsize(self, s, size, bold):
        f = self._font(size, bold)
        lines = s.split("\n")
        w = max(self.d.textlength(l, font=f) for l in lines)
        h = size * SS * 1.25 * len(lines)
        return w, h

    def text_px(self, x, y, s, size=52, bold=False, rotate=0):
        f = self._font(size, bold)
        lines = s.split("\n")
        lh = size * SS * 1.25
        w = max(self.d.textlength(l, font=f) for l in lines) + 8 * SS
        h = lh * len(lines) + 8 * SS
        tmp = Image.new("L", (int(w), int(h)), 0)
        td = ImageDraw.Draw(tmp)
        for i, l in enumerate(lines):
            lw = td.textlength(l, font=f)
            td.text(((w - lw) / 2, 4 * SS + i * lh), l, font=f, fill=255)
        if rotate:
            tmp = tmp.rotate(rotate, expand=True)
        # white knock-out behind text so lines do not run through it
        self.img.paste("black", (int(x - tmp.width / 2), int(y - tmp.height / 2)), tmp)

    def text(self, x, y, s, size=52, bold=False, rotate=0, dx=0, dy=0):
        p = self.P(x, y)
        self.text_px(p[0] + dx * SS, p[1] + dy * SS, s, size, bold, rotate)

    def save(self, path):
        out = self.img.resize((W, H), Image.LANCZOS)
        out.save(path, optimize=True)
        return out
