import json,sys
R='/home/claude/clips/w28'; C={}
def go(n,st,ti,segs,**k): c=dict(name=n,root=R,style=st,title=ti,segs=segs); c.update(k); C[n]=c
def S(c,a,b,w='',**k): return dict(clip=c,t0=a,t1=b,w=w,**k)
def X(n,at,db=-3,**k): return dict(n=n,at=at,db=db,**k)
BC=dict(cam=[0,444,378,222],cw=.66,camgrade='eq=gamma=1.28:contrast=1.06:saturation=1.08')
SL=dict(cx=975,cy=512,gz=1.4)
MV=lambda t,cx,gz=1.0: dict(clip='D8m',t0=round(t-182,3),cx=cx,cy=505,gz=gz)   # MVP-Szene Doom Slayer 182.5-194.1 (Hase ab 190.4)
go('P1','B',["WHEN SIEGE *ACTUALLY*","ADDS *DOOM SLAYER*"],[
 S('D1',31.0,32.95,"Yeah,@31.06 bro,@31.3 we@31.54 got@31.62 DOOM@31.78 GUY!@32.2",game=MV(182.74,1180)),
 S('D1',32.95,34.55,"We@33.06 got@33.22 DOOM@33.38 GUY,@33.7 dude!@34.18",game=MV(184.72,840)),
 S('D1',38.95,44.75,"This@38.98 really@39.14 looks@39.38 like...@39.62 If@40.42 somebody@40.9 showed@41.3 me@41.46 a@41.62 SCREENSHOT@42.1 of@42.58 this,@42.66 I'd@42.82 be@43.06 like,@43.22 THAT'S@43.62 AI!@43.98",mute=[(41.74,42.08)],**SL),
 S('D1',47.25,49.15,"This@47.3 is@47.54 just@47.7 INSANE@47.86 to@48.26 see!@48.42",game=MV(186.5,850)),
 S('D1',74.0,75.75,"Dude,@74.06 that@74.54 is@74.62 just@74.78 SO@74.94 SICK!@75.18",game=MV(188.75,1120,1.1))],
 title_end=3.0,music='n_uberpunch',music_ss=54.65,sfx=[X('explosion',[0,32.06],-13,len=.9),X('vineboom',[2,44.46],-5)],mcut=[[[2,43.88],.95]],flash=[[2,38.97]],**BC)
go('P2','A',["WHEN YOUR ENEMY IS","LITERALLY IN THE GAME"],[
 S('T5',29.45,33.35,"OH@29.54 MY@29.94 GOSH!@30.1 He@32.1 KILLED@32.26 PHANTOM@32.58 TOO!@32.98"),
 S('T5',35.15,38.65,"Phantom@35.22 hopped@35.62 in@35.86 radio@36.02 and@36.34 got@36.5 shit@36.66 on!@36.98 NO@37.78 WAY!@38.18"),
 S('T5',42.25,48.95,"This@42.32 might@42.72 be@42.88 the@42.96 BEST@43.04 NOOB@43.28 we've@43.84 ever@44.0 SEEN!@44.16 I@44.56 mean,@44.64 what@44.8 can@44.88 you@44.96 do@45.04 when@45.2 he's@45.28 LITERALLY@45.44 in@45.76 the@45.84 GAME?!@45.92 Sammy@46.24 literally@47.12 has@47.52 an@47.68 OP@47.76 after@48.08 HIMSELF!@48.32",game=dict(clip='T5',t0=22.0))],
 title_end=2.8,music='n_hardmode',music_ss=2.7,mcut=[[[2,45.95],.6]],sfx=[X('vineboom',[2,46.2],-3)],flash=[[1,35.17]])
go('P3','B',["WHEN A *SPIDER* JOINS","THE *TOURNAMENT*"],[
 S('M3',10.5,13.9,"Oh,@10.6 there's@11.0 a@11.24 fucking@11.32 SPIDER@11.64 in@12.04 my@12.2 ROOM!@12.36 Oh,@13.16 shit!@13.48"),
 S('M3',14.7,17.85,"WHAT@14.76 THE...@14.92 fuck@15.0 WAS@15.24 THAT?!@15.36 WHAT@16.84 THE...@17.0 fuck@17.08 WAS@17.32 THAT?!@17.48"),
 S('M3',20.78,24.05,"Yo,@20.84 WHAT@21.16 THE...@21.3 fuck@21.4 WAS@21.7 THAT?!@21.96 Oh@23.24 my@23.48 GOSH.@23.64"),
 S('M3',25.05,26.65,"Who@25.12 AM@25.3 I@25.44 in,@25.6 AUSTRALIA?!@25.72")],
 title_end=2.8,cw=.86,music='n_mindchaos',music_ss=20.78,sfx=[X('violin',[1,15.8],-6,len=.9),X('vineboom',[3,26.3],-3)],flash=[[1,14.72]])
go('P4','A',["WHEN THE ROCKET LEAGUE GUY","EXPLAINS SIEGE TO YOU"],[
 S('M1',18.25,20.0,"I@18.32 feel@18.4 like@18.5 TWO@18.64 PEOPLE@18.8 DIED@18.96 before@19.2 I@19.36 even@19.52 GOT@19.68 THERE!@19.84"),
 S('M1',20.0,25.35,"Like,@20.1 isn't@20.5 the@20.8 WHOLE@20.9 POINT@21.08 of@21.2 me@21.34 being@21.7 on@22.18 the@22.26 MONTY?!@22.5 Like,@23.05 I@23.2 GO@23.3 FIRST,@23.45 get@23.62 INFO,@23.77 and@24.05 then@24.17 you@24.25 guys@24.33 PLAY@24.41 OFF.@24.57 Yeah,@24.8 yeah.@24.96",game=dict(clip='M1',t0=20.6)),
 S('M1',25.75,28.95,"We@26.08 gotta@26.16 SLOW@26.4 DOWN,@26.54 we@26.7 gotta@26.78 SLOW@27.02 DOWN,@27.2 BRO!@27.42 Breakthrough@27.8 with@28.16 MONTY,@28.24 you@28.56 should@28.64 START.@28.72",game=dict(clip='G1',t0=36.6))],
 title_end=2.4,music='n_moody',music_ss=14.78,sfx=[X('huh',[1,22.95],-5)],flash=[[1,20.02]])
go('P7','B',["WHEN YOU CALL *BEAULO*","AN *UNC* LIVE ON STREAM"],[
 S('T7',6.25,7.12,"You're@6.32 not@6.45 a@6.52 COFFEE@6.62 guy?@6.86",game=dict(clip='M1',t0=1.2)),
 S('T7',10.0,11.62,"Too@10.08 YOUNG@10.24 for@10.46 COFFEE,@10.62 you@11.02 know?@11.2",game=dict(clip='M1',t0=2.1)),
 S('T7',12.75,15.72,"Maybe@12.84 once@13.26 I@13.55 start@13.72 hitting@13.98 that@14.22 UNC@14.38 STATUS@14.7 like@14.95 YOU,@15.1 Beau,@15.36",game=dict(clip='M1',t0=3.7)),
 S('T7',17.0,18.85,"I'm@17.04 gonna@17.26 have@17.36 to@17.42 get@17.5 the@17.6 BLACK@17.68 COFFEES@17.92 going!@18.38",game=dict(clip='M1',t0=6.7)),
 S('T7',19.95,23.85,"Okay,@20.0 I@20.24 didn't@20.7 know@20.88 this@21.04 is@21.2 the@21.62 new@21.82 thing.@22.04 COFFEE@22.62 is@22.86 only@23.0 for@23.18 the@23.27 UNCS?!@23.42",game=dict(clip='M1',t0=8.6))],
 title_end=2.6,music='n_grind',music_ss=27.65,mcut=[[[2,15.5],.42]],sfx=[X('bruh',[2,15.55],-4)],flash=[[2,12.77]])
go('P5','B',["WHEN YOU *JINX*","YOUR OWN *PREDICTION*"],[
 S('T8',7.6,11.6,"I'm@7.7 going@7.9 to@8.05 CALL@8.12 a@8.22 LOU@8.4 BACK-TO-BACK@9.1 ACES@10.1 right@10.6 NOW!@10.8 He's@11.2 HOT!@11.38",game=dict(clip='G1',t0=57.9)),
 S('T8',15.45,17.75,"I'm@15.5 calling@15.8 it@16.0 right@16.15 NOW!@16.25 BOLD@16.5 PREDICTION!@16.9"),
 S('T8',77.3,81.0,"LOU!@77.9 Oh,@79.0 NO!@79.4 Oh,@80.0 NO!@80.3"),
 S('T8',86.0,88.4,"There@86.1 GOES@86.3 the@86.6 PREDICTION!@86.72 It's@87.4 OVER!@88.0")],
 title_end=2.6,music='n_basement',music_ss=29.33,mcut=[[[2,77.98],.6]],sfx=[X('vineboom',[2,78.1],-3),X('awkward',[3,87.7],-8)],flash=[[2,77.32]])
go('P8','A',["WHEN YOU NEGOTIATE YOUR","CONTRACT LIVE ON STREAM"],[
 S('T9',17.65,22.1,"I@17.76 heard@17.92 I'm@18.1 the@18.28 STAR@18.36 PLAYER@18.6 of@18.8 BEAULO@18.9 ESPORTS!@19.36 Is@19.92 that@20.02 TRUE?@20.18 You're@20.64 building@20.96 around@21.28 ME?!@21.62"),
 S('T9',23.5,25.75,"I@23.6 mean,@23.76 I'm@24.4 in@24.64 TALKS@24.8 with@25.02 your@25.2 AGENT.@25.36"),
 S('T9',26.0,29.35,"COME@26.08 ON!@26.16 Let's@27.2 not@27.36 make@27.9 this@28.08 happen@28.24 ON@28.48 STREAM@28.64 right@28.96 now!@29.04"),
 S('T9',33.75,36.1,"Shoot@33.84 me@34.14 the@34.24 TEXT,@34.4 I'll@35.12 fly@35.55 IN!@35.9")],
 title_end=2.6,music='n_mutant',music_under=4.5,music_ss=28.3,mcut=[[[1,25.6],.42]],sfx=[X('kaching',[1,25.65],-6)],flash=[[2,26.02]])
go('P6','B',["WHEN ONLY THE *NOOB*","STILL *BELIEVES*"],[
 S('T6',43.6,46.1,"I@43.68 feel@43.84 like@43.98 we@44.14 need@44.24 more@44.38 POSITIVITY@44.56 in@45.15 here,@45.26 I'm@45.42 not@45.58 gonna@45.72 LIE!@45.9",game=dict(clip='G1',t0=24.0)),
 S('T6',46.3,49.75,"Like,@46.36 we@46.5 LOSE@46.62 a@46.84 ROUND@46.92 and@47.18 no@47.28 one's@47.42 saying@47.58 shit!@47.84 We@48.3 can@48.4 DO@48.48 this,@48.62 BRO!@48.8 We@49.12 can@49.2 DO@49.34 this!@49.44",game=dict(clip='G1',t0=26.5)),
 S('T6',49.85,52.15,"I@49.92 LOVE@50.0 the@50.08 PASSION,@50.18 MIZU!@50.56 That's@51.04 the@51.18 ROCKET@51.28 LEAGUE@51.52 right@51.8 there!@51.92",game=dict(clip='G1',t0=54.0)),
 S('T6',53.75,55.5,"COME@53.84 ON,@53.92 MIZU!@54.08 You@54.8 guys@54.88 GOT@55.04 this!@55.12",game=dict(clip='G1',t0=57.0))],
 title_end=2.6,music='n_finallevel',music_ss=49.21,sfx=[X('animewow',[1,49.55],-9)],flash=[[1,46.32]])
G3=lambda t,cx,gz=1.3,cy=545: dict(clip='D3',t0=t,cx=cx,cy=cy,gz=gz)
go('P9','B',["WHEN *DOOM SLAYER* BRINGS","HIS *BUNNY* TO SIEGE"],[
 S('D3',52.6,53.62,"DUDE,@52.64 THIS@53.36",game=MV(192.94,1290,1.15)),
 S('D3',53.62,55.5,"is@53.68 fucking@54.0 TIGHT,@54.64 BRO!@55.2",game=G3(5.0,1180)),
 S('D3',17.35,18.95,"That's@17.4 fucking@18.04 SICK!@18.6",game=G3(8.6,850)),
 S('D3',24.55,28.35,"That's...@24.64 DUDE!@25.44 This@25.76 is@25.92 SUCH@26.16 a@26.32 fucking@26.48 SICK@26.8 COLLAB!@27.12 Holy@27.68 shit!@28.0",game=G3(12.2,1120)),
 S('D4',29.75,34.3,"Dude,@29.82 that@30.22 is@30.38 gonna@30.54 just@30.78 PRINT@31.02 MONEY,@31.58 BRO!@31.98 That@32.38 is@32.54 such@32.7 a@32.94 SICK@33.1 fucking@33.42 SKIN!@33.82",game=MV(189.6,1130))],
 title_end=2.7,music='n_doomgroove',music_ss=12.1,sfx=[X('explosion',[1,54.62],-11,len=1.0),X('animewow',[3,25.0],-9),X('kaching',[4,31.72],-9)],flash=[[1,53.64],[4,29.77]],**BC)
go('P10','A',["WHEN SIEGE TURNS SHOTGUNS","INTO THE BFG 9000"],[
 S('D3',88.75,90.4,"Wait,@88.8 WHAT@89.28 is@89.44 THAT?!@89.65",game=G3(96.42,1130,1.2)),
 S('D3',95.1,97.95,"Wait,@95.2 that's@95.52 the@95.76 SHOTGUN?!@96.0 Oh,@97.36 MAN!@97.6",game=G3(93.5,890,1.1)),
 S('D3',99.55,101.75,"Why@99.6 did@99.84 they@100.08 fucking@100.32 put@100.64 it@100.8 on@100.88 the@101.1 SHOTGUN?!@101.2",game=G3(96.1,1120,1.6)),
 S('D3',101.85,103.4,"Wait,@101.92 that's@102.16 fucking@102.48 TIGHT!@102.96",game=G3(104.4,1130,1.1)),
 S('D3',105.85,107.75,"Wait,@105.92 that's@106.24 the@106.48 BOSG!@106.64",game=G3(105.2,1080,1.1)),
 S('D3',109.0,110.4,"Oh,@109.04 YOU...@109.52",mute=[(109.86,110.4)],game=G3(19.45,960,1.9,540))],
 title_end=2.4,music='n_orchmetal',music_ss=27.35,sfx=[X('vineboom',[4,106.9],-3)],flash=[[3,101.87]],**BC)
go('P11','B',["WHEN YOU PICK *DOOM*","*SLAYER* AT MATCH POINT"],[
 S('D5',13.6,17.0,"WAIT...@13.64 this@14.44 could@14.6 be@14.76 a@14.84 CRAZY@15.0 TACHANKA@15.56 ROUND!@16.52",game=dict(clip='D3',t0=7.45,cx=830,cy=545,gz=1.3)),
 S('D5',116.85,120.6,"They@117.0 didn't@117.1 GIVE@117.28 me@117.44 my@117.54 fucking@117.68 SHIELD!@117.92 Why@118.32 do@118.48 we@118.56 have@118.7 TWO@118.8 SHIELDS@119.04 and@119.44 I@119.6 don't@119.7 have@119.9 ONE?!@120.06",cx=1000,gz=1.2),
 S('D5',138.5,140.65,"I@138.56 think@138.72 I@138.88 fucked@139.12 a@139.44 LOT@139.52 of@139.6 the@139.68 SETUP@139.84 up!@140.16",cx=1000,gz=1.2),
 S('D5',151.9,155.2,"Let's@151.96 FIGHT@152.2 this@152.52 GUY!@152.76 TRIPLE@154.52 SWING!@154.9",game=dict(clip='D5',t0=157.5,cx=1000,gz=1.2)),
 S('D5',219.6,222.1,"Well,@219.7 at@220.02 least@220.1 we@220.26 ALL@220.34 FOUGHT@220.42 that@220.66 guy@220.74 TOGETHER!@220.98 That@221.22 was@221.38 SICK!@221.54",game=dict(clip='D5',t0=203.7,cx=960,gz=1.2))],
 title_end=3.2,music='n_ultrametal',music_ss=11.43,mcut=[[[4,221.12],.5]],sfx=[X('awkward',[4,221.2],-9)],flash=[[1,116.87]],**BC)
LG=lambda c,t,cx=1000,gz=1.2: dict(clip=c,t0=t,cx=cx,gz=gz)
go('P13','B',["WHEN YOU JUST WANT THE","*DOOM SLAYER* MVP"],[
 S('D9',15.4,18.75,"It@15.48 might@15.64 be@15.8 TACHANKA@15.96 TIME!@16.5 I'm@17.14 STEALING@17.36 the@17.62 MVP,@17.86 bud!@18.3",game=dict(clip='D4',t0=32.5,**SL)),
 S('D9',26.8,28.1,"LET@26.88 ME@27.04 have@27.2 the@27.36 MVP!@27.52",game=LG('D9',98.6)),
 S('D9',106.28,107.7,"DON'T@106.36 KILL@106.52 any@106.68 of@106.84 them,@106.92 MELTED!@107.08",cx=1000,gz=1.2),
 S('D9',147.55,150.0,"What@147.64 can@148.04 you@148.12 DO@148.28 when@148.44 I'm@148.6 DOOM@148.84 GUY?!@149.3",cx=1000,gz=1.2),
 S('D9',209.9,212.2,"MELTED,@209.98 you@210.54 weren't@210.62 SUPPOSED@210.86 to@211.02 KILL@211.1 ANYBODY,@211.34 dude!@211.82",cx=1000,gz=1.2),
 S('D9',228.9,230.85,"Merry@229.76 CHRISTMAS!@230.16",cx=1000,gz=1.2)],
 title_end=2.0,music='n_suspense',music_ss=20.83,mcut=[[[5,228.88],.7]],sfx=[X('vineboom',[5,229.0],-3)],flash=[[1,26.82],[5,228.92]],**BC)
go('P12','A',["WHEN THE DOOM SKIN TURNS","YOU INTO A SALESMAN"],[
 S('D8',67.05,71.5,"Does@67.18 it@67.34 make@67.42 you@67.58 WANT@67.74 to@67.82 BUY@67.98 IT?!@68.38 It@69.58 really@69.82 DOES!@70.06 It@70.46 really@70.62 DOES!@71.1",game=dict(clip='D4',t0=36.2,**SL)),
 S('D8',175.3,178.6,"Wait,@175.38 PEEP@175.7 IT,@175.94 PEEP@176.1 IT!@176.24 Does@176.4 it@176.56 make@176.64 you@176.72 WANT@176.8 to@176.88 BUY@176.94 IT?@177.04 Does@177.22 it@177.3 make@177.38 you@177.54 WANT@177.62 to@177.78 BUY@177.86 it?!@178.1",game=LG('D8m',2.7,900,1.2)),
 S('D8',200.3,204.8,"I@200.38 mean,@200.54 that's@200.86 pretty@201.02 SICK!@201.34 That@202.38 is@202.86 pretty@203.1 fucking@203.66 SICK!@204.22",game=MV(189.2,1130),cam=[868,320,740,440])],
 title_end=2.8,music='n_crime',music_ss=53.22,sfx=[X('kaching',[0,68.6],-6)],flash=[[1,175.32]],**BC)
g=lambda c,t,**k: dict(clip=c,t0=t,**k)
go('P14','B',["WHEN YOU ASK *RICCI*","FOR *COACHING* ADVICE"],[
 S('T11',11.4,16.1,"What@11.48 could@11.72 you@11.88 DO@11.98 BETTER@12.12 on@12.44 DEFENSE?@12.6 I'm@13.8 STREAM@14.04 SNIPING!@14.36 No,@15.32 no,@15.56 I'm@15.88 KIDDING!@15.98",game=g('G1',2.0)),
 S('T11',27.3,28.85,"I@27.36 would@27.52 start@27.68 YELLING@27.9 at@28.24 PHANTOM!@28.4",game=g('G1',6.7)),
 S('T11',30.95,35.55,"I'd@31.04 have@31.36 to@31.44 get@31.52 on@31.68 PHANTOM'S@31.84 ass@32.4 and@32.56 start@32.72 SCREAMING@32.88 at@33.28 him,@33.36 like:@33.6 YO,@33.92 PHANTOM,@34.08 you@34.48 need@34.56 to@34.7 WAKE@34.78 UP!@35.12",game=g('G1',8.2)),
 S('T11',37.6,41.35,"Just@37.68 hope@37.92 LOU@38.56 doesn't@38.88 give@39.04 the@39.2 FIRST@39.28 PICKS@39.44 like@39.76 COSTCO@39.92 FREE@40.4 SAMPLES!@40.72",game=g('T5',7.0))],
 title_end=2.4,music='n_hybrids',mdrop=[24.06,[2,33.9]],mlow=[[8.15,[2,33.85]]],sfx=[X('vineboom',[3,41.15],-4)],flash=[[1,27.32]])
go('P15','A',["WHEN THE PRO EATS TWO","BREAKFASTS BEFORE THE GAME"],[
 S('T10',38.0,41.85,"AIDENTAX@38.08 just@38.64 TOLD@38.8 me@38.96 he@39.04 had@39.2 a@39.28 BIG,@39.44 BIG,@39.84 BIG,@40.16 BIG@40.56 BREAKFAST!@40.9 And@41.44 a@41.52",game=g('T9',13.5)),
 S('T10',41.85,45.05,"BIG@41.9 BIG@42.88 BRUNCH@43.12 as@43.6 WELL,@43.7 so@43.92 he's@44.08 READY@44.32 to@44.56 GO!@44.66",game=g('T9',22.0)),
 S('T10',48.35,52.95,"That's@48.4 a@48.64 LOT@48.72 of@48.8 GRUB!@48.88 You@49.92 know@50.0 what@50.08 that@50.24 MEANS?@50.42 All@51.44 that@51.6 ENERGY@51.84 has@52.24 to@52.4 GO@52.48 SOMEWHERE!@52.64",game=g('G1',14.0)),
 S('T10',53.55,55.0,"He@53.6 might@53.76 CRASH@53.92 and@54.16 BURN!@54.32",game=g('G1',20.0))],
 title_end=2.8,music='n_darktrap',music_ss=18.04,mcut=[[[3,54.3],2]],sfx=[X('explosion',[3,54.4],-8,len=.6)],flash=[[2,48.37]])
if __name__=='__main__':
    for n in (sys.argv[1:] or C): json.dump(C[n],open(f'{R}/cfg/{n}.json','w'),indent=1)
