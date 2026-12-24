#!/usr/bin/env python3
"""E2: DOOM Slayers erster Tag in Siege. Teaser (Portal) -> Aufgabenliste -> stirbt. 60 fps, 1080x1920, kein Zoom."""
import subprocess,numpy as np,cv2,re,sys
from PIL import ImageFont,Image,ImageDraw
from fontTools.ttLib import TTFont
W,H=1080,1920; A='/home/claude/clips/w28/src/'
def grade(b,c=1.05,s=1.14,g=2):
    h=cv2.cvtColor(b,cv2.COLOR_BGR2HSV); h[:,:,1]=cv2.multiply(h[:,:,1],s); b=cv2.cvtColor(h,cv2.COLOR_HSV2BGR); return cv2.convertScaleAbs(b,alpha=c,beta=g-128*(c-1)*.6)
def tz(t,d,cx,fps=60):
    x0=min(1920-608,max(0,cx-304)); r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-t',f'{d+.1:.3f}','-i',A+'TZ.mp4','-vf',f'fps=30,crop=608:1080:{x0}:0,format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
    F=np.frombuffer(r,np.uint8).reshape(-1,1080,608,3); o=[]
    for f in F[:int(round(d*30))]:
        b=cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4); g=cv2.GaussianBlur(b,(0,0),1.4); b=cv2.addWeighted(b,1.3,g,-.3,0); o.append(b)
    return o
def sr(i):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'sr_{i}.mp4','-vf','format=bgr24','-f','rawvideo','-'],capture_output=True).stdout; return list(np.frombuffer(r,np.uint8).reshape(-1,H,W,3))
def blut(b):  # rote Spritzer entsaettigen (nur Todesbild)
    h=cv2.cvtColor(b,cv2.COLOR_BGR2HSV); m=((h[:,:,0]<12)|(h[:,:,0]>164))&(h[:,:,1]>45); k=cv2.GaussianBlur(m.astype(np.float32),(0,0),3)[:,:,None]
    g=cv2.cvtColor(cv2.cvtColor(b,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); return (b*(1-k*.82)+g*k*.82).astype(np.uint8)
# Teile: (Quelle, Dauer)
P=[('t',(.62,1.2,960)),('t',(2.5,1.0,1000)),('t',(5.93,.85,700)),('s',0),('s',1),('s',2),('s',3),('s',4)]
starts=[];n=0
o='out/bild.mp4'; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
for m,a in P:
    F=tz(*a) if m=='t' else sr(a); starts.append(n/30)
    for f in F: p.stdin.write((grade(f,1.06,1.12,2) if m=='t' else blut(grade(f)) if a==4 else grade(f)).tobytes()); n+=1
p.stdin.close(); p.wait(); starts.append(n/30); print('Schnitte',[round(x,2) for x in starts])
import json; json.dump(starts,open('out/starts.json','w'))
