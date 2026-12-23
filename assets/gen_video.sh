#!/bin/bash
set -e
cd "G:/大三课程/融合新闻创作/网页/2/榨菜新闻"
mkdir -p video

IMGS=("背景图片1.png" "文稿1.png" "step1.png" "step2.png" "step3.png" "根茎类.png" "社区-食材.png" "文稿3.png")
N=${#IMGS[@]}

INPUTS=""
for img in "${IMGS[@]}"; do
  INPUTS="$INPUTS -i image/$img"
done
INPUTS="$INPUTS -i image/logo.png"

FC=""
for ((i=0;i<N;i++)); do
  FC+="[$i:v]scale=3200:-1,zoompan=z='min(zoom+0.0010,1.22)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=125:s=1280x720:fps=25,format=yuv420p,setsar=1[v$i];"
done

CHAIN="[0:v]"
for ((k=1;k<N;k++)); do
  off=$((4*k))
  if [ $k -eq $((N-1)) ]; then out="xall"; else out="x$k"; fi
  CHAIN+="[v$k]xfade=transition=fade:duration=1:offset=$off[$out];"
done
CHAIN="${CHAIN%;};"

TOTAL=$((5*N-(N-1)))
FADEOUT=$((TOTAL-2))

FULL="${FC}${CHAIN}[${N}:v]scale=96:-1,format=rgba[wm];[xall][wm]overlay=W-w-20:H-h-16,fade=t=in:st=0:d=1,fade=t=out:st=${FADEOUT}:d=2,format=yuv420p[vout]"

eval ffmpeg -y $INPUTS -filter_complex "\"$FULL\"" -map '"[vout]"' -c:v libx264 -preset medium -crf 24 -pix_fmt yuv420p -movflags +faststart -an video/zhacai_duanpian.mp4

ls -l video/
echo DONE
