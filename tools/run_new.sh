cd /home/claude/tw
v=2967211254
[ -s a_$v.wav ] || ffmpeg -v error -y -i a_$v.m4a -ac 1 -ar 16000 -c:a pcm_s16le a_$v.wav
rm -f a_$v.m4a
python3 tr.py $v > trnew.log 2>&1
