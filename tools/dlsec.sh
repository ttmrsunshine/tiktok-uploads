# dlsec.sh <vod> <name> <from s> <to s>
cd /home/claude/tw/v
f=$(date -u -d @$3 +%H:%M:%S); t=$(date -u -d @$4 +%H:%M:%S)
yt-dlp -q --no-warnings -N 6 -f "best[height<=1080]" --download-sections "*$f-$t" -o "$2.%(ext)s" "https://www.twitch.tv/videos/$1" && ls -la $2.* && ffprobe -v error -show_entries format=start_time,duration -of csv=p=0 $2.mp4
