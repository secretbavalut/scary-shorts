#!/bin/bash
# bash kit/build.sh stories/<slug>  ->  /tmp/shorts/<slug>/<slug>.mp4 + qa.png
set -e
K=$(cd "$(dirname "$0")" && pwd); export PYTHONPATH=$K; D=$(cd "$1" && pwd); N=$(basename "$D"); O=/tmp/shorts/$N; mkdir -p $O; cp "$D"/* $O/; cd $O
python3 $K/voice.py; python3 sound.py; python3 $K/mixvoice.py
n=$(python3 -c "import story;print(len(story.SC))")
python3 story.py render $(seq 1 2 $n) & a=$!; python3 story.py render $(seq 2 2 $n) & b=$!; wait $a; wait $b
for i in $(seq 1 $n); do echo "file scene$i.mp4"; done > l.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -c copy v.mp4
ffmpeg -y -loglevel error -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 25 -preset veryfast -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=14" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $N.mp4
ffmpeg -y -loglevel error -i $N.mp4 -vf "fps=1/2.4,scale=216:-1,tile=8x3" -frames:v 1 qa.png
ffprobe -v error -show_entries stream=codec_name,width,height,duration -show_entries format=size -of compact $N.mp4; python3 $K/heard.py $N.mp4
