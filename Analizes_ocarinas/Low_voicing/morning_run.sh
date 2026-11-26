#!/usr/bin/env bash
# Batch 2 (2026-11-25, morning): build trials three at a time, then their raking-light pictures.
#   bash Analizes_ocarinas/Low_voicing/morning_run.sh s3-mH1 s3-mH2 ...
cd "$(dirname "$0")/../.." || exit 1
BL="/c/Program Files/Blender Foundation/Blender 5.1/blender.exe"
LV=Analizes_ocarinas/Low_voicing
one() {
  t="$1"
  PYTHONIOENCODING=utf-8 "$BL" -b --factory-startup --python "$LV/morning_trials.py" -- --only "P4:$t" > "$LV/night_logs/$t.log" 2>&1
  PYTHONIOENCODING=utf-8 python "$LV/night_views.py" "$t" >> "$LV/night_logs/$t.log" 2>&1
  echo "$t done: $(grep -c 'BUILD FAILED' "$LV/night_logs/$t.log") failed"
}
export -f one
export BL LV
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'
