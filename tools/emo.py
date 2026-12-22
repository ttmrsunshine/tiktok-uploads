from PIL import Image, ImageDraw, ImageFont, ImageFilter
import cairosvg, io, os, re
F='/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf'
if not os.path.exists(F): F='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
D='/home/claude/r5/package/'
EM=re.compile('([\U0001F300-\U0001FAFF\u2600-\u27BF\u2764]\uFE0F?)')
def eimg(ch,sz):
    c='-'.join('%x'%ord(x) for x in ch if x!='\uFE0F')
    return Image.open(io.BytesIO(cairosvg.svg2png(url=f'{D}{c}.svg',output_width=sz,output_height=sz))).convert('RGBA')
def text_png(txt,path,fs=58,maxw=940,badge=None):
    f=ImageFont.truetype(F,fs); lines=txt if isinstance(txt,list) else txt.split('\n')
    lh=int(fs*1.22); P=30; rows=[]
    for l in lines:
        parts=[p for p in EM.split(l) if p]; w=sum((fs*1.1 if EM.fullmatch(p) else f.getlength(p)) for p in parts); rows.append((parts,w))
    WW=int(max(w for _,w in rows))+2*P; HH=lh*len(rows)+2*P
    im=Image.new('RGBA',(WW,HH),(0,0,0,0)); sh=Image.new('RGBA',(WW,HH),(0,0,0,0)); d=ImageDraw.Draw(im); ds=ImageDraw.Draw(sh)
    for i,(parts,w) in enumerate(rows):
        x=(WW-w)/2; y=P+i*lh
        for p in parts:
            if EM.fullmatch(p): im.alpha_composite(eimg(p,int(fs*1.05)),(int(x),int(y+fs*0.10))); x+=fs*1.1
            else:
                ds.text((x,y+3),p,font=f,fill=(0,0,0,150),stroke_width=5,stroke_fill=(0,0,0,150))
                d.text((x,y),p,font=f,fill='white',stroke_width=3,stroke_fill=(0,0,0,255)); x+=f.getlength(p)
    sh=sh.filter(ImageFilter.GaussianBlur(4)); sh.alpha_composite(im); sh.save(path)
def chat_card(user,msg,path,ucol=(255,230,40),w=860,fs=50):
    f1=ImageFont.truetype(F.replace('SemiBold','Bold'),fs); f2=ImageFont.truetype(F,fs)
    pad=44; S=int(fs*1.0); words=msg.split(); lines=[[]]; x=pad+S+16+f1.getlength(user+': ')
    for wd in words:
        L=f2.getlength(wd+' ')
        if x+L>w-pad: lines.append([]); x=pad
        lines[-1].append((x,wd)); x+=L
    h=pad*2+int(fs*1.35)*len(lines); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,w-1,h-1),34,fill=(18,18,22,242))
    y=pad-6; d.rounded_rectangle((pad,y+8,pad+S,y+8+S),8,fill=(0,200,80)); d.line([(pad+12,y+8+S-12),(pad+S-12,y+20)],fill='white',width=7)
    d.text((pad+S+16,y),user+':',font=f1,fill=ucol)
    for i,l in enumerate(lines):
        for x,wd in l: d.text((x,y+i*int(fs*1.35)),wd,font=f2,fill='white')
    im.save(path)
