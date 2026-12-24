# zweit.py K... : Untertitel gegen zwei Spracherkennungen (Parakeet + Whisper) am Originalton; meldet nur Stellen, wo BEIDE etwas anderes hoeren
import sys,json,re,difflib,subprocess,os,numpy as np
A=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,'/home/claude/asr'); import pk,wt
E={"i'm":"im","gonna":"going to"}
n=lambda t:re.sub(r"[^a-z0-9]",'',t.lower().replace('*','u'))
def root(k):
    for d in ('/home/claude/clips/w28','/home/claude/clips/w27'):
        if os.path.exists(f'{d}/cfg/{k}.json'): return d
def cmpw(C,H):
    sm=difflib.SequenceMatcher(None,C,H,autojunk=False); bad={}
    for t,a0,a1,b0,b1 in sm.get_opcodes():
        if t in('replace','delete'):
            for i in range(a0,a1): bad[i]=' '.join(H[max(0,b0-1):b1+1])
    return bad
for k in A:
    r=root(k); c=json.load(open(f'{r}/cfg/{k}.json')); X=[];C=[];T=[];tp=0
    for s in c['segs']:
        d=s['t1']-s['t0']; X.append(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s['t0']),'-t',str(d),'-i',f"{r}/src/{s['clip']}.mp4",'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16))
        for x in s.get('w','').split():
            if '@' in x:
                a,b=x.rsplit('@',1)
                for z in a.split('_'):
                    if n(z): C.append(n(z)); T.append((tp+float(b)-s['t0'],z))
        tp+=len(X[-1])/16000
    f=f'/tmp/v/{k}.wav'; subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar','16000','-ac','1','-i','-',f],input=np.concatenate(X).tobytes())
    h1=[n(w[0]) for w in pk.words(f,0,tp)]; t2=wt.text(f,0,min(tp,29.5)); h2=[n(w) for w in t2.replace('-',' ').split()]
    b1,b2=cmpw(C,h1),cmpw(C,[w for w in h2 if w]); both=sorted(set(b1)&set(b2)); g=[]
    for i in both:
        if g and i-g[-1][-1]<=1: g[-1].append(i)
        else: g.append([i])
    print(f'== {k}: {len(C)} Woerter, beide anders: {len(both)}',flush=True)
    for x in g: print(f"   {T[x[0]][0]:.1f}s  UNTERTITEL: {' '.join(T[i][1] for i in x)}   | 1: {b1[x[0]]}   | 2: {b2[x[0]]}",flush=True)
    os.remove(f)
