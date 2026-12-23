import json
R='/home/claude/clips/w27'; C={}
def go(n,st,ti,segs,**k): c=dict(name=n,root=R,style=st,title=ti,segs=segs); c.update(k); C[n]=c
def S(c,a,b,w='',**k): return dict(clip=c,t0=a,t1=b,w=w,**k)
def X(n,at,db=-3,**k): return dict(n=n,at=at,db=db,**k)
NO=lambda t:dict(clip='B8',t0=t,cx=234,cy=800,gz=2.1)
go('K1','B',["*NOOR'S* VOICE ACTOR","WARNED THEM NOT TO","*BAN* HIS OPERATOR!"],[
 S('B1',30.85,31.45,"I'm@30.9 playing@31.0 NOOR.@31.2",game=NO(4.0)),
 S('B1',31.45,39.95,"What@31.9 if@32.0 they@32.1 BAN@32.2 it?!@32.4 If@32.7 they@32.9 BAN@33.0 it,@33.3 I@34.0 will@34.1 go@34.4 into@34.6 THEIR@34.9 STREAM@35.3 and@35.8 PERSONALLY@36.1 give@37.1 them@37.5 shit@37.7 my@38.1 FRIENDS!@38.3 Good@39.3 LUCK,@39.45 GENTLEMEN!@39.6",cx=1340,cy=600,gz=1.2),
 S('B8',0.35,4.2,"This@20.1 is@20.2 SAMY@20.3 OSMAN,@20.7 the@21.2 VOICE@21.3 ACTOR@21.5 of@21.8 NOOR@22.0 giving@22.5 good@23.2 LUCK,@23.4 my@23.6 FRIENDS!@23.8",aud=dict(clip='B1',t0=20.05),game=NO(2.5)),
 S('B2',29.15,32.75,"Wait,@29.2 he's@29.7 on@29.9 NOOR!@30.2 He's@30.6 on@30.7 NOOR!@31.0 He's@31.8 on@31.9 NOOR!@32.15",game=NO(2.55))],
 title_end=3.0,music='frank_saint_slowed',music_ss=20,sfx=[X('vineboom',[1,37.78],-2),X('animewow',[3,31.3],-7)],flash=[[2,0.37]])
go('K7','A',["NOOR'S VOICE ACTOR DID","THE VOICE IN REAL LIFE!"],[
 S('B7',9.35,12.35,"How@9.4 are@9.5 we@9.5 feeling?@9.6 Are@9.9 you@10.0 guys@10.1 READY@10.3 to@10.5 play@10.7 come@11.0 JANUARY@11.3 2ND?@11.9",game=dict(clip='B7',t0=33.4)),
 S('B7',19.05,22.95,"I'm@19.1 READY.@19.3 We@19.9 will@20.0 CRUSH@20.4 the@20.9 ENEMY@21.1 TEAM,@21.4 my@21.8 FRIENDS!@21.9 TOGETHER!@22.3",game=NO(2.5)),
 S('B7',24.15,26.1,"OH,@24.2 he@24.6 did@24.7 the@24.9 THING!@25.0 He@25.3 did@25.4 the@25.5 THING!@25.6",game=dict(clip='B7',t0=35.0,cx=1060))],
 title_end=2.8,music='wealth_sonwyr',music_ss=15,sfx=[X('vineboom',[1,22.72],-3)],flash=[[2,24.17]])
go('K2','A',["IMAGINE SIEGE TURNED","YOU INTO AN OPERATOR!"],[
 S('B2',34.05,38.75,"Dude,@34.1 THINK@34.5 about@34.6 it,@34.8 man.@34.9 Imagine@35.5 if@35.9 you@36.0 were@36.2 LITERALLY@36.3 an@37.0 OPERATOR@37.2 based@37.8 off@38.1 of@38.3 YOU!@38.5",game=dict(NO(2.5),hold=4.0)),
 S('B2',38.75,47.45,"I@38.8 mean,@39.0 would@39.4 you@39.6 EVER@39.8 hop@40.0 OFF?@40.3 NAH,@40.9 I'd@41.1 be@41.35 MAINING@41.45 it@41.8 EVERY@41.95 ROUND!@42.15 Of@43.0 COURSE!@43.25 He@43.8 could@44.0 be@44.1 the@44.2 WORST@44.3 operator@44.6 in@45.0 the@45.1 game,@45.3 I'm@46.0 ON@46.3 THAT!@46.7")],
 title_end=2.8,music='restless_instruemntal',music_ss=10,sfx=[X('ding',[1,40.55],-8),X('vineboom',[1,46.85],-4)])
go('K4','C',["Beaulo's PC did NOT survive","his own tournament 💀"],[
 S('B4',52.1,59.4,"YO@52.2 BEAULO,@52.4 YOU@52.8 GOOD?@52.95 DUDE@53.7 MY@54.2 PC@54.6 JUST@55.4 BLEW@55.65 UP!@56.35 OH@57.0 GOSH.@57.3 WHAT'S@58.1 GOING@58.4 ON?@58.9"),
 S('B4',60.5,65.35,"IS@60.6 IT@60.85 CATCHING@61.0 FLAMES?!@61.45 YEAH@62.8 IT'S@63.2 BAD.@64.1 HOLD@64.65 UP@64.9")],
 music='gone_gone_wasted_potential',music_ss=8,flash=[[0,56.5]],sfx=[X('explosion',[0,56.48],-5,len=1.3),X('awkward',[1,64.62],-7)])
go('K5','C',["Bro needs a bigger","mouse pad 😭"],[
 S('B5',9.9,19.0,"OH@12.1 LOU!@12.9 HE@13.8 NEEDS@13.9 THE@14.1 BEAULO@14.2 MOUSE@14.6 PAD!@15.0 OH@16.5 GOSH.@16.8 HE'S@17.3 HITTING@17.4 THAT@17.65 WITH@17.8 THE@17.9 BEAULO@18.0 MOUSE@18.35 PAD!@18.6"),
 S('B5',19.5,20.15,"HONESTLY@19.6"),
 S('B5',21.0,23.7,"MIGHT@21.1 HAVE@21.2 TO@21.3 SEND@21.85 HIM@22.05 A@22.2 CARE@22.3 PACKAGE!@22.6")],
 music='Dixiephonk',music_ss=12,flash=[[0,11.2]],sfx=[X('oof',[0,11.25],-1),X('bruh',[2,23.0],-3)])
go('K6','A',["ONE KILL FOR THE WIN","IN BEAULO'S TOURNAMENT"],[
 S('B6',27.25,30.5,"ONE@27.35 V@27.55 ONE!@27.75 AIDENTAX@28.7 versus@29.1 SENVALE!@29.4"),
 S('B6',37.9,42.75,"OH!@40.0 AIDENTAX@40.6 CLOSES@41.4 GAME,@41.9 BABY!@42.3")],
 title_end=2.8,music='Dereal_super_slowed',music_ss=20,flash=[[1,39.15]],sfx=[X('impact',[1,39.12],-6,len=1.2),X('kaching',[1,42.0],-7)])
go('K8','B',["*CHAT* DID NOT LET RICCI","*GAS HIMSELF UP* NEXT","TO *BEAULO!*"],[
 S('B8',29.65,33.55,"This@29.7 is@29.8 like@29.9 LEBRON@30.1 and@30.6 MJ@30.7 watching@31.3 BASKETBALL@32.2 TOGETHER!@33.0"),
 S('B8',34.5,35.35,"That's@34.6 what@34.75 SOMEBODY@34.85 SAID!@35.05"),
 S('B8',51.95,61.65,"What@52.5 do@52.8 you@52.9 MEAN@53.0 NOBODY@53.2 SAID@53.5 THAT,@53.8 bro?@54.0 I'm@54.4 trying@54.6 to@54.7 like@54.9 I'm@55.1 trying@55.3 to@55.4 like@55.6 GAS@55.8 MYSELF@56.1 UP@56.4 near@56.6 BEAULO!@56.75 BRO,@57.5 somebody@57.8 LITERALLY@58.2 said@58.5 that@58.6 in@58.8 the@58.95 TIKTOK@59.0 CHAT!@59.4 Trying@60.2 to@60.4 GAS@60.5 MYSELF@60.8 UP@61.0 there,@61.2 BEAULO!@61.4")],
 title_end=3.0,music='Timeless_slowed_reverb',music_ss=15,inserts=[dict(img='/home/claude/clips/w24/chat_nobody.png',t0=[2,51.97],t1=[2,54.6],yc=1010,w=860)],sfx=[X('bruh',[2,52.0],-3),X('awkward',[2,59.75],-8)])
go('K3','B',["WHEN YOUR *ROCKET LEAGUE*","FRIEND TRIES *MONTAGNE*"],[
 S('B3',27.25,35.85,"He@27.3 KILLED@27.4 me!@27.6 He's@27.9 in@28.1 FRONT@28.2 of@28.3 me!@28.4 He's@28.5 in@28.7 FRONT@28.75 of@28.9 me!@29.0 I'm@29.3 BLOCKING@29.5 him!@29.8 He's@30.2 right@30.3 HERE!@30.4 He's@30.65 right@30.75 HERE!@30.9 I'm@31.1 BLOCKING@31.2 him!@31.5 I'm@31.8 BLOCKING@32.0 him!@32.4 I'm@34.1 BLOCKING@34.3 him!@34.65 I'm@34.9 BLOCKING@35.05 him!@35.4",mute=[(33.15,33.95)]),
 S('B3',44.55,46.35,"What@44.6 is@44.8 GOING@45.0 ON@45.3 right@45.6 NOW?!@45.8"),
 S('B3',48.15,50.2,"These@48.2 are@48.5 some@48.6 CRAZY@49.4 COMMS!@49.65")],
 title_end=2.4,music='Dixiephonk',music_ss=30,flash=[[1,44.57]],sfx=[X('huh',[1,46.05],-3)])
go('K10','B',["WHEN YOU FIND OUT *WHO*","JUST *KILLED* YOU!"],[
 S('D1',23.55,25.65,"Yo@23.6 bro,@23.9 what@24.3 am@24.4 I@24.5 DYING@24.6 to?!@24.8 Good@25.1 shit,@25.2 GUYS.@25.45",game=dict(clip='D1',t0=20.35)),
 S('D1',25.65,31.2,"RICCI,@25.7 you@26.1 DIED@26.2 to@26.4 NOOB!@26.6 Yo,@27.9 I@28.2 DID?!@28.4 Ricci,@28.8 NOOB!@29.1 No,@29.8 you@30.0 ACTUALLY@30.2 did!@30.7",cx=1660,cy=350,gz=2.0),
 S('D1',31.7,34.4,"WOW!@31.9 Noob@32.8 got@33.1 MORE@33.2 KILLS@33.35 than@33.6 RUNNER!@33.75",cx=880)],
 title_end=2.6,music='gone_gone_wasted_potential',music_ss=30,flash=[[2,31.72]],sfx=[X('vineboom',[1,26.85],-3),X('huh',[1,29.35],-5)])
go('K11','A',["DOWN 0 TO 5 AND THEY","STILL DIDN'T GIVE UP"],[
 S('D2',10.05,12.95,"All@10.1 right,@10.2 you@10.3 guys@10.5 READY?@10.7 Yeah,@11.7 I'm@11.9 READY!@12.1 All@12.5 right,@12.6 let's@12.7 GO!@12.8"),
 S('D2',18.9,22.6,"He's@20.7 on@20.9 the@21.0 WINDOW!@21.1 He@21.8 was@21.9 on@22.0 the@22.1 WINDOW!@22.2"),
 S('D2',25.4,31.05,"Jumped@25.5 IN!@25.7 Jumped@25.8 IN!@26.2 NICE!@27.0 NICE!@27.9 LET'S@28.7 GET@29.0 IT,@29.1 BABY!@29.4 COME@30.1 ON!@30.3")],
 title_end=2.8,cw=.9,music='Dereal_super_slowed',music_ss=40,sfx=[X('animewow',[2,29.65],-8)],flash=[[1,18.92]])
go('O1','A',["ROCKET LEAGUE PLAYER","VS A SIEGE PRO"],[
 S('TR3',9.25,11.0,"WAIT...@9.35 MIZU@9.6 just@10.2 KILLED@10.35 him?!@10.7",game=dict(clip='TR3',t0=0.0)),
 S('TR3',11.25,13.95,"The@11.3 NOOB@11.4 has@12.2 taken@12.5 DOWN@13.1 the@13.3 PRO!@13.4",game=dict(clip='TR3',t0=1.75)),
 S('TR3',14.15,19.4,"Oh@14.2 my@14.6 GOSH!@14.9 NO@15.8 WAY!@16.1 Yo,@17.7 MIZU,@17.8 let@18.15 it@18.2 SING!@18.3 Let@18.6 it@18.7 SING,@18.8 MIZU!@19.0")],
 title_end=2.4,music='Dixiephonk',music_ss=30,flash=[[2,14.17]],sfx=[X('vineboom',[1,13.75],-3)])
go('O2','A',["THE NERFED SMG-12 IS","STILL A CHEAT CODE!"],[
 S('TR2',7.3,13.4,"WHOA!@7.7 LEKY@8.6 with@9.1 the@9.2 BEAR@9.3 CRAWL!@9.5 Oh...@10.4 oh@10.8 my@11.2 GOSH!@11.6 LEKY!@13.0"),
 S('TR2',24.4,26.1,"OH@25.0 MY@25.35 GOSH!@25.6"),
 S('TR2',43.7,49.5,"WOW!@43.8 That's@44.6 with@44.8 a@45.0 NERFED@45.1 SMG-12@45.6 too!@46.3 That's@46.55 just@46.75 straight@46.9 face,@47.2 straight@47.8 tapping@48.1 HEADS!@48.6",game=dict(clip='TR2',t0=7.6))],
 title_end=2.8,music='Timeless_slowed_reverb',music_ss=30,sfx=[X('bruh',[2,46.35],-5),X('vineboom',[2,48.85],-4)],flash=[[1,24.42]])
go('O3','A',["ONE KILL AWAY FROM AN","ACE AT MATCH POINT!"],[
 S('TR6',18.3,25.75,"Oh@18.4 WOW!@18.6 Wow,@19.7 SKIMMED@20.4 his@20.7 HEAD!@20.9 LOU!@22.2 LOU!@22.9 With@23.2 an@23.35 ACE!@23.5 What@24.1 a@24.45 ROUND@24.6 out@24.9 of@25.0 LOUIE!@25.1")],
 title_end=2.6,music='frank_saint_slowed',music_ss=20,flash=[[0,21.72]],sfx=[X('impact',[0,21.72],-8,len=1.0),X('animewow',[0,23.75],-7)])
go('O4','B',["HE ALMOST *CLUTCHED* WITH","THE NEW *FLORES BUFF!*"],[
 S('TR1',32.5,39.4,"He's@32.6 got@32.8 THIS!@33.0 Sammy...@33.4 new@33.8 FLORES@34.0 BUFF!@34.6 Oh@37.0 my@37.3 GOSH!@37.5 SAMMY!@38.7"),
 S('TR1',51.4,57.45,"MAN,@51.5 there@52.5 is@52.8 NOTHING@53.0 more@53.5 in@53.8 this@54.0 WORLD@54.2 that@54.5 I@54.6 would@54.75 have@54.9 WANTED@55.0 for@55.4 SAMMY@55.6 to@56.05 CLUTCH@56.25 that@56.7 OUT!@56.9")],
 title_end=2.8,music='wealth_sonwyr',music_ss=10,sfx=[X('vineboom',[0,37.95],-4),X('violin',[1,54.3],-10)],flash=[[0,36.6]])
go('O5','C',["Noor's voice actor is","actually cracked 😭"],[
 S('TR4',9.75,14.0,"OH@9.8 MY@10.3 GOSH!@10.5 WAIT@11.9 LOU@12.3 DIED@12.7 TO@12.9 A@13.1 KAPKAN!@13.2"),
 S('TR4',15.1,18.95,"OH@15.2 JUST@15.8 CHALK@16.0 THE@16.4 TOURNEY@16.6 BRO!@17.4 CHALK@17.9 THE@18.1 TOURNEY!@18.3"),
 S('TR4',34.35,41.1,"HE@34.45 KILLED@34.6 PHANTOM@34.9 TOO!@35.4 WAIT@35.9 PHANTOM@37.6 HOPPED@38.0 IN@38.2 RADIO@38.35 AND@38.7 GOT@38.85 shit@39.0 ON@39.4 NO@40.2 WAY!@40.6"),
 S('TR4',44.75,51.4,"THIS@44.8 MIGHT@45.0 BE@45.25 THE@45.35 BEST@45.45 NOOB@45.7 WE'VE@46.2 EVER@46.4 SEEN!@46.6 WHAT@47.2 CAN@47.3 YOU@47.4 DO@47.5 WHEN@47.6 HE'S@47.7 LITERALLY@47.8 IN@48.1 THE@48.2 GAME?!@48.3 SAMMY@48.6 LITERALLY@49.4 HAS@49.9 AN@50.0 OP@50.2 AFTER@50.4 HIMSELF!@50.7")],
 music='gone_gone_wasted_potential',music_ss=30,sfx=[X('vineboom',[0,13.6],-3),X('huh',[3,51.0],-5)],flash=[[2,34.37]])
go('O6','C',["When it's bro's first","time playing Ace 😭"],[
 S('TR5',8.55,12.1,"OH@8.6 OH@9.0 SAMMY@9.5 HAS@10.2 ACED@10.4 THE@10.75 MAP@10.9 WALL!@11.6"),
 S('TR5',14.85,23.75,"HE@14.9 IS@15.1 TRYING@15.3 HE@15.6 IS@15.7 ACTIVELY@15.8 TRYING@16.2 TO@16.35 PICK@16.45 IT@16.7 UP!@16.8 OKAY@17.2 GUYS@17.6 BRAND@17.9 NEW!@18.1 OH@18.8 AND@19.2 HE@19.3 GETS@19.4 TRICKED!@19.6 OH@20.2 OH@20.5 GOSH!@20.8 NOT@21.75 LOOKING@22.0 TOO@22.2 GOOD@22.35 FOR@22.5 SAMMY@22.7 RIGHT@23.0 NOW@23.1")],
 music='Dereal_super_slowed',music_ss=20,sfx=[X('oof',[0,11.9],-2),X('bruh',[1,19.98],-4)],flash=[[1,14.87]])
go('O7','C',["When your Flores teammate","is actually HIM 😭"],[
 S('N2',17.95,18.45,"WHO@18.0 IS@18.1 THAT?!@18.2"),S('N2',7.0,8.95,"OH@8.1 MY@8.3 GOD@8.5"),S('N2',14.0,19.35,"NICE@16.2 FOCAL!@16.75 OH@17.45 MY@17.6 GOSH!@17.75 WHO@18.0 IS@18.1 THAT?!@18.25",mute=[(18.47,19.4)])],
 music='Dixiephonk',music_ss=45,flash=[[1,7.0]],sfx=[X('vineboom',[2,18.5],-3)])
SP=dict(cam=[0,252,502,282],cw=.80)
GS=dict(cx=928,gz=1.18,cy=560)
FC=lambda x:dict(full=1,cam=[x,0,606,426],cx=x+303,cy=751,gz=1.503,capy=1480)
go('O9','B',["ONE ROUND AWAY FROM","*CHAMPION IV* IN THE","NEW *SOLO/DUO* RANKED"],[
 S('SC1',15.0,15.95,"LET'S@57.4 GO!@57.75",aud=dict(clip='SC1',t0=57.35),**GS),S('SC1',43.35,44.1,"",**GS),S('SC1',45.75,49.3,"CHAMP@45.9 number@46.7 FOUR!@47.1 LET'S@48.1 GO!@48.7",**GS),
 S('SC1',56.75,58.7,"LET'S@56.8 GO!@57.2 LET'S@57.4 GO!@57.8",**FC(637))],
 title_end=2.6,music='Dixiephonk',music_ss=20,sfx=[X('animewow',[2,47.4],-7)],flash=[[3,56.77]],**SP)
go('O10','B',["*SPOIT* GOT *43 POINTS*","FROM ONE GAME OF","*RANKED FLEX!*"],[
 S('SC2',11.05,15.0,"43@11.1 POINTS!@11.7 Oh@12.7 my...@13.2 43!@13.8 43!@14.6",cx=803,cy=361,gz=1.52,capy=1650),
 S('SC2',32.15,34.75,"Holy...@32.2 HOLY@33.1 ELO,@33.6 bro!@34.3",**FC(657)),S('SC2',48.75,51.15,"Let's@48.8 fucking@49.2 GO,@49.6 dude!@49.8 Let's@50.1 fucking@50.3 GO,@50.6 dude!@50.8",**FC(657))],
 title_end=2.8,music='wealth_sonwyr',music_ss=35,sfx=[X('kaching',[0,12.05],-6),X('vineboom',[1,34.5],-4)],flash=[[1,32.17]],**SP)
go('O11','B',["HOW IS HE NOT *DEAD?!*","THE *NEW DOC* IS INSANE!"],[
 S('SA2',16.35,18.15,"YO,@16.4 HELP!@16.7 HELP!@17.1 HELP!@17.6",**GS),S('SA2',19.4,24.7,"YO,@19.8 WHAT@20.55 THE...@20.72 How@21.2 am@21.3 I@21.4 NOT@21.55 DEAD?!@21.7 How@23.0 am@23.2 I@23.3 NOT@23.55 DEAD?!@23.7",mute=[(20.78,21.08)],**GS)],
 title_end=2.2,music='gone_gone_wasted_potential',music_ss=20,sfx=[X('ding',[1,19.55],-7),X('huh',[1,24.05],-3)],flash=[[1,19.42]],**SP)
go('O12','C',["They forgot to check inside 💀","(new Solo/Duo Ranked)"],[
 S('SA5',17.55,19.25,"EVERYONE@17.6 IS@17.8 JUST@17.9 LOOKING@18.0 OUTSIDE@18.3 HEY@18.8",**GS),S('SA5',20.35,20.85,"HEY@20.4",**GS),S('SA5',21.85,22.5,"HEY!@21.9",**GS),
 S('SA5',24.05,27.95,"THEY@24.1 HAVE@24.3 NO@24.5 IDEA@24.7 I'M@24.9 INSIDE@25.1 BUT@25.5 HEY@25.6 EVERYONE@25.9 IS@26.1 JUST@26.2 TURNING@26.4 THEIR@26.6 EYES@26.8 ALL@27.05 OF@27.15 A@27.25 SUDDEN@27.4",**GS),
 S('SA5',40.55,43.75,"AND@40.6 LURKING@40.8 AS@41.3 A@41.4 STREAMER@41.5 IS@42.0 IMPOSSIBLE!@42.2",mute=[(43.2,43.8)],**GS)],
 music='Dereal_super_slowed',music_ss=10,sfx=[X('huh',[2,22.35],-4),X('vineboom',[4,42.8],-4)],**SP)
for k,c in C.items():
    c['grade']='eq=contrast=1.05:saturation=1.12:gamma=1.06,colorbalance=rm=0.015:bm=-0.015'
    if k in ('K10','K11'): c['grade']='eq=contrast=1.05:saturation=1.08:gamma=1.12,colorbalance=rm=0.01:bm=0.0'; c['camgrade']='colorbalance=bm=0.05'
    if k in ('O9','O10','O11','O12'): c['grade']='eq=contrast=1.05:saturation=1.10:gamma=1.0,colorbalance=rm=0.01:bm=-0.01'; c['camgrade']='colorbalance=bm=-0.09:bh=-0.05'+(':gm=0.01' if k=='O9' else '')
for k,c in C.items(): json.dump(c,open(f'{R}/cfg/{k}.json','w'),indent=1,ensure_ascii=False); print(k,round(sum(s['t1']-s['t0'] for s in c['segs']),1),end=' ')
