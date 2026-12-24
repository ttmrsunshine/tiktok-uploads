cd /home/claude/tw
yt-dlp -q -f 160p -N 8 -o lo_2966931651.mp4 https://www.twitch.tv/videos/2966931651
for v in 2966305505 2967247289 2967211254; do yt-dlp -q -f Audio_Only -N 8 -o a_$v.m4a https://www.twitch.tv/videos/$v && ffmpeg -v error -y -i a_$v.m4a -ac 1 -ar 16000 a_$v.wav && rm a_$v.m4a; done; echo done > dl2.flag
