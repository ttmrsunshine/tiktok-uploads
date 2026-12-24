import sys; sys.path.insert(0,'/home/claude/asr'); import pk,json
f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); w=[]; t=a
while t<b:
    e=min(b,t+24); q=pk.words(f,t,e) 
    q=[x for x in q if x[1]<(t+22 if e<b else 1e9)]; w+=[x for x in q if not w or x[1]>w[-1][1]+.02]; t+=22
import os
json.dump(w,open(os.path.splitext(f)[0]+'.words.json','w'))   # nie die Quelle selbst ueberschreiben
o='';l=-9
for x in w:
    if x[1]-l>1.1: o+=f'\n[{x[1]:.1f}] '
    o+=f'{x[0]} '; l=x[1]
print(o)
