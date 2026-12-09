#!/bin/bash
# Scratch: run named override sets in parallel; args are "suffix key=value ..." strings.
cd /Volumes/Projects_SS/Parametric_alto_C_Ocarina || exit 1
S="$(dirname "$0")"
for spec in "$@"; do
  set -- $spec; suffix=$1
  (blender -b --factory-startup --python tools/geometry_check_variant.py -- P4-bowl-sculpt-grip 75 $spec --renders > "$S/build_$suffix.log" 2>&1; echo "$suffix exit $?") &
done
wait
