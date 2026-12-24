# maske.py K... : Welche Untertitel-Woerter versteht die Spracherkennung in der reinen Stimme, aber NICHT mehr in der fertigen Mischung? (= Musik/Effekt verdeckt sie)
import sys,json,re,difflib,subprocess,os
sys.path.insert(0,'/home/claude/asr'); A=sys.argv[1:]; sys.argv=['x']
import pk
n=lambda t:re.sub(r"[^a-z0-9']",'',t.lower())
def root(k):
    for d in ('/home/claude/clips/w28','/home/claude/clips/w27'):
        if os.path.exists(f'{d}/cfg/{k}.json'): return d
def hits(C,f,d):
    H=[(n(w[0]),w[1]) for w in pk.words(f,0,d)]; sm=difflib.SequenceMatcher(None,[a for a,_ in C],[a for a,_ in H],autojunk=False); s=set()
    for m in sm.get_matching_blocks():
        for i in range(m.size):
            if abs(H[m.b+i][1]-C[m.a+i][1])<.6: s.add(m.a+i)
    return s,H
os.makedirs('/tmp/v',exist_ok=True)
for k in A:
    r=root(k); c=json.load(open(f'{r}/cfg/{k}.json')); f=f'{r}/out/{k}.mp4'
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    C=[];tp=0
    for s in c['segs']:
        for x in s.get('w','').split():
            if '@' in x: a,b=x.rsplit('@',1); C.append((n(a),tp+float(b)-s['t0'],a))
        tp+=round((s['t1']-s['t0'])*60)/60
    C2=[(a,b) for a,b,_ in C]; v=dict(c); v.pop('music',None); v['sfx']=[]; v['noswish']=True; json.dump(v,open(f'/tmp/v/{k}.json','w'))
    subprocess.run(['python3','/home/claude/r5/mix9.py',f'/tmp/v/{k}.json',f'/tmp/v/{k}.mp4'],capture_output=True)
    a,_=hits(C2,f'/tmp/v/{k}.mp4',d); b,H=hits(C2,f,d); os.remove(f'/tmp/v/{k}.mp4')
    lost=sorted(a-b); g=[]
    for i in lost:
        if g and i-g[-1][-1]<=2: g[-1].append(i)
        else: g.append([i])
    print(f"== {k}: Woerter {len(C)}, reine Stimme {len(a)}, fertig {len(b)}, durch Mischung verloren {len(lost)}")
    for x in g: print('   ',f"{C[x[0]][1]:.1f}s",' '.join(C[i][2] for i in range(x[0],x[-1]+1)),'  -> gehoert:',' '.join(w for w,t in H if C[x[0]][1]-.3<=t<=C[x[-1]][1]+.3)[:80])
