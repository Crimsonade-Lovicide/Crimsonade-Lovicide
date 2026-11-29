#!/bin/bash
# Ep. 3 look-check renders: 960x540, 8 samples, every 2nd frame (interpolated in the reel). Needs bpy 4.2, shapely, the fonts.
cd "$(dirname "$0")"
export PILOT_ROOT="${PILOT_ROOT:-$PWD}"; mkdir -p "$PILOT_ROOT/renders" "$PILOT_ROOT/blender"
for s in l1_door l3_house l3b_newer l4_jail l5_courthouse l5b_bench l7_letter l9_court l10_map; do
  n=$(echo $s | cut -d_ -f1 | tr a-z A-Z)
  echo "START $s $(date +%T)"
  RES=960x540 SAMPLES=8 GLARE=0 STEP=2 python3 blender/$s.py anim > "$PILOT_ROOT/renders/log_$s.txt" 2>&1
  echo "DONE $s $(date +%T) exit=$? frames=$(ls "$PILOT_ROOT"/renders/$n/*.png 2>/dev/null | wc -l)"
done
echo ALLDONE
