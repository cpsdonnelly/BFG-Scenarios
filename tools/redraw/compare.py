"""Side-by-side sheets: source crop (left) and redraw (right), for checking orientation and dimensions by eye."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "extracted")
_OLD = {
 "wr-the-trap": "warp_rift_shortlist/diagrams/the-trap.png",
 "m09-siege": "bfg_magazine_a/diagrams/m09-siege.png",
 "wr-commerce-raiders": "warp_rift_shortlist/diagrams/commerce-raiders.png",
 "m05-cadian-line": "bfg_magazine_a/diagrams/m05-cadian-line.png",
 "wr-solblade-kill-the-hive": "warp_rift_shortlist/diagrams/kill-the-hive.png",
 "nem-tearing-flanks": "nemesis_starblade/diagrams/nem-tearing-flanks.png",
 "wr-shattered-gate": "warp_rift_shortlist/diagrams/the-shattered-gate.png",
 "wr-eisner-incident": "warp_rift_shortlist/diagrams/the-eisner-incident.png",
 "m04-treasure-fleet": "bfg_magazine_a/diagrams/m04-treasure-fleet.png",
 "tv-patrol-war-b": "invasion_storm_tv/diagrams/tv-patrol-war-b.png",
 "tv-patrol-war-a": "invasion_storm_tv/diagrams/tv-patrol-war-a.png",
}
import json, sys
BATCH = sys.argv[1] if len(sys.argv) > 1 else "R1"
PAIRS = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else _OLD
out = os.path.join(ROOT, "redrawn", BATCH, "compare")
os.makedirs(out, exist_ok=True)
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
for k, src in PAIRS.items():
    a = Image.open(os.path.join(ROOT, src)).convert("RGB")
    b = Image.open(os.path.join(ROOT, "redrawn", BATCH, k + ".png")).convert("RGB")
    H = 700
    a = a.resize((int(a.width * H / a.height), H), Image.LANCZOS)
    b = b.resize((int(b.width * H / b.height), H), Image.LANCZOS)
    sheet = Image.new("RGB", (a.width + b.width + 60, H + 50), "white")
    sheet.paste(a, (20, 40)); sheet.paste(b, (a.width + 40, 40))
    d = ImageDraw.Draw(sheet)
    d.text((20, 6), "Source crop", font=f, fill="black"); d.text((a.width + 40, 6), "Redraw", font=f, fill="black")
    sheet.save(os.path.join(out, k + ".png"), optimize=True)
print("ok")
