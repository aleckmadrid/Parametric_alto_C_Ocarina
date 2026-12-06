#!/bin/bash
# Scratch: one line set per build id suffix (report lines, guard checks, ruler, exit corners).
cd /Volumes/Projects_SS/Parametric_alto_C_Ocarina
for x in "$@"; do id=P4-bowl-sculpt-grip-75-$x
  if [ ! -f addon_checks/$id.md ]; then echo "--- $x did not build:"; grep -n "Error\|bowl cut" "$(dirname "$0")/build_$x.log" | tail -3; continue; fi
  echo "===== $x"; grep -m1 "^Result:" addon_checks/$id.md | cut -c1-120; grep -o "Voicing hash \`[0-9a-f]*\`" addon_checks/$id.md
  grep -o "measured [0-9.]* mm deep, [0-9.]* mm of plastic under it, [0-9.]* mm over the windway's roof, the window's walls kept exactly to [0-9.]* mm" addon_checks/$id.md
  grep -o "[0-9.]* mm to the bowl's rim (z [0-9.]* mm)" addon_checks/$id.md; grep -o "V0 for this window with each: [0-9., ]*" addon_checks/$id.md
  grep "| \`\(bowl_local_plastic\|hole_seal_surface\|hole_to_voicing\|voicing_keepouts\|pocket_blend\|windway_floor_lip\|voicing_dimensions\)\`" addon_checks/$id.md | cut -d'|' -f2,3 | tr '\n' ';'; echo
  .venv/bin/python tools/scoop_ruler.py addon_out/$id/$id.stl | tail -1
  .venv/bin/python - <<P
import json, pathlib, sys, numpy as np
sys.path.insert(0, ".")
from tools import exit_corner_plastic as ecp, scoop_ruler as sr
from ocarina_addon import presets
stl = pathlib.Path("addon_out/$id/$id.stl"); g = json.loads(stl.with_name(stl.stem + "_checks.json").read_text())["measurements"]["voicing"]
V = sr.load_stl(stl).reshape(-1, 3)
e = ecp.measure(V, np.arange(len(V)).reshape(-1, 3), ecp.frame_of(presets.get_preset("P4-bowl-sculpt-grip")), g["window_length_mm"], 0.5 * g["windway_exit_width_mm"], g["windway_exit_height_mm"])
print("  EXIT CORNERS roof %.2f floor %.2f" % (e["roof"]["thinnest_mm"], e["floor"]["thinnest_mm"]))
P
done
