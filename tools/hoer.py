# hoer.py P2 ... : Spracherkennung der fertigen Datei gegen die Untertitel, plus Pegel Musik/Stimme
import sys,json,re,difflib,subprocess
sys.path.insert(0,'/home/claude/asr')
sys.argv_=sys.argv[1:]; sys.argv=['x']
import pk
n=lambda t:re.sub(r"[^a-z0-9']",'',t.lower())
for k in sys.argv_:
    f=f'/home/claude/clips/w28/out/{k}.mp4'; c=json.load(open(f'/home/claude/clips/w28/cfg/{k}.json'))
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    H=[(n(w[0]),w[1]) for w in pk.words(f,0,d)]; C=[];tp=0
    for s in c['segs']:
        for x in s.get('w','').split():
            a,b=x.rsplit('@',1); C.append((n(a),tp+float(b)-s['t0']))
        tp+=round((s['t1']-s['t0'])*60)/60
    sm=difflib.SequenceMatcher(None,[a for a,_ in C],[a for a,_ in H],autojunk=False); ok=sum(m.size for m in sm.get_matching_blocks())
    off=[H[m.b+i][1]-C[m.a+i][1] for m in sm.get_matching_blocks() for i in range(m.size)]; off.sort()
    print(f"== {k} {d:.1f}s  Treffer {ok}/{len(C)}  Versatz median {off[len(off)//2] if off else 0:+.2f}s  max {max(map(abs,off)) if off else 0:.2f}")
    for t,a0,a1,b0,b1 in sm.get_opcodes():
        if t!='equal': print(f"   {t:8} Untertitel: {' '.join(w for w,_ in C[a0:a1])!r:40} gehoert: {' '.join(w for w,_ in H[b0:b1])!r}")
