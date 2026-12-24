cd /home/claude/tw
for v in "$@"; do [ -s a_$v.wav ] && [ ! -e a_$v.mp4 ] && continue; rm -f a_$v.*; yt-dlp -q -N 8 -f Audio_Only -o a_$v.mp4 https://www.twitch.tv/videos/$v && ffmpeg -v error -y -i a_$v.mp4 -ar 16000 -ac 1 -c:a pcm_s16le a_$v.wav && rm a_$v.mp4; done; echo done > dl.flag
