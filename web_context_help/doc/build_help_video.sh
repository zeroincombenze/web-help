#!/bin/bash
# Build a help video from gif_creator clips (see filtering_video.rst).
# usage: SUBS=subs.txt CREDITS=credits.txt build_help_video.sh OUT.mp4 CLIP1.gif [CLIP2.gif|DIR ...]
#   SUBS     lines "start_seconds|text" (the last one lasts until the end of the main clip)
#   CREDITS  one line of text per credits line
# Optional env: SEC_PER_FRAME (1.4), HOLD (8, seconds the last frame is held),
#   SLOW_FRAMES (0) and SLOW_SPF: the first SLOW_FRAMES frames last SLOW_SPF seconds each
set -e
[ $# -ge 2 ] && [ -f "$SUBS" ] && [ -f "$CREDITS" ] || {
  echo "usage: SUBS=subs.txt CREDITS=credits.txt $0 OUT.mp4 CLIP1.gif [CLIP2.gif ...]"; exit 1; }
OUT=$(readlink -f "$1"); shift
SUBS=$(readlink -f "$SUBS"); CREDITS=$(readlink -f "$CREDITS")
FONT=/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf
SPF=${SEC_PER_FRAME:-1.4}; HOLD=${HOLD:-8}; SLOWN=${SLOW_FRAMES:-0}; SLOWS=${SLOW_SPF:-$SPF}; W=1280; H=568
esc() { echo "$1" | sed -e 's/:/\\:/g' -e 's/%/\\\\%/g'; }   # drawtext: escape : and %
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
mkdir "$T/seq"; n=1
for g in "$@"; do
  mkdir "$T/x"
  if [ -d "$g" ]; then cp "$g"/*.png "$T/x/"   # a directory of numbered png frames
  else ffmpeg -loglevel error -i "$g" -fps_mode passthrough "$T/x/%04d.png" 2>/dev/null; fi
  for f in "$T"/x/*.png; do cp "$f" "$T/seq/$(printf %04d $n).png"; n=$((n+1)); done
  rm -r "$T/x"
done
FRAMES=$((n-1))
END=$(python3 -c "print($SLOWN*$SLOWS+($FRAMES-$SLOWN)*$SPF+$HOLD)")
mapfile -t SUBL < "$SUBS"
VF=""
for i in "${!SUBL[@]}"; do
  a=${SUBL[$i]%%|*}; t=$(esc "${SUBL[$i]#*|}")
  if [ $((i+1)) -lt ${#SUBL[@]} ]; then nx=${SUBL[$((i+1))]%%|*}; else nx=$END; fi
  VF="$VF,drawtext=fontfile=$FONT:text='$t':fontsize=30:fontcolor=white:box=1:boxcolor=black@0.65:boxborderw=10:x=(w-text_w)/2:y=h-60:enable='between(t,$a,$nx)'"
done
if [ "$SLOWN" -gt 0 ]; then   # per-frame durations through the concat demuxer
  : > "$T/frames.txt"
  for i in $(seq 1 $FRAMES); do
    d=$SPF; [ $i -le $SLOWN ] && d=$SLOWS
    printf "file '%s'\nduration %s\n" "$T/seq/$(printf %04d $i).png" "$d" >> "$T/frames.txt"
  done
  printf "file '%s'\n" "$T/seq/$(printf %04d $FRAMES).png" >> "$T/frames.txt"
  IN=(-f concat -safe 0 -i "$T/frames.txt")
else
  IN=(-framerate 1/$SPF -i "$T/seq/%04d.png")
fi
ffmpeg -loglevel error -y "${IN[@]}" \
  -vf "scale=$W:$H,tpad=stop_mode=clone:stop_duration=$HOLD$VF,format=yuv420p" \
  -c:v libx264 -r 25 "$T/main.mp4"
mapfile -t CRL < "$CREDITS"
CV=""
for i in "${!CRL[@]}"; do
  CV="$CV${CV:+,}drawtext=fontfile=$FONT:text='$(esc "${CRL[$i]}")':fontsize=34:fontcolor=white:x=(w-text_w)/2:y=h+$i*90-t*50"
done
ffmpeg -loglevel error -y -f lavfi -i "color=black:s=${W}x${H}:d=16:r=25" \
  -vf "$CV,format=yuv420p" -c:v libx264 "$T/credits.mp4"
printf "file '%s'\nfile '%s'\n" "$T/main.mp4" "$T/credits.mp4" > "$T/list.txt"
ffmpeg -loglevel error -y -f concat -safe 0 -i "$T/list.txt" -c copy "$OUT"
echo "$OUT: $FRAMES frames, subtitles until $END s"
