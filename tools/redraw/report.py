"""Summarise the geometry JSON written next to every redraw: how well each printed map holds to scale."""
import json, glob, os
root = os.path.join(os.path.dirname(__file__), "..", "..", "extracted", "redrawn")
rows = []
for f in sorted(glob.glob(os.path.join(root, "R*", "*.json"))):
    d = json.load(open(f))
    s = d["scale"]
    rows.append((os.path.basename(os.path.dirname(f)), os.path.basename(f)[:-5], d["table_units"], s))
out = ["# Redraw geometry report", "",
       "Each redraw `X.png` has `X.json` beside it: the table frame, every zone, circle, line and label in table units (pixels of the printed picture, origin top-left, y down), the printed distances (`dimensions`, with the centimetres read from the labels) and a scale check. `units_per_cm` is the length of each printed arrow in picture units divided by its printed centimetres. When every arrow gives about the same value the picture is to scale and positions can be converted to cm directly. When they differ, use the printed centimetres, not pixel positions.", "",
       "| Batch | Map | Picture size | Printed distances | Units per cm (median) | To scale |", "|---|---|---|---|---|---|"]
ok = bad = none = 0
for b, n, tu, s in rows:
    if s["dimension_count"] == 0:
        none += 1; flag = "no printed distances"
    elif s["consistent"]:
        ok += 1; flag = "yes"
    else:
        bad += 1; flag = "no (%s to %s)" % (s["units_per_cm_min"], s["units_per_cm_max"])
    out.append("| %s | %s | %d x %d | %d | %s | %s |" % (b, n, tu[0], tu[1], s["dimension_count"], s["units_per_cm_median"] or "", flag))
out += ["", "Totals: %d maps; %d to scale, %d not to scale, %d with no printed distance." % (len(rows), ok, bad, none)]
open(os.path.join(root, "SCALE_REPORT.md"), "w").write("\n".join(out) + "\n")
print(out[-1])
