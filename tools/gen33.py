import json
from gen31 import S,X,R
import gen31; C=gen31.C; C.clear(); go=gen31.go
DM=dict(cx=1390,cy=560,gz=1.05)
# Ricci VOD 2968056634 (25.12.) @4055 s: ruestet den DOOM Slayer aus, mochte Tachanka nie
go('Y1','B',["WHEN YOU HATE TACHANKA","BUT GET THE *DOOM* SKIN"],[
 S('J1',18.65,20.45,"Wait,@18.88 this@19.28 is@19.52 TOUGH!@19.84",**DM),
 S('J1',22.1,25.0,"Too@22.24 BAD@22.48 it's@22.64 on@22.88 fucking@23.04 TACHANKA!@23.28 I'm@24.0 NOT@24.08 PLAYING@24.24 THIS!@24.48 shit@24.64",**DM),
 S('J1',28.6,30.25,"Wait,@28.72 that's@28.96 ACTUALLY@29.12 AURA!@29.28",**DM),
 S('J1',36.4,38.75,"Yo,@36.56 I'm@36.72 gonna@36.88 have@36.96 to@37.04 be@37.12 a@37.2 TACHANKA@37.28 MAIN@37.92 now,@38.16 bro!@38.48",**DM)],
 lev=9,title_end=2.6,music='w_y1',music_ss=0,flash=[[3,36.42]])
for n,c in C.items(): json.dump(c,open(f'{R}/cfg/{n}.json','w'))
