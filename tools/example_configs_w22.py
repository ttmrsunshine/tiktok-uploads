import json
src=open('gen.py').read().split("# ======== SPOIT (orig1) ========")[0]; exec(src)
for B in (RIC,SPO): B.update(phrase=3,phrase_chars=16,caps_always=True,title_end=4.0,cap_fs=80)
def W(s):
    t=[x.rsplit('@',1) for x in s.split()]; t=[(a.replace('_',' '),float(b)) for a,b in t]
    return [[a,b,min(b+0.45,t[i+1][1]-0.01) if i+1<len(t) else b+0.45] for i,(a,b) in enumerate(t)]
old=lambda k:json.load(open(f'cfg/{k}.json'))
def S(k,i,a,b,w=None):   # reuse framing of old segment i, new times and exact words
    s=dict(old(k)['segments'][i]); s.update(t0=a,t1=b); s.pop('text',None); s.pop('mute_ranges',None); s['talk']=bool(w)
    if w: s['words']=W(w)
    else: s.pop('words',None); s.pop('talk')
    return s
def go(k,new,base,title,segs,react=[],sf=[],**kw):
    o=old(k); mk(new,base,title,o['music'].split('/')[-1],o['music_ss'],segs,react,sf,**kw)
go('SC1c','SC1d',SPO,["SPOIT WAS ONE ROUND AWAY","FROM CHAMPION IV"],[S('SC1c',0,14.4,16.6),
 S('SC1c',1,44.8,49.4,"Champ@45.9 number@46.7 FOUR!@47.1 Let's@48.1 GO!@48.7"),S('SC1c',2,56.5,59.2,"Let's@56.8 go!@57.2 Let's@57.4 GO!@57.8")],[(1,47.1,1.2)],[dict(name='animewow',t=4.6,vol=0.3)],cap_y=1430)
go('SC2c','SC2d',SPO,["SPOIT DIDN'T EXPECT","THIS MANY RANK POINTS"],[S('SC2c',0,10.3,15.0,"43@11.1 points!@11.7 Oh@12.7 my...@13.2 43!@13.8 43!@14.6"),
 S('SC2c',1,31.9,34.8,"Holy...@32.2 HOLY@33.1 elo,@33.6 bro!@34.3"),S('SC2c',2,48.6,51.2,"Let's@48.8 fucking@49.2 GO,@49.6 dude!@49.8 Let's@50.1 fucking@50.3 GO,@50.6 dude!@50.8")],[],[dict(name='vineboom',t=0.8,vol=0.3)],cap_y=1430)
go('SA1c','SA1d',SPO,["SPOIT HAD 1 HP LEFT","AND TWO ENEMIES ALIVE"],[S('SA1c',0,62.6,69.0,"WOW!@66.4"),S('SA1c',1,70.7,74.0,"There@70.8 is@71.0 no@71.2 fucking@71.4 WAY@71.7 you@71.9 got@72.0 THAT!@72.2"),
 S('SA1c',1,74.8,76.9,"Yo,@74.9 these@75.2 guys@75.4 just@75.6 got@75.8 shit@76.05 on!@76.5"),S('SA1c',2,185.2,188.0,"The@185.3 fact@185.4 that@185.55 I@185.6 was@185.7 1_HP@185.9 there@186.4 and@186.5 I@186.6 still@186.7 clutched@186.8 that@187.1 was@187.2 kinda@187.3 CRAZY!@187.6")],[(1,72.3,1.5)],[dict(name='vineboom',t=7.9,vol=0.3)])
go('SA2','SA2d',SPO,["HOW IS SPOIT NOT DEAD?","THE NEW DOC IS CRAZY"],[S('SA2',0,14.5,25.0,"Yo,@14.7 he's@15.0 in@15.15 the@15.25 hallway!@15.35 Yo,@16.4 HELP!@16.7 HELP!@17.1 HELP!@17.6 How@21.2 am@21.3 I@21.4 not@21.55 DEAD?!@21.7 How@23.0 am@23.2 I@23.3 not@23.55 DEAD?!@23.7")],[(0,21.3,1.6)],[dict(name='huh',t=8.0,vol=0.3)])
go('SA3c','SA3d',SPO,["SPOIT HID IN THIS CORNER","AND NOBODY CHECKED IT"],[S('SA3c',0,12.2,15.3,"for@12.3 the@12.4 next@12.6 30@12.75 seconds@13.3 and@14.2 hopefully@14.4 they@14.75 don't@14.9 LOOK@15.05"),S('SA3c',1,23.6,25.4),S('SA3c',2,27.4,29.6),S('SA3c',3,43.4,46.0),S('SA3c',4,52.0,55.6),
 S('SA3c',5,56.6,60.1,"Ah,@58.0 that's@58.2 a@58.4 little@58.5 ACE,@58.7 baby!@59.1 Come@59.45 ON!@59.7")],[(5,58.5,1.4)],[dict(name='vineboom',t=15.4,vol=0.3)])
go('SA5b','SA5d',SPO,["SPOIT WAS ALREADY INSIDE","AND NOBODY NOTICED"],[S('SA5b',0,17.5,22.9,"Everyone@17.6 is@17.8 just@17.9 looking@18.0 outside@18.3 Hey@18.8 Hey@20.4 HEY!@21.9"),S('SA5b',0,24.0,27.9,"They@24.1 have@24.3 no@24.5 idea@24.7 I'm@24.9 INSIDE,@25.1 but@25.5 hey,@25.6 everyone@25.9 is@26.1 just@26.2 turning@26.4 their@26.6 eyes@26.8 all@27.05 of@27.15 a@27.25 SUDDEN@27.4"),
 S('SA5b',1,40.5,44.2,"And@40.6 lurking@40.8 as@41.3 a@41.4 streamer@41.5 is@42.0 IMPOSSIBLE!@42.2 I'll@43.3 tell@43.45 you@43.6 that@43.75")],[(0,21.8,1.0)],[dict(name='huh',t=11.2,vol=0.25)])
go('SA6c','SA6d',SPO,["SPOIT NEEDED ONE MORE","KILL FOR THE ACE"],[S('SA6c',0,3.0,5.4),S('SA6c',1,13.6,16.0),S('SA6c',2,22.6,25.0),S('SA6c',3,29.6,33.4,"NICE!@32.5"),
 S('SA6c',4,42.7,45.3,"Oh,@42.9 sorry@43.1 for@43.3 stealing@43.45 your@43.85 ACE!@44.0")],[(4,43.7,1.5)],[dict(name='vineboom',t=12.3,vol=0.3)])
go('SA7b','SA7d',SPO,["SPOIT SAW THIS SKIN","FOR THE FIRST TIME"],[S('SA7b',0,9.0,9.8),S('SA7b',1,9.8,12.55,"Oh@10.8 my@11.15 GOD,@11.3 who@11.6 is@11.75 THAT?!@11.9"),S('SA7b',2,12.55,14.6,"an@12.55 ASTRONAUT?!@12.65 What@13.3 the@13.55 HELL?!@13.8")],[],[dict(name='huh',t=2.7,vol=0.3)])
go('TR1c','TR1d',RIC,["THIS NOOB DISCOVERED","THE NEW FLORES BUFF"],[S('TR1c',0,31.6,39.4,"He's@32.6 got@32.8 this!@33.0 Sammy...@33.4 new@33.8 FLORES@34.0 BUFF!@34.6 Oh@37.0 my@37.3 GOSH!@37.5 SAMMY!@38.7"),
 S('TR1c',1,52.4,57.4,"There@52.5 is@52.8 nothing@53.0 more@53.5 in@53.8 this@54.0 world@54.2 that@54.5 I@54.6 would@54.75 have@54.9 wanted@55.0 for@55.4 Sammy@55.6 to@56.05 clutch@56.25 that@56.7 OUT!@56.9")],[(0,37.0,1.4)],[],cap_y=1500)
go('TR2c','TR2d',RIC,["HE USED THE NERFED SMG-12","AND RICCI LOST IT"],[S('TR2c',0,7.0,13.4,"WHOA!@7.7 Oh...@10.4 oh@10.8 my@11.2 GOSH!@11.6 LEKY!@13.0"),S('TR2c',1,22.6,26.0,"Oh@25.0 my@25.35 GOSH!@25.6"),
 S('TR2c',2,44.4,49.2,"That's@44.6 with@44.8 a@45.0 NERFED@45.1 SMG-12@45.6 too!@46.3 That's@46.6 just@46.75 straight@46.9 face,@47.2 straight@47.8 tapping@48.1 HEADS!@48.6")],[(0,11.1,1.3)],[dict(name='vineboom',t=14.0,vol=0.25)],cap_y=1500)
go('TR3b','TR3d',RIC,["A ROCKET LEAGUE PLAYER","JUST KILLED A SIEGE PRO"],[S('TR3b',0,8.9,17.6,"Wait...@9.3 Mizu@9.6 just@10.2 KILLED@10.35 him?!@10.7 The@11.3 noob@11.4 has@12.2 taken@12.5 down@13.1 the@13.3 PRO!@13.4 Oh@14.2 my@14.6 GOSH!@14.9 NO@15.8 WAY!@16.1")],[(0,14.3,1.6)],[dict(name='vineboom',t=4.6,vol=0.3)],cap_y=1500)
go('TR4c','TR4d',RIC,["THE BEST NOOB RICCI","HAS EVER SEEN"],[S('TR4c',0,8.4,14.0,"Oh...@8.5 oh@9.8 my@10.3 GOSH!@10.5 Wait,@11.9 Lou@12.3 died@12.7 to@12.9 a@13.1 cap_can!@13.2"),S('TR4c',1,31.7,35.9,"Oh@31.8 my@32.2 GOSH!@32.5 He@34.45 killed@34.6 PHANTOM@34.9 too!@35.4"),
 S('TR4c',2,39.8,41.6,"NO@40.2 WAY!@40.6"),S('TR4c',2,44.6,47.0,"This@44.8 might@45.0 be@45.25 the@45.35 best@45.45 NOOB@45.7 we've@46.2 EVER@46.4 SEEN!@46.6")],[(2,40.1,1.3)],[dict(name='vineboom',t=13.6,vol=0.25)],cap_y=1500)
go('TR5b','TR5d',RIC,["THIS NOOB USED HIS ACE","ON THE WRONG WALL"],[S('TR5b',0,8.4,12.6,"Oh...@8.6 oh...@9.0 Sammy@9.5 has@10.2 ACED@10.4 the@10.75 map@10.9 WALL!@11.6"),
 S('TR5b',0,14.8,21.4,"He@14.9 is@15.1 trying,@15.3 he@15.6 is@15.7 actively@15.8 trying@16.2 to@16.35 pick@16.45 it@16.7 UP!@16.8 Okay@17.2 guys,@17.6 brand@17.9 new!@18.1 Oh,@18.8 and@19.2 he@19.3 gets@19.4 TRICKED!@19.6 Oh@20.2 my@20.5 GOSH!@20.8")],[(0,11.5,1.0)],[dict(name='bruh',t=3.5,vol=0.25)],cap_y=1500)
go('TR6c','TR6d',RIC,["ONE KILL AWAY FROM AN ACE","IN A $10K TOURNAMENT"],[S('TR6c',0,17.6,26.1,"Oh@18.4 wow!@18.6 Skimmed@20.4 his@20.7 HEAD!@20.9 LOU!@22.2 LOU!@22.9 With@23.2 an@23.35 ACE!@23.5 What@24.1 a@24.45 ROUND@24.6 out@24.9 of@25.0 LOUIE!@25.1")],[(0,22.4,1.6)],[dict(name='animewow',t=6.0,vol=0.3)],cap_y=1500)
for k,c in C.items(): json.dump(c,open(f'cfg/{k}.json','w'),indent=1); print(k,round(sum(s['t1']-s['t0'] for s in c['segments']),1),end=' | ')
