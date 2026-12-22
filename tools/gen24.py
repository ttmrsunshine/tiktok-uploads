import json, sys
sys.path.insert(0,'/home/claude/r5'); import emo
R='/home/claude/clips/w24'; C={}
def go(n,style,title,segs,**kw):
    c=dict(name=n,root=R,style=style,title=title,segs=segs); c.update(kw); C[n]=c
def S(clip,t0,t1,w='',**k): return dict(clip=clip,t0=t0,t1=t1,w=w,**k)
NO=dict(clip='B8',t0=0.3,cx=234,cy=800,gz=2.1,push=0.12)
emo.chat_card('YBzera','No one said that',R+'/chat_nobody.png',w=800,fs=54)
# 1 Noor voice actor
go('K1','B',["*NOOR'S* REAL","VOICE ACTOR JOINED","*BEAULO'S* TOURNAMENT"],[
 S('B8',0.3,4.3,aud=dict(clip='B1',t0=20.0),game=NO,zk=[[0,1.0],[2.0,1.18]]),
 S('B1',31.8,37.15,"What@31.9 if@32.0 they@32.1 BAN@32.2 it?!@32.4 If@32.7 they@32.9 ban@33.0 it,@33.3 I@33.9 will@34.1 go@34.3 into@34.6 THEIR@35.0 STREAM@35.4 and@35.8 PERSONALLY@36.1",zk=[[0,1.0],[2.1,1.25],[4.2,1.0]]),
 S('B1',37.15,40.3,"give@37.2 them@37.6 shit@37.8 my@38.2 FRIENDS!@38.3 Good@39.3 luck,@39.5 GENTLEMEN!@39.8",game=dict(NO,t0=2.6),zk=[[0,1.35]],eyes=[2.1,3.1,1.6])],
 title_end=4.0,music='frank_saint_slowed',music_ss=20,sfx=[dict(name='vineboom',t=8.0+2.3,vol=.3)])
# 7 real life line
go('K7','A',["NOOR'S VOICE ACTOR","DID IT IN REAL LIFE"],[
 S('B7',9.8,12.5,"Are@9.9 you@10.0 guys@10.2 ready@10.3 to@10.5 play@10.6 come@11.0 JANUARY@11.4 2ND?@12.0",game=dict(clip='B7',t0=31.6,cx=990,gz=1.0,push=.08)),
 S('B7',19.0,22.95,"I'm@19.1 ready.@19.3 We@19.9 will@20.0 CRUSH@20.4 the@20.9 ENEMY@21.1 TEAM,@21.4 my@21.8 FRIENDS!@21.9 TOGETHER!@22.3",game=dict(NO,t0=0.5),zk=[[0,1.0],[0.9,1.2]]),
 S('B7',24.4,26.2,"He@24.6 did@24.7 the@24.9 THING!@25.0 He@25.3 did@25.4 the@25.5 THING!@25.6",game=dict(clip='B7',t0=34.5,cx=1060,push=.1),zk=[[0,1.3]],eyes=[0.9,1.8,1.7])],
 title_end=2.75,music='wealth_sonwyr',music_ss=15)
# 2 question
go('K2','A',["WOULD YOU EVER PLAY","ANOTHER OPERATOR?"],[
 S('B2',34.0,38.75,"Dude,@34.1 think@34.5 about@34.6 it,@34.7 man.@34.9 Imagine@35.5 if@35.9 you@36.0 were@36.2 LITERALLY@36.3 an@37.0 OPERATOR@37.2 based@37.8 off@38.2 of@38.3 YOU!@38.5",game=dict(NO),zk=[[0,1.0],[1.5,1.22]]),
 S('B2',38.75,42.7,"I@38.8 mean,@39.0 would@39.4 you@39.6 EVER@39.8 hop@40.0 OFF?@40.3 Nah,@40.8 I'd@41.1 be@41.35 MAINING@41.45 it@41.8 EVERY@41.9 ROUND!@42.2",zk=[[0,1.0],[2.0,1.25]]),
 S('B2',43.7,47.1,"He@43.8 could@44.0 be@44.1 the@44.2 WORST@44.3 operator@44.6 in@45.0 the@45.1 game,@45.3 I'm@46.0 ON@46.3 THAT!@46.7",zk=[[0,1.0],[2.2,1.3]],eyes=[2.4,3.4,1.6])],
 title_end=3.4,music='restless_instruemntal',music_ss=10)
# 4 PC
go('K4','C',["Beaulo's PC did NOT survive","his own tournament 💀"],[
 S('B4',52.0,56.75,"Yo@52.2 BEAULO@52.5 you@52.8 GOOD?@53.0 DUDE@53.7 MY@54.2 PC@54.6 JUST@55.4 BLEW@55.7 UP!@56.3",zk=[[0,1.0],[1.7,1.2],[3.5,1.4]]),
 dict(clip='B4',t0=56.7,freeze=0.55,z=1.55,push=.1),
 S('B4',56.9,61.9,"OH@57.0 GOSH@57.3 WHAT'S@58.1 GOING@58.4 ON?@59.0 IS@60.6 IT@60.9 CATCHING@61.0 FLAMES?!@61.4",zk=[[0,1.0],[1.2,1.2],[3.6,1.4]],eyes=[3.9,5.0,1.8])],
 music='gone_gone_wasted_potential',music_ss=8,flash=[4.75],sfx=[dict(name='vineboom',t=4.75,vol=.55)])
# 5 mouse pad
go('K5','C',["Bro needs a bigger mouse pad 😭"],[
 S('B5',8.7,12.0,"OH@11.55",zk=[[0,1.0],[2.2,1.25]],gp=[1.6]),
 dict(clip='B5',t0=11.95,freeze=0.5,z=1.5,push=.1),
 S('B5',12.1,18.95,"OH@12.2 LOU@13.0 HE@13.8 NEEDS@13.9 THE@14.1 BEAULO@14.2 MOUSE@14.6 PAD!@15.0 OH@16.6 GOSH@16.9 HE'S@17.3 HITTING@17.4 THAT@17.7 WITH@17.8 THE@17.9 BEAULO@18.0 MOUSE@18.3 PAD!@18.5",zk=[[0,1.35],[1.5,1.0],[4.4,1.3]],eyes=[5.6,6.8,1.7])],
 music='Dixiephonk',music_ss=12,flash=[3.3],sfx=[dict(name='bruh',t=3.3,vol=.5)])
# 6 1v1
go('K6','A',["ONE KILL FOR THE WIN","IN BEAULO'S TOURNAMENT"],[
 S('B6',26.7,30.7,"ONE@27.35 V@27.55 ONE!@27.75 Aiden@28.7 versus@29.1 SENVALE!@29.4",zk=[[0,1.0],[0.7,1.25],[2.2,1.0]]),
 S('B6',31.6,33.6,"",zk=[[0,1.3]],vol=.7),
 S('B6',37.5,42.5,"OH!@40.0 AIDENTAX@40.6 CLOSES@41.4 GAME,@41.9 BABY!@42.3",zk=[[0,1.0],[1.8,1.25],[3.0,1.45]],gp=[1.75],eyes=[3.8,5.0,1.6])],
 title_end=3.6,music='Dereal_super_slowed',music_ss=20,flash=[7.75],key=['aidentax'])
# 8 LeBron
go('K8','B',["*RICCI* GOT EXPOSED","BY HIS *OWN CHAT*","NEXT TO *BEAULO*"],[
 S('B8',29.6,35.25,"This@29.7 is@29.8 like@29.9 LEBRON@30.1 and@30.6 MJ@30.7 watching@31.3 BASKETBALL@32.2 together!@33.0 That's@34.6 what@34.8 SOMEBODY@34.9 SAID!@35.05",zk=[[0,1.0],[1.7,1.2],[3.9,1.0]]),
 S('B8',51.0,59.7,"What@52.5 do@52.8 you@52.9 MEAN@53.0 NOBODY@53.2 SAID@53.5 THAT,@53.8 bro?@54.0 I'm@54.4 trying@54.6 to@54.7 like@54.9 GAS@55.8 MYSELF@56.1 UP@56.4 near@56.6 B!@56.8 Bro,@57.5 somebody@57.8 LITERALLY@58.2 said@58.5 that@58.6 in@58.8 the@58.95 TIKTOK@59.0 CHAT!@59.4",zk=[[0,1.25],[1.5,1.45],[3.4,1.0],[4.8,1.25],[6.5,1.4]])],
 title_end=4.6,music='Timeless_slowed_reverb',music_ss=15,inserts=[dict(img=R+'/chat_nobody.png',t0=5.75,t1=8.6,yc=890,w=800)],sfx=[dict(name='bruh',t=5.9,vol=.35)])
# 9 Costco
go('K9','A',["RICCI'S GAME PLAN FOR","A $10,000 TOURNAMENT"],[
 S('B9',12.55,14.05,"What@12.6 are@12.7 you@12.8 SAYING@13.0 after@13.4 the@13.7 TIMEOUT?@13.85",game=dict(clip='B5',t0=4.0)),
 S('B9',36.2,40.75,"I@36.3 would@36.5 have@36.6 to@36.7 get@36.8 on@37.0 PHANTOM'S@37.1 ass@37.6 and@37.8 start@38.0 SCREAMING@38.2 at@38.55 him@38.65 be@38.9 like@39.0 YO@39.2 PHANTOM,@39.4 you@39.75 need@39.85 to@39.95 WAKE@40.05 UP!@40.4",game=dict(clip='B8',t0=60.0),zk=[[0,1.0],[1.8,1.25],[2.9,1.45]]),
 S('B9',42.95,48.6,"just@43.0 HOPE@43.5 Lou@43.8 doesn't@44.1 give@44.3 the@44.5 FIRST@44.6 PICKS@44.8 like@45.05 COSTCO@45.2 FREE@45.7 SAMPLES!@46.0 And@47.0 just@48.0 PRAY!@48.2",game=dict(clip='B5',t0=8.7),zk=[[0,1.0],[2.2,1.35],[4.0,1.1]],eyes=[4.6,5.6,1.7])],
 title_end=3.0,music='wealth_sonwyr',music_ss=40,sfx=[dict(name='kaching',t=8.4,vol=.35)])
# 3 Monty
go('K3','B',["ROCKET LEAGUE PLAYER","TRIES *MONTAGNE*","IN *SIEGE*"],[
 S('B3',26.6,35.9,"He@27.3 KILLED@27.4 me!@27.6 He's@27.9 in@28.1 FRONT@28.2 of@28.3 me!@28.4 He's@28.5 in@28.7 FRONT@28.75 of@28.9 me!@29.0 I'm@29.3 BLOCKING@29.5 him!@29.8 He's@30.2 right@30.3 HERE!@30.4 He's@30.65 right@30.75 HERE!@30.9 I'm@31.1 BLOCKING@31.2 him!@31.5 I'm@31.8 BLOCKING@32.0 him!@32.4 ass@33.6 I'm@34.1 WALKING@34.3 at@34.55 him!@34.7 I'm@34.9 WALKING@35.1 at@35.3 him!@35.4",zk=[[0,1.0],[2.7,1.2],[4.5,1.0],[5.2,1.3],[7.5,1.0]]),
 S('B3',44.4,46.5,"What@44.6 is@44.8 GOING@45.0 ON@45.3 right@45.6 NOW?!@45.8",zk=[[0,1.35]]),
 S('B3',48.1,50.0,"These@48.2 are@48.5 some@48.6 CRAZY@49.4 COMMS!@49.65",zk=[[0,1.1]],eyes=[0.8,1.9,1.8])],
 title_end=2.7,music='Dixiephonk',music_ss=30)
# D3
go('K10','C',["Losing to the noob of the lobby 😭"],[
 S('D3',3.6,6.9,"",zk=[[0,1.0]],vol=.9,gp=[2.0]),
 dict(clip='D3',t0=5.95,freeze=0.5,z=1.0,push=.12),
 S('D3',7.7,14.7,"I@11.5 JUST@11.7 GOT@11.8 FRIED@12.0 BY@12.4 THE@12.5 NOOB@12.6 BRO@13.1 OH@13.8 MY@14.1 GOSH@14.3",zk=[[0,1.15],[3.7,1.35],[6.0,1.6]])],
 music='gone_gone_wasted_potential',music_ss=30,flash=[3.3],sfx=[dict(name='vineboom',t=3.3,vol=.5)])
go('K11','A',["THE COUNTDOWN WENT","COMPLETELY WRONG"],[
 S('D2',10.0,13.1,"All@10.1 right,@10.2 you@10.3 guys@10.5 READY?@10.7 Yeah,@11.7 I'm@11.9 READY!@12.1 All@12.5 right,@12.6 let's@12.7 GO!@12.8",zk=[[0,1.0]]),
 S('D2',18.6,22.6,"He's@20.7 on@20.9 the@21.0 WINDOW!@21.1 He@21.8 was@21.9 on@22.0 the@22.1 WINDOW!@22.2",zk=[[0,1.2]],gp=[1.0,2.5]),
 S('D2',25.2,31.6,"Jumped@25.5 IN!@25.7 Jumped@25.8 IN!@26.2 NICE!@27.0 NICE!@27.9 LET'S@28.7 GET@29.0 IT,@29.1 BABY!@29.4 COME@30.1 ON!@30.3 COME@31.1 ON!@31.4",zk=[[0,1.0],[2.6,1.25],[4.8,1.5]],gp=[0.8,2.0])],
 title_end=3.1,music='Dereal_super_slowed',music_ss=40)
for k,c in C.items(): json.dump(c,open(f'{R}/cfg/{k}.json','w'),indent=1,ensure_ascii=False)
print(len(C))
