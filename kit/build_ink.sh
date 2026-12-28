#!/bin/bash
# bash kit/build_ink.sh stories/<slug>  ->  /tmp/shorts/<slug>/<slug>.mp4 + qa.png   (ink style: narrate.py + ink.py)
set -e
K=$(cd "$(dirname "$0")" && pwd); export PYTHONPATH=$K; D=$(cd "$1" && pwd); N=$(basename "$D"); O=/tmp/shorts/$N; mkdir -p $O; cp "$D"/*.* $O/; cd $O
python3 $K/narrate.py; python3 sound.py; python3 $K/inkmix.py; python3 story.py render
ffmpeg -y -loglevel error -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 21 -preset veryfast -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $N.mp4
ffmpeg -y -loglevel error -i $N.mp4 -vf "fps=1/1.25,scale=200:-1,tile=10x5" -frames:v 1 qa.png
ffprobe -v error -show_entries stream=codec_name,width,height,duration -show_entries format=size -of compact $N.mp4; python3 $K/heard_ink.py $N.mp4
