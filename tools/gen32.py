import json
from gen31 import S,X,BC,R
import gen31; C=gen31.C; C.clear(); go=gen31.go
DM=dict(cx=1020,cy=540,gz=1.0)
# Beaulo VOD 2967848210 (24.12., als Grinch verkleidet) @4040 s: DOOM/Vital-Signal-Menue, Ranked Solo/Duo Suche
go('X1','B',["WHEN THE *GRINCH* PLAYS","SIEGE ON *CHRISTMAS*"],[
 S('G5',30.5,33.75,"The@30.72 GRINCH@30.88 doesn't@31.36 like@31.6 being@31.76 faced@32.0 with@32.32 SOCIAL@32.48 CONFRONTATION!@32.8",**DM),
 S('G5',35.55,38.25,"You@35.68 did@35.84 say@36.08 MERRY@36.24 CHRISTMAS,@36.56 that's@36.96 kind@37.2 of@37.28 OUT_OF@37.44 CHARACTER!@37.68",**DM),
 S('G5',40.85,44.35,"Did@40.96 your@41.36 HEART@41.52 already@41.76 GROW?!@42.0 It's@42.56 TOO@42.8 EARLY@42.96 in@43.2 the@43.28 stream@43.44 for@43.76 that!@44.0",**DM),
 S('G5',45.5,48.95,"My@45.6 heart's@45.84 REALLY@46.08 GROWING@46.24 because@46.48 it's@46.64 fucking@46.8 getting@47.04 SWEATY@47.28 fuck@47.76 in_this@48.0 MASK!@48.32",**DM)],
 lev=9,title_end=2.7,music='n_ukulele',music_ss=30,sfx=[X('vineboom',[3,48.72],-6)],**BC)
go('X2','B',["WHEN YOU PLAY RANKED","IN A *GRINCH* MASK"],[
 S('G2',17.65,19.75,"How'd@18.0 he@18.16 get@18.4 THERE?!@18.64",cx=960,cy=540,gz=1.0),
 S('G2',19.95,22.0,"Where'd@20.16 the@20.56 NITRO@20.64 come@21.2 from?!@21.36",cx=900,cy=540,gz=1.0),
 S('G2',25.85,29.1,"Maybe@26.0 the...@26.16 maybe@26.48 the@26.72 MASK@26.8 was@27.28 BLOCKING@27.44 my@27.84 FIELD@28.32 of@28.56 VIEW!@28.64",cx=850,cy=540,gz=1.0),
 S('G2',42.9,46.5,"NO_ONE@43.04 CARED@43.44 who@43.68 I@43.92 WAS@44.0 until@44.24 I@44.48 PUT_ON@44.64 the@44.96 MASK!@45.12",cx=960,cy=480,gz=1.0)],
 lev=9,title_end=2.6,music='w_x2',music_ss=0,flash=[[3,42.92]],**BC)
if __name__=='__main__':
    for n,c in C.items(): json.dump(c,open(f'{R}/cfg/{n}.json','w'))
