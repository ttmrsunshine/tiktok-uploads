cd /home/claude/clips/w28
for k in "$@"; do
  if python3 /home/claude/r5/r9.py cfg/$k.json > log_$k.txt 2>&1 && python3 /home/claude/r5/mix9.py cfg/$k.json > mix_$k.txt 2>&1; then
    f=$(python3 flick.py $k 2>&1 | grep -v -i warn | tail -1); p=$(python3 panel.py $k 2>&1 | grep -v -i warn | tail -1)
    echo "OK $k $(date +%H:%M:%S) | $(tail -1 mix_$k.txt) | $f | $p" >> done.txt
  else echo "FAIL $k $(date +%H:%M:%S)" >> done.txt; fi
done; echo "END" >> done.txt
