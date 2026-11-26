#!/usr/bin/env bash
# Round bowl, B4 refined (2026-11-25): build trials three at a time, then the raking-light pictures and the photo-matched views.
# A copy of round_run.sh that loads round_b4_trials.py.
#   bash Analizes_ocarinas/Low_voicing/round_b4_run.sh s3-yA1 s3-yB1 ...
cd "$(dirname "$0")/../.." || exit 1
BL="/c/Program Files/Blender Foundation/Blender 5.1/blender.exe"
LV=Analizes_ocarinas/Low_voicing
one() {
  t="$1"
  PYTHONIOENCODING=utf-8 "$BL" -b --factory-startup --python "$LV/round_b4_trials.py" -- --only "P4:$t" > "$LV/night_logs/$t.log" 2>&1
  PYTHONIOENCODING=utf-8 python "$LV/night_views.py" "$t" >> "$LV/night_logs/$t.log" 2>&1
  PYTHONIOENCODING=utf-8 "$BL" -b --factory-startup --python "$LV/round_views.py" -- "$t" --engine eevee >> "$LV/night_logs/$t.log" 2>&1
  echo "$t done: $(grep -c 'BUILD FAILED' "$LV/night_logs/$t.log") failed"
}
export -f one
export BL LV
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'
