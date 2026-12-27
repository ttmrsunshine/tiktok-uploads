import json
from gen31 import S,X,BC,R
import gen31; C=gen31.C; C.clear(); go=gen31.go
D=dict(cx=960,cy=540,gz=1.0); LC=[872,322,738,440]
G=lambda t:dict(clip='AC3',t0=t)
# Beaulo VOD 2966389650 (23.12.) @4340 s Angebot -> gleiches Match @4972 s Tod als DOOM-Tachanka -> @5019 s DOOM-Siegerpose (Bild) -> @5090 s "Refund it!" (Ton+Cam)
# Unteres Bild bei den letzten 3 Teilen bewusst = Siegerpose desselben Matches (Cam laeuft auf dem Warteschirm ohne Spielbild)
go('A1','B',["WHEN CHAT PAYS YOU FOR","AN *ACE* YOU *NEVER GOT*"],[
 S('AC1',4.68,7.85,"FIVE@4.8 GIFTED@5.2 if@5.76 you@6.0 ACE@6.16 this@6.87 GAME!@7.28",cx=1010,cy=440,gz=1.3),
 S('AC3',566.95,568.25,"",**D),
 S('AC3',569.2,571.55,"Are@569.32 you@569.56 fucking@569.72 KIDDING@570.36 ME?!@571.16",**D),
 S('AC2',21.45,23.7,"I@21.6 DIDN'T@21.68 drop@21.84 a@22.24 fucking@22.4 ACE!@22.8",cam=LC,game=G(613.6),**D),
 S('AC2',26.7,27.85,"that's@26.8 NOT@27.12 ALLOWED!@27.28",cam=LC,game=G(615.85),**D),
 S('AC2',29.9,33.7,"I'm@29.92 NOT@30.08 accepting@30.16 that!@30.48 Get@30.72 that@30.88 OUT@31.04 of@31.2 there!@31.28 REFUND_IT!@31.76 REFUND_IT!@32.5",cam=LC,game=G(618.98),**D)],
 lev=9,title_end=2.9,music='w_a1',music_ss=0,sfx=[X('vineboom',[1,567.95],-6)],flash=[[3,21.47]],**BC)
if __name__=='__main__':
    for n,c in C.items(): json.dump(c,open(f'{R}/cfg/{n}.json','w'))
