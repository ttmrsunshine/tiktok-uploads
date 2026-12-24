# trC.sh VOD AB_SEKUNDE : Ton laden, ab Sekunde umwandeln, Transkript mit richtigen Zeiten -> trC_VOD.txt
cd /home/claude/tw; v=$1; a=$2
yt-dlp -q -N 8 -f Audio_Only -o c_$v.mp4 https://www.twitch.tv/videos/$v && ffmpeg -v error -y -ss $a -i c_$v.mp4 -ar 16000 -ac 1 -c:a pcm_s16le c_$v.wav; rm -f c_$v.mp4
sed "s/f'a_{v}.wav'/f'c_{v}.wav'/; s/pos=0; o=open(f.tr_{v}.txt.,.w.)/pos=0; OFF=$a; o=open(f\"trC_{v}.txt\",\"w\")/; s/{pos\/16000+ls:.1f}/{OFF+pos\/16000+ls:.1f}/g; s/pos+=len(x)/pos+=max(len(x),1600)/" tr.py > trCx.py
python3 trCx.py $v > trC.log 2>&1; echo FERTIG >> trC.log
