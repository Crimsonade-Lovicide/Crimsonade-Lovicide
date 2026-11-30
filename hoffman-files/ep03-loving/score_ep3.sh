#!/bin/bash
# Story-order reel of the Ep. 3 3D scenes, scored with the three Epidemic Sound cues.
# Usage: ./score_ep3.sh [renders dir] [out.mp4]   (defaults: renders/, renders/ep3_3d_scored.mp4)
# Needs music/shifting_angles.mp3, music/reflections.mp3, music/moon_child.mp3 (not committed: licensed tracks,
# downloaded through the channel's Epidemic Sound account). Cue offsets are for the full tracks.
cd "$(dirname "$0")"
R=${1:-renders}; OUT=${2:-renders/ep3_3d_scored.mp4}; M=music; T=$(mktemp -d)
F=../ep01-hot-coffee/fonts/PlexMonoSemi.ttf
: > $T/list.txt
for n in L3 L1 L4 L5 L5B L7 L9 L10 L3B; do
  ffmpeg -v error -y -framerate 12 -pattern_type glob -i "$R/$n/*.png" \
    -vf "drawtext=fontfile=$F:text='$n':fontsize=20:fontcolor=white@0.6:x=20:y=20,format=yuv420p" -r 24 -c:v libx264 -crf 20 $T/$n.mp4
  echo "file '$T/$n.mp4'" >> $T/list.txt
done
ffmpeg -v error -y -f concat -safe 0 -i $T/list.txt -c copy $T/picture.mp4
# cue 1 (0-43 s): Shifting Angles from 44.7 s, so its entrance lands on the door at 20.3 s
# cue 2 (41-73 s): Reflections from 15 s;  cue 3 (71-108 s): Moon Child from 107.4 s, peaking as the map goes dark
ffmpeg -v error -y \
  -ss 44.7 -t 43 -i $M/shifting_angles.mp3 -ss 15 -t 32 -i $M/reflections.mp3 -ss 107.4 -t 37 -i $M/moon_child.mp3 \
  -filter_complex "[0]afade=t=in:d=3,afade=t=out:st=41:d=2,volume=0.9[a];\
[1]afade=t=in:d=2,afade=t=out:st=30:d=2,adelay=41000|41000,volume=1.0[b];\
[2]afade=t=in:d=2,afade=t=out:st=31:d=6,adelay=71000|71000,volume=0.9[c];\
[a][b][c]amix=inputs=3:normalize=0,alimiter=limit=0.9[m]" -map "[m]" -t 108 $T/score.wav
ffmpeg -v error -y -i $T/picture.mp4 -i $T/score.wav -c:v copy -c:a aac -b:a 192k -shortest "$OUT"
rm -rf $T; ls -la "$OUT"
