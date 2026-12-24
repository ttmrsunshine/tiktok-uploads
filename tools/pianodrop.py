# pianodrop.py ziel.wav <ruhig> <ss> <hart> <einsatz_s> <zeitpunkt_drop> <gesamt> [stille .25]  : ruhiger Track bis kurz vor den Drop, Stille, dann harter Track genau auf dem Schlag
import sys,subprocess,re,numpy as np
z,a,ass,b,bss,td,tot=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4],float(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7]); st=float(sys.argv[8]) if len(sys.argv)>8 else .25
SR=48000; M='/home/claude/clips/music/'
def pcm(f,s,d): r=subprocess.run(['ffmpeg','-v','error','-ss',f'{s:.3f}','-t',f'{d:.3f}','-i',M+f+'.wav','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
def lufs(x):
    x=np.tile(x,(max(1,int(np.ceil(3*SR/len(x)))),1)); r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
p=pcm(a,ass,td-st); q=pcm(b,bss,tot-td+.6); p*=10**((-16-lufs(p))/20); q*=10**((-17-lufs(q))/20)
f=int(.09*SR); p[-f:]*=np.linspace(1,0,f)[:,None]; q[:96]*=np.linspace(0,1,96)[:,None]
x=np.zeros((int((tot+.5)*SR),2),np.float32); x[:len(p)]+=p; i=int(td*SR); n=min(len(q),len(x)-i); x[i:i+n]+=q[:n]
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-',z],input=x.tobytes()); print(z,round(len(x)/SR,2),'peak',round(float(np.abs(x).max()),2))
