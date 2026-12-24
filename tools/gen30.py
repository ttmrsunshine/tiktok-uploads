import json
R='/home/claude/clips/w28'; C={}
def go(n,st,ti,segs,**k): c=dict(name=n,root=R,style=st,title=ti,segs=segs); c.update(k); C[n]=c
def S(c,a,b,w='',**k): return dict(clip=c,t0=a,t1=b,w=w,**k)
def X(n,at,db=-3,**k): return dict(n=n,at=at,db=db,**k)
# Ricci VOD 2964616214 (20./21.12., Solo Q Top Champ) - Bild immer gleichzeitig
go('V1','B',["WHEN THE ROUND STARTS WHILE","YOU'RE ON THE *TOILET*"],[
 S('R4',32.3,33.7,"I@32.4 feel@32.72 BAD,@33.04 but@33.28 like...@33.44",cx=960,gz=1.2),
 S('R4',35.1,36.4,"I@35.2 couldn't@35.28 do@35.52 NOTHING,@35.68 bro!@36.0",cx=960,gz=1.2),
 S('R4',41.92,43.75,"I@42.0 couldn't@42.16 just@42.48 get@42.64 OFF@42.8 the@42.96 TOILET!@43.04",cx=520,cy=676,gz=1.3),
 S('R4',44.48,46.2,"It's@44.56 like@44.72 I@44.8 was@44.88 GLUED@44.96 on@45.28 the@45.36 TOILET!@45.44",cx=960,gz=1.2),
 S('R4',50.62,52.0,"You@50.72 know@50.8 what@50.96 I@51.12 MEAN?!@51.28",cx=960,gz=1.2)],
 lev=9,title_end=2.7,music='n_ukulele',music_ss=8.0,mcut=[[[2,43.0],.75]],sfx=[X('vineboom',[2,43.1],-5)],flash=[[2,41.94]])
if __name__=='__main__':
    for n,c in C.items(): json.dump(c,open(f'{R}/cfg/{n}.json','w'))
