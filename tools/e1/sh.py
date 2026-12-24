import subprocess,sys
o=sys.argv[1]; out=sys.argv[2]; T=[float(x) for x in sys.argv[3].split(',')]; fs=[]
for i,t in enumerate(T):
    f=f'/tmp/k{i}.png'; subprocess.run(['ffmpeg','-y','-v','error','-ss',str(t),'-i',o,'-frames:v','1','-vf','scale=270:-1',f]); fs.append(f)
n=len(T); c=7
subprocess.run(['ffmpeg','-y','-v','error']+sum([['-i',f] for f in fs],[])+['-filter_complex',''.join(f'[{i}]' for i in range(n))+f'xstack=inputs={n}:layout='+'|'.join(f'{(i%c)*270}_{(i//c)*480}' for i in range(n)),'-frames:v','1','-q:v','3',out])
