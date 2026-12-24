import json
R='/home/claude/clips/w28'; C={}
def go(n,st,ti,segs,**k): c=dict(name=n,root=R,style=st,title=ti,segs=segs); c.update(k); C[n]=c
def S(c,a,b,w='',**k): return dict(clip=c,t0=a,t1=b,w=w,**k)
def X(n,at,db=-3,**k): return dict(n=n,at=at,db=db,**k)
G=lambda c,t,cx=960,cy=566,gz=1.0: dict(clip=c,t0=t,cx=cx,cy=cy,gz=gz)
# U1 = Turnier 19.12. VOD 2963406709 ab 4185 s | U3a ab 3531 | U3b ab 3566 (Chatwort verpixelt) | U4 ab 1860 | U5 ab 2598 | U6 ab 3698 | U7 ab 932 | U8 ab 1128
go('Q1','B',["WHEN YOUR *ROCKET LEAGUE*","FRIEND TRIES *SIEGE*"],[
 S('U1',33.55,36.95,"MIZU@33.84 CAN'T@34.4 PARK@34.64 THERE!@34.96 A@35.52 CHIRP@35.76 out@36.08 of@36.16 AIDEN@36.24 TAX!@36.56",game=G('U1',27.4,1480,655,2.25)),
 S('U1',83.3,85.85,"Did@83.44 KAZ@83.68 just@84.0 HIT@84.16 him@84.32 with@84.4 some@84.56 ROCKET@84.64 LEAGUE@84.88 COMMS?!@85.28",game=G('U1',74.05,1450,640,2.35)),
 S('U1',88.3,92.9,"What'd@88.4 he@88.56 SAY?@88.64 I@88.88 MISSED@88.96 that!@89.12 WHAT@89.44 A@89.52 SAVE!@89.6 WHAT@89.92 A@90.08 SAVE!@90.16 WHAT@90.64 A@90.8 SAVE!@90.96",game=G('U1',76.6,1450,640,2.35)),
 S('U1',94.65,97.25,"MIZU's@94.8 MENTALLY@95.28 CHALKED@95.68 now!@96.08 It's@96.32 GOTTA@96.48 be!@96.96",game=G('U1',83.0,424,950,3.26)),
 S('U1',148.5,150.15,"Now@148.64 we@148.88 have@148.96 a@149.04 MIZU@149.12 1V4!@149.68",cx=990,gz=1.0),
 S('U1',151.85,158.0,"A@152.0 THOUSAND@152.16 GIFTED,@152.56 BEAULO,@152.96 if@153.44 MIZU@153.6 WINS@153.9 THIS@154.24 OH@156.4 MY@156.72 GOSH!@157.12",game=G('U1',151.28,990))],
 title_end=2.6,music='n_phonk',music_ss=10.85,mcut=[[[2,88.93],.5],[[5,155.85],.6]],sfx=[X('oof',[5,155.92],-3)],flash=[[1,83.32],[4,148.52]])
go('Q3','A',["WHEN THE PRO TRASH TALKS","THE ROCKET LEAGUE GUY"],[
 S('U3a',5.1,10.75,"YO,@5.24 MIZU,@5.48 sorry@5.96 you@6.28 got@6.36 STUCK@6.52 with@6.84 a@7.0 SORRY-ASS@7.24 TEAM!@8.12 I@9.0 LOVE@9.08 it!@9.24 I@9.56 LOVE@9.64 the@9.8 CHIRP!@9.96",game=G('U3a',.15,1570,640,1.81)),
 S('U3b',1.75,4.15,"OH,@1.92 MIZU@2.4 with@3.04 some@3.2 shit@3.6 TALK!@3.92",game=G('U3bp',.1,1500,640,2.35)),
 S('U3b',4.15,5.55,"\"I@4.24 KILLED@4.32 YOU,@4.56 D**_S***@4.8 PLAYER!\"@5.28",game=G('U7',1.15,960,600,1.2),mute=[(4.78,5.26)]),
 S('U3b',5.55,7.3,"PRO:_\"TRUE\"@5.85",game=G('U3b',6.55,1500,640,2.35),mute=[(5.5,7.35)]),
 S('U3b',11.4,13.5,"PRO:_\"AT_LEAST@11.6 YOU'RE_HAVING@11.62 A_GOOD_TIME\"@12.3",game=G('U3b',10.55,1520,640,2.0),mute=[(11.35,13.55)]),
 S('U6',16.85,20.75,"He's@16.96 like,@17.2 NAH,@17.36 YOU@17.76 SUCK!@17.92 MIZU,@19.12 MAN!@19.84 I@20.0 LOVE@20.08 MIZU!@20.16",game=G('TR3p',.1))],
 title_end=2.6,music='n_hiphop3',music_ss=47.5,mcut=[[[3,5.6],.35]],sfx=[X('vineboom',[3,5.85],-4)],flash=[[1,1.77],[5,16.87]])
go('Q4','B',["WHEN YOUR *COACH* IS","A *DOUBLE AGENT*"],[
 S('U4',16.05,19.36,"Yo,@16.16 LADIES@16.32 and@16.56 GENTS,@16.64 we@17.28 got@17.44 the@18.24 MOTIVATIONAL@18.4 SPEAKER!@18.96",game=G('U4',16.05,1010,489,1.0)),
 S('U4',64.7,68.35,"I'm@64.8 gonna@64.96 go@65.04 CHIRP@65.12 AIDEN@65.44 TAX@65.84 right@66.16 now,@66.32 I'm@66.48 gonna@66.64 GET@66.88 in@66.96 their@67.04 HEAD@67.2 for@67.44 you@67.52 GUYS,@67.6 all@67.84 RIGHT?@67.92",game=G('U8',13.0)),
 S('U4',94.45,95.6,"*JOINS_ENEMY_CALL*@94.5",game=G('U4',94.45,960,560,1.0),mute=[(94.4,95.62)]),
 S('U4',95.6,101.22,"I@95.76 LOVE@95.84 YOU,@95.92 AIDEN@96.08 TAX!@96.4 RICCI?@97.76 HI,@98.64 AIDEN@98.88 TAX!@99.28 Yeah,@99.92 you@100.16 guys@100.24 are@100.4 looking@100.48 GOOD@100.72 right@100.88 NOW!@101.04",game=G('U8',21.75))],
 title_end=2.6,music='n_backbeat',music_ss=1.54,mvol=[[[3,95.6],[3,99.8],-3.5]],vvol=[[[3,95.7],[3,96.78],7],[[3,97.6],[3,98.25],15],[[3,98.5],[3,99.75],12]],mcut=[[[2,94.5],1.1]],sfx=[X('ding',[2,94.55],-8),X('fah',[3,96.72],-9,len=.85)],flash=[[1,64.72],[3,95.62]])
go('Q5','A',["WHEN YOU'RE TOO BROKE","FOR BEAULO'S BUNDLE"],[
 S('U5',20.05,23.35,"You@20.16 could@20.32 BUY@20.48 a@20.72 LOT@20.8 of@20.96 BEAULO@21.12 BUNDLES,@21.76 BABY,@22.4 in@22.72 the@22.8 SHOP!@22.96",game=G('U5',50.1,640,690,1.25)),
 S('U5',54.1,57.45,"THERE@54.24 we@54.48 GO!@54.64 BANG!@55.2 See@56.16 how@56.32 EASY@56.4 it@56.56 is@56.64 to@56.8 FIND@56.88 that@57.12 THING?@57.28",game=G('U5',53.72,570,690,1.25)),
 S('U5',59.95,62.1,"WAIT...@60.08 observer@60.32 DOESN'T@60.8 HAVE@61.12 IT!@61.36",cx=600,cy=690,gz=1.25),
 S('U5',63.65,68.05,"NO,@63.76 come@64.4 ON!@64.64 What@65.2 the@65.36 FLIP?!@65.44 No...@66.16 I'm@66.72 BROKE,@66.88 I'm@67.36 BROKE!@67.6",cx=640,cy=690,gz=1.25),
 S('U5',69.3,70.95,"I'll@69.44 SLIDE@69.76 a@70.16 CODE!@70.32",cx=640,cy=690,gz=1.25)],
 title_end=2.6,music='n_circuit',music_ss=16.75,mvol=[[[1,54.1],[1,57.45],-3]],vvol=[[[3,65.1],[3,65.95],8],[[3,66.65],[3,68.05],6]],mcut=[[[2,61.45],.8]],sfx=[X('awkward',[2,61.55],-8),X('kaching',[4,70.45],-7)],flash=[[1,54.12]])
go('Q6','B',["HOW MANY THINGS DID RICCI","NAME AFTER *HIMSELF?*"],[
 S('ND',9.95,13.55,"You@10.08 gotta@10.24 TRY@10.48 it,@10.64 man.@10.8 That's@10.96 the@11.12 RICCI@11.2 SIGHT!@11.6 Oh,@12.0 THAT'S@12.24 the@12.32 RICCI@12.4 SIGHT?!@12.8 HOLD@13.12 ON!@13.2",game=G('ND',1.3)),
 S('NA',8.25,9.7,"for@8.32 TEN@8.4 RICCI@8.64 CHARMS!@9.04",game=G('NA',6.85)),
 S('NE',9.92,11.95,"KAZ,@10.0 NO@10.4 RICCI@10.56 BARREL?!@10.96 WOW!@11.44",game=G('TR3',16.2)),
 S('NF',12.05,13.95,"Not@12.16 even@12.32 a@12.4 RICCI@12.48 RELOAD@12.88 will@13.2 HELP!@13.36",game=G('U8',2.0)),
 S('U4',25.95,27.35,"I@26.08 want@26.16 to@26.24 SEE@26.32 RICCI@26.48 STRATS!@26.96",full=1,cam=[535,20,950,668],game=G('U8',13.0)),
 S('NG',13.32,15.1,"That's@13.44 the@13.6 RICCI@13.68 TECH!@14.16",game=G('NG',13.32),mute=[(14.45,15.2)])],
 title_end=2.6,music='n_hiphop',music_ss=11.12,sfx=[X('kaching',[5,14.2],-7)],flash=[[1,8.27],[2,9.94],[3,12.07],[4,25.97],[5,13.34]])
if __name__=='__main__':
    for n,c in C.items(): json.dump(c,open(f'{R}/cfg/{n}.json','w'))
    print(len(C),'Configs')
