#!/bin/bash
# Story-order reel of the Ep. 3 3D scenes, scored with three music cues.
# Usage: ./score_ep3.sh [renders dir] [out.mp4]   (defaults: renders/, renders/ep3_3d_scored.mp4)
# The tracks go in music/ (not committed). Each cue below: file, where to start in the track (s),
# where it starts in the reel (s), how long it plays (s), fade in, fade out (s), volume.
cd "$(dirname "$0")"
R=${1:-renders}; OUT=${2:-renders/ep3_3d_scored.mp4}; T=$(mktemp -d)
F=../ep01-hot-coffee/fonts/PlexMonoSemi.ttf

#       file                  track_in  reel_at  length  fade_in  fade_out  volume
CUE1=( music/cue1_tense.mp3   0         0        43      3        2         0.9 )  # arrest, jail; must hit hard at the door (0:20.3)
CUE2=( music/cue2_sorrow.mp3  0         41       32      2        2         1.0 )  # trial, exile, the letter
CUE3=( music/cue3_resolve.mp3 0         71       37      2        6         0.9 )  # Supreme Court, map (peak as it goes dark, ~1:33.6), last house

: > $T/list.txt
for n in L3 L1 L4 L5 L5B L7 L9 L10 L3B; do
  ffmpeg -v error -y -framerate 12 -pattern_type glob -i "$R/$n/*.png" \
    -vf "drawtext=fontfile=$F:text='$n':fontsize=20:fontcolor=white@0.6:x=20:y=20,format=yuv420p" -r 24 -c:v libx264 -crf 20 $T/$n.mp4
  echo "file '$T/$n.mp4'" >> $T/list.txt
done
ffmpeg -v error -y -f concat -safe 0 -i $T/list.txt -c copy $T/picture.mp4

chain() {  # input index, cue array name, output label
  local -n c=$2; local d=$((${c[2]} * 1000))
  echo "[$1]afade=t=in:d=${c[4]},afade=t=out:st=$(echo "${c[3]} - ${c[5]}" | bc):d=${c[5]},adelay=$d|$d,volume=${c[6]}[$3]"
}
ffmpeg -v error -y \
  -ss ${CUE1[1]} -t ${CUE1[3]} -i ${CUE1[0]} -ss ${CUE2[1]} -t ${CUE2[3]} -i ${CUE2[0]} -ss ${CUE3[1]} -t ${CUE3[3]} -i ${CUE3[0]} \
  -filter_complex "$(chain 0 CUE1 a);$(chain 1 CUE2 b);$(chain 2 CUE3 c);[a][b][c]amix=inputs=3:normalize=0,alimiter=limit=0.9[m]" \
  -map "[m]" -t 108 $T/score.wav
ffmpeg -v error -y -i $T/picture.mp4 -i $T/score.wav -c:v copy -c:a aac -b:a 192k -shortest "$OUT"
rm -rf $T; ls -la "$OUT"
