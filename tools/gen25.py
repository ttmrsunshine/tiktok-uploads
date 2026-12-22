import json
R='/home/claude/clips/w25'; C={}
def go(n,st,ti,segs,**k): c=dict(name=n,root=R,style=st,title=ti,segs=segs); c.update(k); C[n]=c
def S(c,a,b,w='',**k): return dict(clip=c,t0=a,t1=b,w=w,**k)
def X(n,at,db=-3,**k): return dict(n=n,at=at,db=db,**k)
NO=lambda t:dict(clip='B8',t0=t,cx=234,cy=800,gz=2.1)
go('K1','B',["*NOOR'S* VOICE ACTOR","WARNED THEM NOT TO","*BAN* HIS OPERATOR"],[
 S('B8',0.35,4.3,"This@20.1 is@20.2 SAMY@20.3 OSMAN,@20.7 the@21.2 VOICE@21.3 ACTOR@21.5 of@21.8 NOOR@22.0 giving@22.5 good@23.2 LUCK,@23.4 my@23.6 FRIENDS!@23.8",aud=dict(clip='B1',t0=20.05),game=NO(0.75)),
 S('B1',25.85,28.85,"Yo@25.9 SAMMY,@26.2 I@26.7 need@26.8 you@26.9 on@27.0 NOOR,@27.1 Sammy!@27.5 I@28.1 need@28.2 you@28.3 on@28.4 NOOR!@28.5"),
 S('B1',31.85,33.6,"What@31.9 if@32.0 they@32.1 BAN@32.2 it?!@32.4 If@32.7 they@32.9 BAN@33.0 it,@33.3"),
 S('B1',33.85,37.1,"I@33.9 will@34.1 go@34.3 into@34.6 THEIR@35.0 STREAM@35.4 and@35.8 PERSONALLY@36.1"),
 S('B1',37.1,38.75,"give@37.2 them@37.6 shit@37.8 my@38.2 FRIENDS!@38.3",game=NO(2.7)),
 S('B2',29.15,32.75,"Wait,@29.2 he's@29.7 on@29.9 NOOR!@30.2 He's@30.6 on@30.7 NOOR!@31.0 He's@31.8 on@31.9 NOOR!@32.15",game=NO(2.2))],
 title_end=2.4,music='frank_saint_slowed',music_ss=20,sfx=[X('vineboom',[4,37.78],-2),X('animewow',[5,31.3],-7)],flash=[[4,37.8]])
go('K7','A',["NOOR'S VOICE ACTOR","DID IT IN REAL LIFE"],[
 S('B7',10.2,12.35,"ready@10.3 to@10.5 play@10.6 come@11.0 JANUARY@11.4 2ND?@12.0",game=dict(clip='B7',t0=32.0)),
 S('B7',19.05,22.9,"I'm@19.1 ready.@19.3 We@19.9 will@20.0 CRUSH@20.4 the@20.9 ENEMY@21.1 TEAM,@21.4 my@21.8 FRIENDS!@21.9 TOGETHER!@22.3",game=NO(1.2)),
 S('B7',24.55,26.1,"He@24.6 did@24.7 the@24.9 THING!@25.0 He@25.3 did@25.4 the@25.5 THING!@25.6",game=dict(clip='B7',t0=35.0,cx=1060))],
 title_end=2.1,music='wealth_sonwyr',music_ss=15,sfx=[X('vineboom',[1,22.72],-3)],flash=[[1,22.75]])
go('K2','A',["WOULD YOU EVER PLAY","ANOTHER OPERATOR?"],[
 S('B2',34.05,35.0,"Dude,@34.1 THINK@34.5 about@34.6 it@34.7",game=NO(2.0)),
 S('B2',35.45,38.75,"Imagine@35.5 if@35.9 you@36.0 were@36.2 LITERALLY@36.3 an@37.0 OPERATOR@37.2 based@37.8 off@38.2 of@38.3 YOU!@38.5",game=NO(2.0)),
 S('B2',38.75,40.6,"I@38.8 mean,@39.0 would@39.4 you@39.6 EVER@39.8 hop@40.0 OFF?@40.3"),
 S('B2',40.75,42.6,"NAH,@40.8 I'd@41.1 be@41.35 MAINING@41.45 it@41.8 EVERY@41.9 ROUND!@42.2"),
 S('B2',43.75,45.65,"He@43.8 could@44.0 be@44.1 the@44.2 WORST@44.3 operator@44.6 in@45.0 the@45.1 game,@45.3"),
 S('B2',45.95,47.55,"I'm@46.0 ON@46.3 THAT!@46.7")],title_end=2.6,music='restless_instruemntal',music_ss=10,sfx=[X('ding',[2,40.5],-8),X('vineboom',[5,46.8],-4)])
go('K4','C',["Beaulo's PC did NOT survive","his own tournament 💀"],[
 S('B4',52.1,54.95,"YO@52.2 BEAULO@52.5 YOU@52.8 GOOD?@53.0 DUDE@53.7 MY@54.2 PC@54.6"),
 S('B4',55.35,56.75,"JUST@55.4 BLEW@55.7 UP!@56.3"),
 S('B4',56.95,57.65,"OH@57.0 GOSH@57.3"),S('B4',58.05,59.35,"WHAT'S@58.1 GOING@58.4 ON?@59.0"),
 S('B4',60.55,62.0,"IS@60.6 IT@60.9 CATCHING@61.0 FLAMES?!@61.4"),S('B4',62.75,65.35,"YEAH@62.8 IT'S@63.2 BAD@64.1 HOLD@64.6 UP@64.9")],
 music='gone_gone_wasted_potential',music_ss=8,flash=[[1,56.5]],sfx=[X('explosion',[1,56.48],-5,len=1.3),X('awkward',[5,64.62],-7)])
go('K5','C',["Bro needs a bigger mouse pad 😭"],[
 S('B5',1.85,3.2,"LOU'S@1.9 ABOUT@2.3 TO@2.5 BE@2.6 IN@2.7 SITE@2.85"),
 S('B5',5.35,6.35,"MAYBE@5.4 MAYBE@5.7 MAYBE@6.0"),
 S('B5',9.9,11.9,""),
 S('B5',12.95,15.4,"LOU!@13.0 HE@13.8 NEEDS@13.9 THE@14.1 BEAULO@14.2 MOUSE@14.6 PAD!@15.0"),
 S('B5',17.25,19.4,"HE'S@17.3 HITTING@17.4 THAT@17.7 WITH@17.8 THE@17.9 BEAULO@18.0 MOUSE@18.3 PAD!@18.5")],
 music='Dixiephonk',music_ss=12,flash=[[2,11.2]],sfx=[X('oof',[2,11.25],-1),X('bruh',[4,18.72],-3)])
go('K6','A',["ONE KILL FOR THE WIN","IN BEAULO'S TOURNAMENT"],[
 S('B6',27.25,30.5,"ONE@27.35 V@27.55 ONE!@27.75 AIDENTAX@28.7 versus@29.1 SENVALE!@29.4"),
 S('B6',37.9,42.75,"OH!@40.0 AIDENTAX@40.6 CLOSES@41.4 GAME,@41.9 BABY!@42.3")],
 title_end=2.4,music='Dereal_super_slowed',music_ss=20,flash=[[1,39.15]],sfx=[X('impact',[1,39.12],-6,len=1.2),X('kaching',[1,42.0],-7)])
go('K8','B',["*RICCI* GOT EXPOSED","BY HIS *OWN CHAT*","NEXT TO *BEAULO*"],[
 S('B8',29.65,33.55,"This@29.7 is@29.8 like@29.9 LEBRON@30.1 and@30.6 MJ@30.7 watching@31.3 BASKETBALL@32.2 together!@33.0"),
 S('B8',34.55,35.35,"That's@34.6 what@34.75 SOMEBODY@34.85 SAID!@35.05"),
 S('B8',51.55,54.25,"What@52.5 do@52.8 you@52.9 MEAN@53.0 NOBODY@53.2 SAID@53.5 THAT,@53.8 bro?@54.0"),
 S('B8',54.35,57.1,"I'm@54.4 trying@54.6 to@54.7 like@54.9 GAS@55.8 MYSELF@56.1 UP@56.4 near@56.6 BEAULO!@56.75"),
 S('B8',57.45,60.15,"BRO,@57.5 somebody@57.8 LITERALLY@58.2 said@58.5 that@58.6 in@58.8 the@58.95 TIKTOK@59.0 CHAT!@59.4")],
 title_end=2.6,music='Timeless_slowed_reverb',music_ss=15,inserts=[dict(img='/home/claude/clips/w24/chat_nobody.png',t0=[2,51.6],t1=[2,54.2],yc=890,w=800)],sfx=[X('bruh',[2,51.7],-3),X('awkward',[4,59.5],-7)])
go('K9','A',["RICCI'S GAME PLAN FOR","BEAULO'S TOURNAMENT"],[
 S('B9',36.25,38.75,"I@36.3 would@36.5 have@36.6 to@36.7 get@36.8 on@37.0 PHANTOM'S@37.1 ass@37.6 and@37.8 start@38.0 SCREAMING@38.2 at@38.5 him@38.6",game=dict(clip='B8',t0=60.0)),
 S('B9',38.85,40.7,"be@38.9 like@39.0 YO@39.2 PHANTOM,@39.4 you@39.75 need@39.85 to@39.95 WAKE@40.05 UP!@40.4",game=dict(clip='B8',t0=62.5)),
 S('B9',42.95,46.45,"just@43.0 HOPE@43.5 LOU@43.8 doesn't@44.1 give@44.3 the@44.5 FIRST@44.6 PICKS@44.8 like@45.05 COSTCO@45.2 FREE@45.7 SAMPLES!@46.0",game=dict(clip='B5',t0=9.0)),
 S('B9',47.95,48.7,"just@48.0 PRAY!@48.2",game=dict(clip='B5',t0=12.5))],
 title_end=2.4,music='wealth_sonwyr',music_ss=40,sfx=[X('oof',[2,45.25],-7),X('kaching',[2,46.3],-5)])
go('K3','B',["ROCKET LEAGUE PLAYER","TRIES *MONTAGNE*","IN *SIEGE*"],[
 S('B3',27.25,33.0,"He@27.3 KILLED@27.4 me!@27.6 He's@27.9 in@28.1 FRONT@28.2 of@28.3 me!@28.4 He's@28.5 in@28.7 FRONT@28.75 of@28.9 me!@29.0 I'm@29.3 BLOCKING@29.5 him!@29.8 He's@30.2 right@30.3 HERE!@30.4 He's@30.65 right@30.75 HERE!@30.9 I'm@31.1 BLOCKING@31.2 him!@31.5 I'm@31.8 BLOCKING@32.0 him!@32.4"),
 S('B3',34.05,35.85,"I'm@34.1 BLOCKING@34.3 him!@34.65 I'm@34.9 BLOCKING@35.05 him!@35.4"),
 S('B3',44.55,46.25,"What@44.6 is@44.8 GOING@45.0 ON@45.3 right@45.6 NOW?!@45.8"),
 S('B3',48.15,50.0,"These@48.2 are@48.5 some@48.6 CRAZY@49.4 COMMS!@49.65")],
 title_end=2.0,music='Dixiephonk',music_ss=30,flash=[[2,44.57]],sfx=[X('huh',[2,46.05],-3)])
go('K10','C',["Losing to the noob of the lobby 😭"],[
 S('D3',11.45,13.45,"I@11.5 JUST@11.7 GOT@11.8 FRIED@12.0 BY@12.4 THE@12.5 NOOB@12.6 BRO@13.1"),
 S('D3',4.9,6.5,""),S('D3',7.45,10.0,"WOW@7.5"),S('D3',13.75,14.75,"OH@13.8 MY@14.1 GOSH@14.3")],
 music='gone_gone_wasted_potential',music_ss=30,flash=[[1,4.9]],sfx=[X('vineboom',[1,5.85],-2),X('fah',[2,8.15],-8,len=1.6)])
go('K11','A',["DOWN 0 TO 5 AND THEY","STILL DIDN'T GIVE UP"],[
 S('D2',10.05,12.95,"All@10.1 right,@10.2 you@10.3 guys@10.5 READY?@10.7 Yeah,@11.7 I'm@11.9 READY!@12.1 All@12.5 right,@12.6 let's@12.7 GO!@12.8"),
 S('D2',18.9,20.3,""),S('D2',20.65,22.5,"He's@20.7 on@20.9 the@21.0 WINDOW!@21.1 He@21.8 was@21.9 on@22.0 the@22.1 WINDOW!@22.2"),
 S('D2',25.4,28.1,"Jumped@25.5 IN!@25.7 Jumped@25.8 IN!@26.2 NICE!@27.0 NICE!@27.9"),
 S('D2',28.65,31.05,"LET'S@28.7 GET@29.0 IT,@29.1 BABY!@29.4 COME@30.1 ON!@30.3")],
 title_end=2.5,music='Dereal_super_slowed',music_ss=40,sfx=[X('animewow',[4,29.65],-8)],flash=[[1,18.92]])
go('O1','A',["ROCKET LEAGUE PLAYER","VS A SIEGE PRO"],[
 S('TR3',9.25,11.0,"WAIT...@9.35 MIZU@9.6 just@10.2 KILLED@10.35 him?!@10.7",game=dict(clip='TR3',t0=0.0)),
 S('TR3',11.25,13.95,"The@11.3 NOOB@11.4 has@12.2 taken@12.5 DOWN@13.1 the@13.3 PRO!@13.4",game=dict(clip='TR3',t0=1.75)),
 S('TR3',14.15,16.7,"Oh@14.2 my@14.6 GOSH!@14.9 NO@15.8 WAY!@16.1")],
 title_end=1.9,music='Dixiephonk',music_ss=30,flash=[[2,14.17]],sfx=[X('vineboom',[1,13.8],-3)])
go('O2','A',["THE NERFED SMG-12 IS","STILL A CHEAT CODE"],[
 S('TR2',7.3,9.0,"WHOA!@7.7"),S('TR2',10.35,13.4,"Oh...@10.4 oh@10.8 my@11.2 GOSH!@11.6 LEKY!@13.0"),
 S('TR2',23.7,26.0,"OH@25.0 MY@25.35 GOSH!@25.6"),
 S('TR2',44.55,46.6,"That's@44.6 with@44.8 a@45.0 NERFED@45.1 SMG-12@45.6 too!@46.3"),
 S('TR2',46.6,49.45,"That's@46.65 just@46.75 straight@46.9 face,@47.2 straight@47.8 tapping@48.1 HEADS!@48.6")],
 title_end=2.6,music='Timeless_slowed_reverb',music_ss=30,sfx=[X('bruh',[3,46.45],-5),X('vineboom',[4,48.8],-4)],flash=[[2,23.72]])
go('O3','A',["ONE KILL AWAY FROM AN","ACE AT MATCH POINT"],[
 S('TR6',18.3,21.6,"Oh@18.4 WOW!@18.6 Skimmed@20.4 his@20.7 HEAD!@20.9"),
 S('TR6',21.7,23.95,"LOU!@22.2 LOU!@22.9 With@23.2 an@23.35 ACE!@23.5"),
 S('TR6',24.05,25.7,"What@24.1 a@24.45 ROUND@24.6 out@24.9 of@25.0 LOUIE!@25.1")],
 title_end=2.3,music='frank_saint_slowed',music_ss=20,flash=[[1,22.0]],sfx=[X('impact',[1,21.75],-8,len=1.0),X('animewow',[1,23.75],-7)])
go('O4','B',["*NOOR'S* VOICE ACTOR","DISCOVERED THE NEW","*FLORES BUFF*"],[
 S('TR1',32.5,35.1,"He's@32.6 got@32.8 THIS!@33.0 Sammy...@33.4 new@33.8 FLORES@34.0 BUFF!@34.6"),
 S('TR1',36.95,39.35,"Oh@37.0 my@37.3 GOSH!@37.5 SAMMY!@38.7"),
 S('TR1',52.45,57.35,"There@52.5 is@52.8 NOTHING@53.0 more@53.5 in@53.8 this@54.0 WORLD@54.2 that@54.5 I@54.6 would@54.75 have@54.9 WANTED@55.0 for@55.4 SAMMY@55.6 to@56.05 CLUTCH@56.25 that@56.7 OUT!@56.9")],
 title_end=2.2,music='wealth_sonwyr',music_ss=10,sfx=[X('vineboom',[1,37.95],-4),X('violin',[2,54.3],-10)],flash=[[1,36.97]])
go('O5','C',["Noor's voice actor is","actually cracked 😭"],[
 S('TR4',9.75,10.95,"OH@9.8 MY@10.3 GOSH!@10.5"),S('TR4',11.85,13.95,"WAIT@11.9 LOU@12.3 DIED@12.7 TO@12.9 A@13.1 CAP_CAN!@13.2"),
 S('TR4',34.35,35.85,"HE@34.45 KILLED@34.6 PHANTOM@34.9 TOO!@35.4"),S('TR4',40.1,41.1,"NO@40.2 WAY!@40.6"),
 S('TR4',44.75,47.05,"THIS@44.8 MIGHT@45.0 BE@45.25 THE@45.35 BEST@45.45 NOOB@45.7 WE'VE@46.2 EVER@46.4 SEEN!@46.6")],
 music='gone_gone_wasted_potential',music_ss=30,sfx=[X('vineboom',[1,13.65],-3),X('animewow',[3,40.75],-8)],flash=[[2,34.37]])
go('O6','C',["Bro wasted his Ace charge 💔"],[
 S('TR5',8.55,9.35,"OH@8.6 OH@9.0"),S('TR5',9.45,12.1,"SAMMY@9.5 HAS@10.2 ACED@10.4 THE@10.75 MAP@10.9 WALL!@11.6"),
 S('TR5',14.85,17.05,"HE@14.9 IS@15.1 TRYING@15.3 HE@15.6 IS@15.7 ACTIVELY@15.8 TRYING@16.2 TO@16.35 PICK@16.45 IT@16.7 UP!@16.8"),
 S('TR5',17.15,18.55,"OKAY@17.2 GUYS@17.6 BRAND@17.9 NEW!@18.1"),
 S('TR5',18.75,21.3,"OH@18.8 AND@19.2 HE@19.3 GETS@19.4 TRICKED!@19.6 OH@20.2 MY@20.5 GOSH!@20.8")],
 music='Dereal_super_slowed',music_ss=20,sfx=[X('oof',[1,11.9],-2),X('bruh',[4,19.98],-4)],flash=[[1,11.85]])
go('O7','C',["When your Flores teammate","is actually HIM 😭"],[
 S('N2',17.95,18.75,"WHO@18.0 IS@18.1 THAT?!@18.25"),S('N2',7.0,8.95,"OH@8.1 MY@8.3 GOD@8.5"),S('N2',14.0,15.9,""),
 S('N2',16.15,19.35,"NICE@16.2 FOCAL!@16.75 OH@17.45 MY@17.6 GOSH!@17.75 WHO@18.0 IS@18.1 THAT?!@18.25",mute=[(18.47,19.4)])],
 music='Dixiephonk',music_ss=45,flash=[[1,7.0]],sfx=[X('vineboom',[3,18.5],-3)])
go('O8','C',["What did that shotgun","just do to him 😭"],[
 S('N5',8.0,10.05,"I@8.9 JUST@9.0 GOT@9.1 shit@9.25 ON@9.6 BRO!@9.8"),
 S('N5',22.25,23.1,"THAT'S@22.3 A@22.45 SHOTGUN!@22.6",cam=[0,0,640,358],cx=1180),
 S('N5',43.35,45.7,"I@43.4 JUST@43.5 GOT@43.65 PUMPED@43.8 ACROSS@44.2 THE@44.45 ROOM@44.6 NO@45.1 TROLL@45.3")],
 music='gone_gone_wasted_potential',music_ss=30,flash=[[0,8.35]],noswish=1,sfx=[X('vineboom',[0,8.38],-3),X('pump',[2,44.62],-5)])
SP=dict(credit='twitch.tv/itsspoit',cam=[0,252,502,282],face=.5)
GS=dict(cx=928,gz=1.07)
FC=lambda x:dict(full=1,cam=[x,0,606,359],cx=x+303,cy=718,gz=1.503,capy=1480)
go('O9','B',["ONE ROUND AWAY FROM","*CHAMPION IV* IN THE","NEW *SOLO/DUO* RANKED"],[
 S('SC1',57.35,58.25,"LET'S@57.4 GO!@57.75",**FC(637)),S('SC1',15.0,15.95,"",**GS),S('SC1',43.35,44.1,"",**GS),S('SC1',45.75,47.7,"CHAMP@45.9 number@46.7 FOUR!@47.1",**GS),S('SC1',48.05,49.3,"LET'S@48.1 GO!@48.7",**GS),
 S('SC1',56.75,58.5,"LET'S@56.8 GO!@57.2 LET'S@57.4 GO!@57.8",**FC(637))],
 title_end=2.6,music='Dixiephonk',music_ss=20,sfx=[X('animewow',[3,47.4],-7)],flash=[[1,15.0]],**SP)
go('O10','B',["*SPOIT* DIDN'T EXPECT","THIS MANY POINTS IN","*RANKED FLEX*"],[
 S('SC2',11.05,12.15,"43@11.1 POINTS!@11.7",cx=803,cy=586,gz=1.52,capy=1260),S('SC2',12.65,15.0,"Oh@12.7 my...@13.2 43!@13.8 43!@14.6",cx=803,cy=586,gz=1.52,capy=1260),
 S('SC2',32.15,34.75,"Holy...@32.2 HOLY@33.1 ELO,@33.6 bro!@34.3",**FC(657)),S('SC2',48.75,51.15,"Let's@48.8 fucking@49.2 GO,@49.6 dude!@49.8 Let's@50.1 fucking@50.3 GO,@50.6 dude!@50.8",**FC(657))],
 title_end=2.4,music='wealth_sonwyr',music_ss=35,sfx=[X('kaching',[0,12.02],-6),X('vineboom',[2,34.5],-4)],flash=[[2,32.17]],**SP)
go('O11','A',["THE NEW DOC IS","ACTUALLY INSANE"],[
 S('SA2',16.35,18.15,"YO,@16.4 HELP!@16.7 HELP!@17.1 HELP!@17.6"),S('SA2',19.4,22.25,"YO,@19.8 WHAT@20.55 THE...@20.72 How@21.2 am@21.3 I@21.4 NOT@21.55 DEAD?!@21.7",mute=[(20.78,21.08)]),
 S('SA2',22.75,24.4,"How@23.0 am@23.2 I@23.3 NOT@23.55 DEAD?!@23.7")],
 title_end=2.0,music='gone_gone_wasted_potential',music_ss=20,sfx=[X('ding',[1,19.55],-7),X('huh',[2,24.05],-3)],flash=[[1,19.42]],gall=1,**SP)
go('O12','C',["They forgot to check inside 💀","(new Solo/Duo Ranked)"],[
 S('SA5',17.55,18.7,"EVERYONE@17.6 IS@17.8 JUST@17.9 LOOKING@18.0 OUTSIDE@18.3"),S('SA5',18.75,19.25,"HEY@18.8"),S('SA5',20.35,20.85,"HEY@20.4"),S('SA5',21.85,22.5,"HEY!@21.9"),
 S('SA5',24.05,25.45,"THEY@24.1 HAVE@24.3 NO@24.5 IDEA@24.7 I'M@24.9 INSIDE@25.1"),S('SA5',25.45,27.95,"BUT@25.5 HEY@25.6 EVERYONE@25.9 IS@26.1 JUST@26.2 TURNING@26.4 THEIR@26.6 EYES@26.8 ALL@27.05 OF@27.15 A@27.25 SUDDEN@27.4"),
 S('SA5',40.55,43.75,"AND@40.6 LURKING@40.8 AS@41.3 A@41.4 STREAMER@41.5 IS@42.0 IMPOSSIBLE!@42.2",mute=[(43.2,43.8)])],
 music='Dereal_super_slowed',music_ss=10,sfx=[X('huh',[3,22.35],-4),X('vineboom',[6,42.8],-4)],gall=1,**SP)
for k,c in C.items():
    if c.pop('gall',0):
        for q in c['segs']: q.update(GS)
    json.dump(c,open(f'{R}/cfg/{k}.json','w'),indent=1,ensure_ascii=False); print(k,round(sum(s['t1']-s['t0'] for s in c['segs']),1),end=' ')
