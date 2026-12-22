import sys, subprocess, os, re, json
from pocketsphinx import Decoder
import pocketsphinx
MD=os.path.dirname(pocketsphinx.__file__)+'/model/en-us'
DICT={}
for l in open(MD+'/cmudict-en-us.dict'):
    w=l.split()[0].split('(')[0]; DICT[w]=1
def align(src, t0, t1, text):
    raw='/tmp/fa_%d.raw'%os.getpid()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(t0),'-t',str(t1-t0),'-i',src,'-ac','1','-ar','16000','-af','highpass=f=120,lowpass=f=6000,dynaudnorm','-f','s16le',raw],check=True)
    toks=text.replace("-"," ").split()
    norm=[re.sub(r"[^a-z0-9']","",t.lower().replace('’',"'")) for t in toks]
    keep=[(t,n) for t,n in zip(toks,norm) if n in DICT]
    d=Decoder(samprate=16000, hmm=MD+'/en-us', dict=MD+'/cmudict-en-us.dict')
    d.set_align_text(' '.join(n for _,n in keep))
    d.start_utt(); d.process_raw(open(raw,'rb').read(), full_utt=True); d.end_utt()
    segs=[s for s in d.seg() if not s.word.startswith('<') and not s.word.startswith('[') and s.word!='sil']
    out=[]; i=0
    for s in segs:
        w=s.word.split('(')[0]
        while i<len(keep) and keep[i][1]!=w: i+=1
        if i<len(keep):
            out.append((keep[i][0], t0+s.start_frame/100, t0+(s.end_frame+1)/100)); i+=1
    # interpolate dropped tokens
    res=[]; j=0
    times={id(k):None for k in keep}
    m=dict()
    ki=0
    for idx,(t,n) in enumerate(zip(toks,norm)):
        res.append([t,None,None])
    oi=0
    for idx,(t,n) in enumerate(zip(toks,norm)):
        if n in DICT and oi<len(out) and out[oi][0]==t:
            res[idx][1],res[idx][2]=out[oi][1],out[oi][2]; oi+=1
    # fill gaps
    for idx in range(len(res)):
        if res[idx][1] is None:
            prev=next((res[k][2] for k in range(idx-1,-1,-1) if res[k][2] is not None),t0)
            nxt=next((res[k][1] for k in range(idx+1,len(res)) if res[k][1] is not None),t1)
            res[idx][1]=prev; res[idx][2]=max(prev+0.08,min(nxt,prev+0.3))
    return res
if __name__=='__main__':
    r=align(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4])
    print(' '.join(f"{w}@{a:.2f}" for w,a,b in r))

def _try(src,a,b,text):
    try: return align(src,a,b,text)
    except Exception: return None
def chunk_align(src, t0, t1, text):
    """Forced-align sentence chunks sequentially; returns [(word,start,end)] or None if most chunks fail."""
    import re as _re
    whole=_try(src,t0,t1,text)
    if whole: return [tuple(x) for x in whole]
    chunks=[c.strip() for c in _re.split(r'(?<=[.?!,])\s+', text) if c.strip()]
    out=[]; cur=t0; fails=0
    for ci,c in enumerate(chunks):
        n=len(c.split()); best=None
        for est in (0.32*n+0.9, 0.42*n+1.4, t1-cur):
            b=min(t1, cur+est)
            if b-cur<0.3: break
            r=_try(src,cur,b,c)
            if r: best=r; break
        if best is None:
            fails+=1; dur=min(t1-cur, 0.3*n+0.3); per=dur/max(n,1)
            best=[[w,cur+i*per,cur+(i+1)*per] for i,w in enumerate(c.split())]
        out+=[tuple(x) for x in best]; cur=min(t1,best[-1][2])
    if fails>len(chunks)/2: return None
    return out
