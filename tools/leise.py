# leise.py K... : misst jede Untertitel-Phrase im Original und meldet, was viel leiser ist als die lauteste Phrase im Clip-Abschnitt
import json,subprocess,sys,os,numpy as np
def cfgpath(k):
    for d in ('/home/claude/clips/w28','/home/claude/clips/w27','/home/claude/clips/w26','/home/claude/clips/w25'):
        if os.path.exists(f'{d}/cfg/{k}.json'): return d
for k in sys.argv[1:]:
    d=cfgpath(k)
    if not d: print('==',k,'kein cfg'); continue
    c=json.load(open(f'{d}/cfg/{k}.json')); print('==',k,d[-3:])
    off=0
    for i,s in enumerate(c['segs']):
        dur=s['t1']-s['t0']
        src=f"{d}/src/{s['clip']}.mp4"
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s['t0']),'-t',str(dur+.1),'-i',src,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
        if not s.get('w') or not len(x): off+=dur; continue
        W=[(w.rsplit('@',1)[0],float(w.rsplit('@',1)[1])) for w in s['w'].split() if '@' in w]; G=[]
        for w,t in W:
            if G and t-G[-1][2]<.45: G[-1][1].append(w); G[-1][2]=t
            else: G.append([t,[w],t])
        out=[]
        for a,ws,b in G:
            y=x[max(0,int((a-s['t0'])*16000)):max(1,int((min(b+.35,s['t1'])-s['t0'])*16000))]
            if len(y)<200: continue
            out.append((20*np.log10(np.sqrt((y**2).mean())+1e-6)+s.get('gain',0),' '.join(ws),a-s['t0']+off,b-a+.35))
        if out:
            m=max(o[0] for o in out)
            print(i,' | '.join(f"{o[0]-m:+.0f} {o[1][:44]} @{o[2]:.1f}" for o in out))
        off+=dur
