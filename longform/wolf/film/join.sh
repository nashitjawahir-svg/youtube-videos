cd /home/user/youtube-videos/build; mkdir -p seg
for i in 0 1 2 3; do s=$((i*6849)); [ -f seg/$i.ok ] || { ffmpeg -v error -y -framerate 24 -start_number $s -i w24/%05d.jpg -frames:v 6849 -vf "hqdn3d=6:4:9:7" -c:v libx264 -threads 1 -preset veryfast -crf 21 -pix_fmt yuv420p -color_range tv seg/$i.mp4 && touch seg/$i.ok; } & done; wait
printf "file '%s.mp4'\n" 0 1 2 3 > seg/l.txt
ffmpeg -v error -y -f concat -safe 0 -i seg/l.txt -i wolf.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=14 -c:a aac -b:a 160k -ar 44100 -shortest -movflags +faststart wolf-full.mp4
ffprobe -v error -show_entries format=duration,size -of csv wolf-full.mp4
