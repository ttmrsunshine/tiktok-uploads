# Welcher Text passt akustisch besser? python3 score.py datei von bis "text a" "text b" ...   (CTC-Viterbi ueber alle Zerlegungen)
import sys,subprocess,numpy as np,onnxruntime as ort,re
D='/home/claude/asr/sherpa-onnx-nemo-parakeet_tdt_ctc_110m-en-36000-int8/'
S=ort.InferenceSession(D+'model.int8.onnx',providers=['CPUExecutionProvider']); META=S.get_modelmeta().custom_metadata_map
TOK={}
for l in open(D+'tokens.txt',encoding='utf8'):
    a=l.rstrip('\n').rsplit(' ',1); TOK[a[0]]=int(a[1])
BL=TOK.get('<blk>',max(TOK.values()))
def mel(sr=16000,nf=512,nm=80):
    f2m=lambda f:np.where(f<1000,f/(200/3),15+np.log(np.maximum(f,1e-9)/1000)/(np.log(6.4)/27)); m2f=lambda m:np.where(m<15,m*200/3,1000*np.exp((m-15)*np.log(6.4)/27))
    p=m2f(np.linspace(0,f2m(np.array(sr/2.)),nm+2)); fr=np.linspace(0,sr/2,nf//2+1); W=np.zeros((nm,nf//2+1))
    for i in range(nm):
        a,b,c=p[i:i+3]; W[i]=np.maximum(0,np.minimum((fr-a)/(b-a),(c-fr)/(c-b)))*2/(c-a)
    return W
MEL=mel()
def feats(x):
    x=np.append(x[:1],x[1:]-.97*x[:-1]); w=np.hanning(401)[:400]; w=np.pad(w,(56,56)); x=np.pad(x,256,mode='reflect'); n=1+(len(x)-512)//160
    F=np.stack([x[i*160:i*160+512]*w for i in range(n)]); P=np.abs(np.fft.rfft(F,512))**2; L=np.log(P@MEL.T+2**-24); L=(L-L.mean(0))/(L.std(0,ddof=1)+1e-5); return L.astype(np.float32)
def post(f,a,b):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    L=feats(x); i=S.get_inputs(); o=S.run(None,{i[0].name:L.T[None],i[1].name:np.array([len(L)],np.int64)})[0][0]
    return o-np.log(np.exp(o).sum(1,keepdims=True))
def score(P,txt):
    t='▁'+re.sub(r'\s+','▁',txt.strip().lower()); N=len(t); A=[(i,j,TOK[t[i:j]]) for i in range(N) for j in range(i+1,min(N,i+16)+1) if t[i:j] in TOK]
    INF=-1e9; Bk=np.full(N+1,INF); Bk[0]=0; s=np.full(len(A),INF); into=[[k for k,a in enumerate(A) if a[1]==p] for p in range(N+1)]
    for r in P:
        best=np.array([max([Bk[p]]+[s[k] for k in into[p]]) for p in range(N+1)]); ns=np.full(len(A),INF)
        for k,(i,j,id_) in enumerate(A):
            pre=max([Bk[i]]+[s[q] for q in into[i] if A[q][2]!=id_]); ns[k]=r[id_]+max(s[k],pre)
        nb=np.array([r[BL]+max([Bk[p]]+[s[k] for k in into[p]]) for p in range(N+1)]); Bk,s=nb,ns
    return max([Bk[N]]+[s[k] for k in into[N]])
def align(P,txt,t0,hop=None):   # Wortanfaenge per Viterbi-Rueckverfolgung
    t='▁'+re.sub(r'\s+','▁',txt.strip().lower()); N=len(t); A=[(i,j,TOK[t[i:j]]) for i in range(N) for j in range(i+1,min(N,i+16)+1) if t[i:j] in TOK]
    into=[[k for k,a in enumerate(A) if a[1]==p] for p in range(N+1)]; INF=-1e9; n=len(A); D_=np.full(n+N+1,INF); D_[n]=0; BT=[]
    for r in P:
        nd=np.full(n+N+1,INF); bt=np.zeros(n+N+1,int)
        for k,(i,j,id_) in enumerate(A):
            c=[k,n+i]+[q for q in into[i] if A[q][2]!=id_]; b=max(c,key=lambda q:D_[q]); nd[k]=D_[b]+r[id_]; bt[k]=b
        for p in range(N+1):
            c=[n+p]+into[p]; b=max(c,key=lambda q:D_[q]); nd[n+p]=D_[b]+r[BL]; bt[n+p]=b
        D_=nd; BT.append(bt)
    e=max([n+N]+into[N],key=lambda q:D_[q]); path=[e]
    for bt in BT[::-1]: path.append(bt[path[-1]])
    path=path[::-1][1:]; hop=hop or .08; out=[]; last=None
    for f,s in enumerate(path):
        if s<n and s!=last and t[A[s][0]]=='▁': out.append((t[A[s][0]+1:].split('▁')[0],round(t0+f*hop,2)))
        last=s
    return out
def greedy(P):
    inv={v:k for k,v in TOK.items()}; o=[];l=None
    for k in P.argmax(1):
        if k!=l and k!=BL: o.append(inv[k])
        l=k
    return ''.join(o).replace('▁',' ').strip()
if __name__=='__main__':
    f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); P=post(f,a,b); print('gehoert:',greedy(P),f'({(b-a)/len(P)*1000:.0f} ms/Bild)'); R=sorted(((score(P,t),t) for t in sys.argv[4:]),reverse=True)
    for v,t in R: print(f'{v-R[0][0]:+7.1f}  {t}')
    print(' '.join(f'{w}@{t}' for w,t in align(P,R[0][1],a,(b-a)/len(P))))
