#!/usr/bin/env bash
# Round bowl, the left thumb hole moved (2026-11-25): build trials three at a time, then the raking-light pictures and the photo-matched views.
# A copy of round_b4_run.sh that loads round_h7_trials.py, with this machine's Blender and Python (BL, PY; override from the environment).
#   bash Analizes_ocarinas/Low_voicing/round_h7_run.sh s3-zA1 s3-zR2 ...
cd "$(dirname "$0")/../.." || exit 1
BL="${BL:-$HOME/Applications/Blender-5.1.2.app/Contents/MacOS/Blender}"   # 5.1.2: the committed records' version (5.2 needs machine_compat.py)
PY="${PY:-$HOME/.venvs/ocarina/bin/python}"
export OCARINA_PYTHON="${OCARINA_PYTHON:-$PY}"      # cavity_mode.find_python reads it
LV=Analizes_ocarinas/Low_voicing
one() {
  t="$1"
  PYTHONIOENCODING=utf-8 "$BL" -b --factory-startup --python "$LV/round_h7_trials.py" -- --only "P4:$t" > "$LV/night_logs/$t.log" 2>&1
  PYTHONIOENCODING=utf-8 "$PY" "$LV/night_views.py" "$t" >> "$LV/night_logs/$t.log" 2>&1
  PYTHONIOENCODING=utf-8 "$BL" -b --factory-startup --python "$LV/round_views.py" -- "$t" --engine eevee >> "$LV/night_logs/$t.log" 2>&1
  echo "$t done: $(grep -c 'BUILD FAILED' "$LV/night_logs/$t.log") failed"
}
export -f one
export BL PY LV
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'
