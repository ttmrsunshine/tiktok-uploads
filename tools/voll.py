# voll.py VOD [von bis] -> r_VOD.md : ganzer Stream: Lautstaerke, Lachen/Schreien (CED), Schnell-Transkript, dann genaue Transkripte der besten Stellen + Themen-Treffer
import sys,os,re,json,time,subprocess,csv,numpy as np
sys.path.insert(0,'/home/claude/asr'); os.chdir('/home/claude/tw')
import sherpa_onnx
v=sys.argv[1]; T0=time.time(); A='/home/claude/asr/'; src=f'c_{v}.mp4'; log=lambda *a:print(f'[{time.time()-T0:5.0f}s]',*a,flush=True)
if not os.path.exists(src):
    r=subprocess.run(['yt-dlp','-q','--no-warnings','-N','8','-f','Audio_Only','-o',src+'.tmp',f'https://www.twitch.tv/videos/{v}'],capture_output=True,text=True)
    if r.returncode: sys.exit('LADEFEHLER '+r.stderr[-300:])
    os.rename(src+'.tmp',src)
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout); von=float(sys.argv[2]) if len(sys.argv)>2 else 0; bis=min(dur,float(sys.argv[3])) if len(sys.argv)>3 else dur
log('Ton da',round(dur),'s',round(os.path.getsize(src)/1e6),'MB')
def pcm(a,d):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{a:.2f}','-t',f'{d:.2f}','-i',src,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32)
S=f's_{v}.json'; st=json.load(open(S)) if os.path.exists(S) else dict(pos=von,E=[],G=[],L=[])   # Zwischenstand: Abbruch macht nichts
if st['pos']<bis:
    d=A+'sherpa-onnx-nemo-parakeet_tdt_ctc_110m-en-36000-int8/'; asr=sherpa_onnx.OfflineRecognizer.from_nemo_ctc(model=d+'model.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
    c=A+'sherpa-onnx-ced-small-audio-tagging-2024-04-19/'; tag=sherpa_onnx.AudioTagging(sherpa_onnx.AudioTaggingConfig(model=sherpa_onnx.AudioTaggingModelConfig(ced=c+'model.int8.onnx',num_threads=2),labels=c+'class_labels_indices.csv',top_k=25))
    LA=('Laughter','Giggle','Snicker','Belly laugh','Chuckle, chortle'); SC=('Shout','Bellow','Yell','Whoop','Screaming')
    while st['pos']<bis:
        p=st['pos']; x=pcm(p,min(600,bis-p)); 
        if len(x)<8000: break
        m=len(x)//8000; st['E']+=[round(float(e),2) for e in 20*np.log10(np.sqrt((x[:m*8000].reshape(m,8000)**2).mean(1))+1e-6)]
        for i in range(0,len(x)-80000,80000):   # 10-s-Fenster, halb ueberlappt waere doppelt so teuer
            if i%160000: continue
            y=x[i:i+160000]; s=tag.create_stream(); s.accept_waveform(16000,y); ev=tag.compute(s); la=max([e.prob for e in ev if e.name in LA] or [0]); sc=max([e.prob for e in ev if e.name in SC] or [0]); st['G'].append([round(p+i/16000),round(la,3),round(sc,3)])
        for i in range(0,len(x),320000):
            y=x[i:i+320000]; r=float(np.sqrt((y**2).mean())) if len(y)>4000 else 0
            if r<.002: continue
            s=asr.create_stream(); s.accept_waveform(16000,y*min(8,.1/r)); asr.decode_stream(s); a=s.result; line='';ls=None;last=0
            for tok,ts in zip(a.tokens,a.timestamps):
                if ls is not None and ts-last>1.2: st['L'].append([round(p+i/16000+ls),line.strip()]); line='';ls=None
                if ls is None: ls=ts
                line+=tok; last=ts
            if line: st['L'].append([round(p+i/16000+ls),line.strip()])
        st['pos']=p+len(x)/16000 if len(x)>=16000*599 else bis; json.dump(st,open(S,'w')); log('gehoert bis',round(st['pos']),'/',round(bis))
    del asr,tag
open(f'f_{v}.txt','w').write(''.join(f'{a}\t{b}\n' for a,b in st['L']))
E=np.array(st['E']); k=601; from numpy.lib.stride_tricks import sliding_window_view as sw
P=np.pad(E,(k//2,k//2),mode='edge'); med=np.concatenate([np.median(sw(P,k)[i:i+2000],1) for i in range(0,len(E),2000)]); D=np.convolve(E-med,np.ones(3)/3,'same'); D[E<-38]=0
W=[]
for t,la,sc in st['G']:
    i=int((t-von)*2); dl=float(max(D[i:i+20].max(),0)) if i<len(D) and len(D[i:i+20]) else 0; W.append([t,la,sc,dl,min(1.6,14*la)+min(1.2,14*sc)+min(dl,24)/14])
N=int(os.environ.get('N','45')); W.sort(key=lambda w:-w[4]); top=[]
for w in W:
    if all(abs(w[0]-u[0])>=45 for u in top): top.append(w)
    if len(top)>=N: break
TH=[(z[0],re.compile(z[2:].strip(),re.I)) for z in open('themen.txt') if z[:2] in('A ','B ')]
hit={}
for a,b in st['L']:
    for art,rx in TH:
        if art=='A' and rx.search(b) and all(abs(a-h)>30 for h in hit): hit[a]=b
import pk
o=open(f'r_{v}.md','w'); done=[]
def genau(t,a=-16,d=30):
    x=pcm(max(0,t+a),d); 
    if len(x)<16000: return ''
    s=pk.rec.create_stream(); s.accept_waveform(16000,x*min(8,.1/(np.sqrt((x**2).mean())+1e-6))); pk.rec.decode_stream(s); return s.result.text.strip()
# Ton danach loeschen: rm c_VOD.mp4
items=[(w[0]+5,'Lachen %.0f Schrei %.0f +%.0fdB'%(w[1]*100,w[2]*100,w[3]),w[4]) for w in top]+[(h,'THEMA',9) for h in sorted(hit)[:60] if all(abs(h-w[0]-5)>20 for w in top)]
for t,m,_ in sorted(items):
    x=genau(t); b=' '.join(sorted({r.group(0).lower() for art,rx in TH for r in rx.finditer(x)})); o.write(f"{t:.0f} [{m}]{' {'+b+'}' if b else ''} {x}\n"); o.flush()
o.write('ENDE\n'); o.close(); log('FERTIG',len(items),'Stellen -> r_%s.md'%v)
