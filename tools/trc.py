import sys,glob,os
sys.path.insert(0,'/home/claude/asr'); import pk,subprocess
o=open('c_tr.txt','a'); done=open('c_tr.txt').read()
for l in open('want.txt'):
    n=l.split('/clip/')[1].split('-')[0].strip(); f=f'c/{n}.mp4'
    if n+' ' in done or not os.path.exists(f): continue
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    w=pk.words(f,0,d); t='';last=0
    for x in w:
        if x[1]-last>1.5: t+=f' [{x[1]:.0f}] '
        t+=x[0]+' '; last=x[1]
    o.write(f"## {n} | {l.split('| http')[0].strip()}\n{t}\n"); o.flush()
