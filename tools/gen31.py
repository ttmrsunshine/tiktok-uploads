import json
R='/home/claude/clips/w28'; C={}
def go(n,st,ti,segs,**k): c=dict(name=n,root=R,style=st,title=ti,segs=segs); c.update(k); C[n]=c
def S(c,a,b,w='',**k): return dict(clip=c,t0=a,t1=b,w=w,**k)
def X(n,at,db=-3,**k): return dict(n=n,at=at,db=db,**k)
BC=dict(cam=[0,444,378,222],cw=.66,camgrade='eq=gamma=1.28:contrast=1.06:saturation=1.08')
SL=dict(cx=975,cy=512,gz=1.4)
# Beaulo VOD 2966931651 @9284 s: Chat fragt, ob sich Siege wieder lohnt -> Vital-Signal-Menue -> oeffnet Tachanka -> DOOM Slayer (Bild gleichzeitig)
go('W1','B',["WHEN BRO ASKS IF *SIEGE*","IS WORTH *COMING BACK* TO"],[
 S('D1',29.35,33.05,"Think@29.66 coming@29.82 back@30.06 to_SIEGE@30.14 is@30.54 WORTH_IT?!@30.7 Yeah_bro,@31.1 we@31.74 got@31.89 DOOM_GUY!@32.05",cx=960,cy=512,gz=1.4),
 S('D1',33.05,34.7,"We@33.09 got@33.33 DOOM_GUY,@33.49 dude!@34.21",cx=720,cy=512,gz=1.4),
 S('D1',35.95,38.0,"HOP_ON,_BRO!@36.21",**SL)],
 lev=9,title_end=2.7,music='w_pianodoom',music_ss=0,vvol=[[.2,1.25,5]],mvol=[[0,1.65,-5],[[2,36.30],[2,37.25],2.5],[[2,37.25],[2,38.0],3.5]],flash=[[2,36.333]],**BC)
if __name__=='__main__':
    for n,c in C.items(): json.dump(c,open(f'{R}/cfg/{n}.json','w'))
