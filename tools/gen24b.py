import json,sys
exec(open('/home/claude/clips/w24/gen24.py').read().split("for k,c in C.items()")[0]); C.clear()
def old(d,k):
    c=json.load(open(f'/home/claude/clips/{d}/cfg/{k}.json')); return [dict(s,w=' '.join(f"{w[0].replace(' ','_')}@{w[1]}" for w in s.get('words') or [])) for s in c['segments']]
def segs(d,k,zks,**ex):
    o=[]
    for i,s in enumerate(old(d,k)):
        q=dict(clip=s['clip'],t0=s['t0'],t1=s['t1'],w=s['w']); q.update(zks[i] if i<len(zks) else {}); o.append(q)
    return o
Z=lambda *a,**k: dict(zk=[list(x) for x in a],**k)
SP=dict(credit='twitch.tv/itsspoit',cam=[0,252,502,282],face=[0.5,0.45])
FC=lambda x: dict(cam=[x,0,606,359],cx=x+303,cy=718,gz=1.503,capy=1480)
go('O1','A',["ROCKET LEAGUE PLAYER","VS A SIEGE PRO"],[
 S('TR3',9.4,13.3,"Wait...@9.4 Mizu@9.6 just@10.2 KILLED@10.35 him?!@10.7 The@11.3 NOOB@11.4 has@12.2 taken@12.5 DOWN@13.1",game=dict(clip='TR3',t0=0.0),zk=[[0,1.0],[1.9,1.25]]),
 S('TR3',13.3,17.5,"the@13.3 PRO!@13.4 Oh@14.2 my@14.6 GOSH!@14.9 NO@15.8 WAY!@16.1",zk=[[0,1.45],[1.0,1.2],[2.4,1.0]],eyes=[2.8,4.1,1.7])],title_end=2.4,music='Dixiephonk',music_ss=30,flash=[3.9],sfx=[dict(name='vineboom',t=4.0,vol=.4)])
go('O2','A',["THE NERFED SMG-12 IS","STILL A CHEAT CODE"],segs('w22','TR2e',[Z((0,1),(3.6,1.25),gp=[0.9,2.4,4.6]),Z((0,1.0),(2.4,1.3),gp=[0.8]),Z((0,1.1),(1.4,1.3),(2.9,1.0),eyes=[3.6,4.7,1.6])]),title_end=3.4,music='Timeless_slowed_reverb',music_ss=30,sfx=[dict(name='vineboom',t=13.9,vol=.35)],key=['nerfed'])
go('O3','A',["ONE KILL AWAY FROM AN","ACE AT MATCH POINT"],segs('w22','TR6e',[Z((0,1),(2.7,1.2),(4.6,1.5),(6.4,1.2),eyes=[7.2,8.4,1.6],gp=[2.6,3.4])]),title_end=2.7,music='frank_saint_slowed',music_ss=20,flash=[4.55],sfx=[dict(name='animewow',t=5.9,vol=.3)],key=['ace'])
go('O4','B',["*NOOR'S* VOICE ACTOR","DISCOVERED THE NEW","*FLORES BUFF*"],segs('w22','TR1e',[Z((0,1),(2.2,1.2),(5.3,1.45),gp=[2.0,5.2]),Z((0,1.0),(2.4,1.25),eyes=[3.8,4.9,1.7])]),title_end=2.3,music='wealth_sonwyr',music_ss=10,key=['flores','buff'])
go('O5','C',["Noor's voice actor is","actually cracked 😭"],segs('w22','TR4e',[Z((0,1),(1.3,1.2),(3.4,1.0),gp=[1.4]),Z((0,1.15),(2.7,1.4),gp=[2.3]),Z((0,1.5)),Z((0,1.0),(1.1,1.3),eyes=[1.4,2.35,1.6])]),music='gone_gone_wasted_potential',music_ss=30,sfx=[dict(name='vineboom',t=13.3,vol=.4)])
go('O6','C',["Bro wasted his Ace charge 💔"],segs('w22','TR5e',[Z((0,1),(1.9,1.3),(3.1,1.6)),Z((0,1.0),(2.3,1.2),(4.7,1.0),eyes=[5.3,6.5,1.8],gp=[4.7])]),music='Dereal_super_slowed',music_ss=20,sfx=[dict(name='bruh',t=3.4,vol=.4)])
go('O7','C',["When your Flores teammate","is actually HIM 😭"],segs('w23','N2e',[Z((0,1),(2.0,1.3)),Z((0,1.0),(4.1,1.25),(5.4,1.5),eyes=[5.9,6.9,1.5])]),music='Dixiephonk',music_ss=45)
go('O8','C',["What did that shotgun","just do to him 😭"],[dict(clip='N5',t0=7.5,t1=11.1,w="I@8.9 JUST@9.0 GOT@9.1 shit@9.25 ON@9.6 BRO!@9.8",**Z((0,1),(1.3,1.35))),dict(clip='N5',t0=12.2,t1=14.6,w='',**Z((0,1.2))),dict(clip='N5',t0=20.65,t1=23.5,w="BUT@20.8 THAT'S@22.3 A@22.45 SHOTGUN!@22.6",cam=[0,0,640,358],cx=1180,**Z((0,1),(1.6,1.3))),dict(clip='N5',t0=43.2,t1=45.9,w="I@43.4 JUST@43.5 GOT@43.65 PUMPED@43.8 ACROSS@44.2 THE@44.45 ROOM@44.6 NO@45.1 TROLL@45.3",**Z((0,1.1),(0.6,1.3),eyes=[1.8,2.6,1.6])),dict(clip='N6',t0=36.55,t1=37.6,w='',**Z((0,1)))],music='gone_gone_wasted_potential',music_ss=30,flash=[0.8],sfx=[dict(name='vineboom',t=0.85,vol=.5)])
s=segs('w22','SC1e',[Z((0,1)),Z((0,1.15)),Z((0,1.0),(1.1,1.2),(2.3,1.45),(3.4,1.6)),FC(637)])
go('O9','B',["ONE ROUND AWAY FROM","*CHAMPION IV* IN THE","NEW *SOLO/DUO* RANKED"],s,title_end=3.4,music='Dixiephonk',music_ss=20,sfx=[dict(name='animewow',t=5.7,vol=.3)],punch=[5.7,8.7],**SP)
s=segs('w22','SC2d',[dict(cx=803,cy=586,gz=1.52,**Z((0,1),(1.3,1.2),(3.5,1.4))),FC(657),FC(657)])
go('O10','B',["*SPOIT* DIDN'T EXPECT","THIS MANY POINTS IN","*RANKED FLEX*"],s,title_end=3.0,music='wealth_sonwyr',music_ss=35,sfx=[dict(name='vineboom',t=0.8,vol=.35)],punch=[5.6,7.9],**SP)
go('O11','A',["THE NEW DOC IS","ACTUALLY INSANE"],[dict(q,t0=16.1) for q in segs('w22','SA2d',[Z((0,1),(1.3,1.35),(2.9,1.0),(5.0,1.5),(6.4,1.2),eyes=[7.4,8.7,1.7],gp=[3.0,4.4])])],title_end=2.6,music='gone_gone_wasted_potential',music_ss=20,**SP)
go('O12','C',["They forgot to check inside 💀","(new Solo/Duo Ranked)"],segs('w22','SA5e',[Z((0,1),(1.3,1.2),(2.9,1.35),(4.3,1.55)),Z((0,1.0),(1.4,1.2),(3.3,1.4)),Z((0,1.0),(1.4,1.3),eyes=[2.4,3.5,1.6])]),music='Dereal_super_slowed',music_ss=10,**SP)
for k,c in C.items(): json.dump(c,open(f'{R}/cfg/{k}.json','w'),indent=1,ensure_ascii=False); print(k,round(sum(s.get('freeze') or s['t1']-s['t0'] for s in c['segs']),1),end=' ')
