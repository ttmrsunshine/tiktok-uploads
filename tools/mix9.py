#!/usr/bin/env python3
"""Nur den Ton eines fertigen r9-Clips neu mischen (Bild bleibt unangetastet): python3 mix9.py cfg.json [ausgabe.mp4]
Zusaetzliche cfg-Schluessel: music_under (dB unter Stimme, Standard 6), duck (dB leiser solange geredet wird, Standard 3.5),
mdrop [track_sek, zeitpunkt] = diese Stelle des Tracks genau auf den Zeitpunkt legen, mcut [[zeitpunkt, dauer]] = Musikstopp,
mlow [[von, bis]] = Musik dumpf (Filter), mvol [[von, bis, dB]] = Musik, vvol [[von, bis, dB]] = Stimme, lev = leise Saetze automatisch angleichen (max. dB, z. B. 9)"""
import json,sys,subprocess,re,os,numpy as np
from pedalboard import Pedalboard,Limiter,LowpassFilter
cfg=json.load(open(sys.argv[1])); ROOT=cfg['root']; N=cfg['name']; SR=48000
SRC=lambda c:f'{ROOT}/src/{c}.mp4'; PROF=re.compile(r"^(fuck\w*|shit\w*|ass|bitch\w*|damn|nigg\w*|retard\w*)$",re.I)
def pcm(a,af=None):
    r=subprocess.run(['ffmpeg','-v','error']+a+(['-af',af] if af else [])+['-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True); return np.frombuffer(r.stdout,np.float32).reshape(-1,2).copy()
def lufs(x):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); m=re.findall(r'I:\s+(-?[\d.]+) LUFS',r); p=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r); return (float(m[-1]) if m else -20.),(float(p[-1]) if p else 0.)
db=lambda v:10**(v/20)
def limit(x,l,rel):   # Limiter mit Vorausschau, ohne Zeitversatz
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'alimiter=limit={l}:attack=4:release={rel}:level=false:latency=1','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True); y=np.frombuffer(r.stdout,np.float32).reshape(-1,2).copy(); return np.pad(y[:len(x)],((0,max(0,len(x)-len(y))),(0,0)))
V=[];starts=[];tp=0.
for s in cfg['segs']:
    dur=round((s['t1']-s['t0'])*60)/60; a=s.get('aud') or {}; ac=a.get('clip',s['clip']); at=a.get('t0',s['t0'])
    W=[(x.rsplit('@',1)[0].replace('_',' '),float(x.rsplit('@',1)[1])) for x in s.get('w','').split()]; mut=list(s.get('mute',[]))
    for k,(t,ta) in enumerate(W):
        nx=W[k+1][1] if k+1<len(W) else ta+.5
        if PROF.match(re.sub(r"[^\w']",'',t)): mut.append((ta-.04,min(nx,ta+.45)))
    x=pcm(['-ss',f'{at:.3f}','-t',f'{dur+.05:.3f}','-i',SRC(ac)]); n=int(round(dur*SR)); x=np.pad(x[:n],((0,max(0,n-len(x))),(0,0)))
    L,_=lufs(np.tile(x,(max(1,int(np.ceil(.6/dur))),1))); L=-18 if L<-60 else L
    g=float(np.clip(.75*(-16-L),-8,15)) if W else float(np.clip(.4*(-16-L),-6,5)); g=s.get('gain',g); x=x*db(g)
    x=limit(x,.8,50)
    for p,q in mut: x[max(0,int((p-at)*SR)):max(0,int((q-at)*SR))]=0
    f=int(.012*SR); x[:f]*=np.linspace(0,1,f)[:,None]; x[-f:]*=np.linspace(1,0,f)[:,None]
    V.append(x); starts.append((tp,at,dur)); tp+=dur
V=np.concatenate(V); T_=len(V); t_=np.arange(T_)/SR
def T(v): return v if not isinstance(v,list) else starts[v[0]][0]+v[1]-starts[v[0]][1]
if cfg.get('lev',0):   # leise Saetze angleichen: jede Untertitel-Phrase hoechstens 5 dB leiser als die lauteste, max. +lev dB
    P_=[]
    for (tp0,at,dur),s_ in zip(starts,cfg['segs']):
        W=[float(x.rsplit('@',1)[1])-at+tp0 for x in s_.get('w','').split() if '@' in x] if not s_.get('aud') else []
        W=[w for w in W if tp0-.05<=w<tp0+dur]; g=[]
        for w in W:
            if g and w-g[-1][1]<.45: g[-1][1]=w
            else: g.append([w,w])
        for i,(a_,b_) in enumerate(g):
            e_=min(b_+.42,g[i+1][0]-.03 if i+1<len(g) else tp0+dur,tp0+dur); a_=max(tp0,a_-.06); y=V[int(a_*SR):int(e_*SR)]; y=y[np.abs(y).max(1)>0] if len(y) else y
            if len(y)>.08*SR: P_.append([a_,e_,20*np.log10(np.sqrt((y**2).mean())+1e-9)])
    if P_:
        ref=max(p[2] for p in P_ if p[1]-p[0]>.5) if any(p[1]-p[0]>.5 for p in P_) else max(p[2] for p in P_)
        g=np.zeros(T_)
        for a_,e_,l_ in P_:
            v=min(cfg['lev'],ref-5-l_)
            if v>.8 and l_>ref-21: g[int(a_*SR):int(e_*SR)]=v; print(f'   lauter {a_:.1f}-{e_:.1f}s +{v:.1f} dB')
        k=int(.05*SR); V*=db(np.convolve(g,np.ones(k)/k,'same'))[:,None]; V=limit(V,.8,50)
for a,b,v in cfg.get('vvol',[]): g=np.zeros(T_); g[(t_>=T(a))&(t_<T(b))]=v; k=int(.03*SR); V*=db(np.convolve(g,np.ones(k)/k,'same'))[:,None]
if cfg.get('vvol'): V=limit(V,.8,50)
V*=db(-16-lufs(V)[0]); mix=V.copy()
for x in ([] if cfg.get('noswish') else [dict(n='swish',at=0.0,db=-9)])+cfg.get('sfx',[]):
    y=pcm(['-i',f"/home/claude/r5/sfx/{x['n']}.wav"])*db(x.get('db',-3))
    if x.get('len'): k=int(x['len']*SR); y=y[:k]; f=min(k,int(.15*SR)); y[-f:]*=np.linspace(1,0,f)[:,None]
    i=int(max(0,T(x['at']))*SR); y=y[:max(0,T_-i)]; mix[i:i+len(y)]+=y
if cfg.get('music'):
    M='/home/claude/clips/music/'+cfg['music']+'.wav'; ss=float(cfg.get('music_ss',0))
    if cfg.get('mdrop'): ss=cfg['mdrop'][0]-T(cfg['mdrop'][1])
    lm=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',M],capture_output=True,text=True).stdout); ss%=lm
    m=pcm(['-stream_loop','-1','-ss',f'{ss:.3f}','-t',f'{T_/SR+.1:.3f}','-i',M])[:T_]; m=np.pad(m,((0,T_-len(m)),(0,0))); m*=db(-16-cfg.get('music_under',6)-lufs(m)[0])
    e=np.abs(V).max(1); w=int(.03*SR); e=np.sqrt(np.convolve(e**2,np.ones(w)/w,'same'))[::480]; on=(e>db(-31)).astype(float)
    h=20; on=np.array([on[max(0,i-h):i+5].max() for i in range(len(on))]); k=np.hanning(25); on=np.convolve(on,k/k.sum(),'same')   # 10-ms-Raster, haelt 200 ms, weiche Kanten
    G=np.interp(t_,np.arange(len(on))*480/SR,db(-cfg.get('duck',3.5)*on))
    if cfg.get('mlow'):
        lo=m.copy()
        for _ in range(3): lo=Pedalboard([LowpassFilter(420)])(lo.T.astype(np.float32),SR).T
        mk=np.zeros(T_)
        for a,b in cfg['mlow']: mk[(t_>=T(a))&(t_<T(b))]=1
        k=int(.03*SR); mk=np.convolve(mk,np.ones(k)/k,'same')[:,None]; m=m*(1-mk)+lo*mk*1.25
    for a,d in cfg.get('mcut',[]):
        a=T(a); g=np.ones(T_); g[(t_>=a)&(t_<a+d)]=0; k=int(.02*SR); G*=np.convolve(np.pad(g,(k,k),mode='edge'),np.ones(k)/k,'same')[k:-k]
    for a,b,v in cfg.get('mvol',[]): g=np.zeros(T_); g[(t_>=T(a))&(t_<T(b))]=v; k=int(.08*SR); G*=db(np.convolve(g,np.ones(k)/k,'same'))
    f=int(.06*SR); m[:f]*=np.linspace(0,1,f)[:,None]; m*=G[:,None]; mix+=m
    if os.environ.get('MIXDBG'):
        q,z=map(float,os.environ['MIXDBG'].split(',')); L_=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6)
        for u in np.arange(q,z,.2): i,j=int(u*SR),int((u+.2)*SR); print(f'  {u:5.1f}s Stimme {L_(V[i:j]):6.1f}  Musik {L_(m[i:j]):6.1f}  Effekte {L_(mix[i:j]-m[i:j]-V[i:j]):6.1f}')
f=int(.04*SR); mix[-f:]*=np.linspace(1,0,f)[:,None]
g=0.
for _ in range(4):
    y=limit(mix*db(g),.84,70); L,P=lufs(y)
    if abs(L+14)<.15: break
    g+=-14-L
y=np.clip(y,-.89,.89)
src=f"{ROOT}/out/{N}.mp4"; out=sys.argv[2] if len(sys.argv)>2 else src; tmp=out+'.mix.mp4'
r=subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-f','f32le','-ar',str(SR),'-ac','2','-i','-','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',tmp],input=y.astype(np.float32).tobytes())
if r.returncode: sys.exit('FEHLER')
os.rename(tmp,out); print(N,round(T_/SR,2),'s','LUFS',L,'peak',P,'music',cfg.get('music'),'ss',round(ss,2) if cfg.get('music') else '')
