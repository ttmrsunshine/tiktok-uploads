import json
from gen31 import S,X,R
import gen31; C=gen31.C; C.clear(); go=gen31.go
D=dict(cx=1010,cy=540,gz=1.0)
# Ricci VOD 2968947166 (26.12.) @11190 s: Mitspieler erschiesst ihn beim Fenster-Einstieg, Matchpoint, Ranked Solo/Duo
go('Z1','B',["WHEN YOUR TEAMMATE *TKS*","YOU ON *MATCH POINT*"],[
 S('R3',19.3,23.15,"What@21.44 the@21.68 fuck@21.84 was@22.24 THAT@22.4 FOR,@22.56 MIKE?!@22.88",**D),
 S('R3',28.1,30.75,"Why@28.32 are@28.56 you@28.64 TKING,@28.8 BRO?!@29.44 We're@29.68 down@29.84 THREE-ONE!@30.08",**D),
 S('R3',33.95,36.15,"Mike@34.16 got@34.56 ROCKED@34.72 after@35.12 he@35.36 TK'D@35.44 ME!@35.92",**D)],
 lev=9,title_end=2.05,music='n_devil',music_ss=0,sfx=[X('vineboom',[0,20.25],-6)],flash=[[2,33.97]])
for n,c in C.items(): json.dump(c,open(f'{R}/cfg/{n}.json','w'))
