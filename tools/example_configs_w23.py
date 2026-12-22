import json
src=open('/home/claude/clips/w22/gen.py').read().split("# ======== SPOIT (orig1) ========")[0].replace('/home/claude/clips/w22','/home/claude/clips/w23')
exec(src)
for B in (RIC,SPO): B.update(phrase=3,phrase_chars=16,caps_always=True,title_end=4.2,cap_fs=80)
def W(s):
    t=[x.rsplit('@',1) for x in s.split()]; t=[(a.replace('_',' '),float(b)) for a,b in t]
    return [[a,b,min(b+0.45,t[i+1][1]-0.01) if i+1<len(t) else b+0.45] for i,(a,b) in enumerate(t)]
mk('N5a',RIC,["RICCI DIDN'T KNOW A","SHOTGUN COULD DO THIS"],'gone_gone_wasted_potential.wav',30,[
 dict(clip='N5',t0=7.5,t1=11.1,cx=960,words=W("I@8.9 just@9.0 got@9.1 shit@9.25 on,@9.6 bro!@9.8 What@10.2 the@10.35 fuck?@10.5")),
 dict(clip='N5',t0=12.2,t1=14.6,cx=960),
 dict(clip='N5',t0=18.25,t1=19.5,cx=1180,cam=[0,0,640,358],words=W("Bro...@18.4 bro...@18.9")),
 dict(clip='N5',t0=20.65,t1=23.5,cx=1180,cam=[0,0,640,358],words=W("but@20.8 that's@22.3 a@22.45 SHOTGUN!@22.6")),
 dict(clip='N5',t0=43.2,t1=45.9,cx=960,words=W("I@43.4 just@43.5 got@43.65 pumped@43.8 across@44.2 the@44.45 room,@44.6 no@45.1 troll.@45.3"))],
 react=[(1,12.4,1.6),(3,22.2,1.1)],sf=[dict(name='vineboom',t=0.85,vol=0.3)])
mk('N2a',RIC,["RICCI HAD NO WORDS","AFTER THIS FLORES 1V2"],'Dixiephonk.wav',45,[
 dict(clip='N2',t0=6.0,t1=9.7,cx=960,words=W("Oh@8.1 my@8.3 God.@8.5")),
 dict(clip='N2',t0=12.0,t1=18.95,cx=960,words=W("NICE,@16.2 Focal!@16.75 Oh@17.45 my@17.6 GOSH!@17.75 Who@18.0 is@18.1 that?!@18.25"))],
 react=[(1,16.1,1.8)],sf=[])
mk('N1a',RIC,["WATCH WHAT HAPPENS WHEN","RICCI STARTS PLANTING"],'wealth_sonwyr.wav',35,[
 dict(clip='N1',t0=16.2,t1=20.5,cx=960,words=W("Planting,@16.5 I'm@16.75 planting!@16.9 Fifty.@20.05")),
 dict(clip='N1',t0=23.7,t1=29.4,cx=960,words=W("NICE!@24.55 Come@25.35 on,@25.6 Snake!@25.95 Snake,@27.8 BABY!@28.4"))],
 react=[(1,27.75,1.3)],sf=[dict(name='animewow',t=5.2,vol=0.25)])
mk('N6a',RIC,["HE COUNTED 3, 2, 1","AND RICCI NEVER SWUNG"],'Dereal_super_slowed.wav',20,[
 dict(clip='N6',t0=10.6,t1=15.4,cx=960,words=W("Yeah,@10.7 swing@10.9 with@11.1 me.@11.2 Three...@12.2 two...@13.2 ONE!@13.8")),
 dict(clip='N6',t0=18.0,t1=22.1,cx=960,words=W("No,@19.4 what@19.65 was@19.75 that?@19.9 I@20.3 wanted@20.4 you@20.6 to@20.8 swing@20.9 with@21.1 me@21.3 too,@21.45 bro!@21.8")),
 dict(clip='N6',t0=24.0,t1=26.9,cx=960,words=W("I@24.1 was@24.2 in@24.4 the@24.5 corner!@24.6 I@25.2 thought@25.3 you@25.4 were@25.5 on@25.75 the@25.9 other@26.05 side@26.2 of@26.3 the@26.35 wall!@26.45")),
 dict(clip='N6',t0=29.7,t1=32.6,cx=960,words=W("Yeah,@29.8 I@30.0 had@30.1 to@30.2 full@30.3 sprint@30.6 though,@30.8 I@31.0 wasn't@31.1 like@31.4 ready!@31.55")),
 dict(clip='N6',t0=35.1,t1=37.1,cx=960,words=W("Scared@35.3 the@35.6 piss@35.7 out@35.95 of@36.05 me,@36.2 bro!@36.4"))],
 react=[(4,35.7,0.6)],sf=[dict(name='bruh',t=7.6,vol=0.25)])
import os
for k,c in C.items():
    json.dump(c,open(f'cfg/{k}.json','w'),indent=1); print(k,round(sum(s['t1']-s['t0'] for s in c['segments']),1))
