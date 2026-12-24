# getc.sh file regex-list -> c/<name>.mp4
i=0; while IFS= read -r l; do u=$(echo "$l"|grep -o 'https.*'); s=$(echo "$u"|sed 's#.*/clip/##;s#-.*##'); [ -s c/$s.mp4 ] || yt-dlp -q -f "best[height<=1080]" -o "c/$s.mp4" "$u" </dev/null 2>/dev/null & i=$((i+1)); [ $((i%5)) = 0 ] && wait; done; wait
