# neu.py            : zeigt neue, beendete Streams der Kanaele (Startzeit Berlin, Laenge, schon bearbeitet?)
# neu.py --fertig ID [Notiz] : als bearbeitet merken
import sys,json,subprocess,os,datetime as D
from zoneinfo import ZoneInfo as Z
G='/home/claude/tw/gesehen.json'; g=json.load(open(G)) if os.path.exists(G) else {}
if '--fertig' in sys.argv:
    i=sys.argv.index('--fertig'); g[sys.argv[i+1].lstrip('v')]=' '.join(sys.argv[i+2:]) or 'fertig'; json.dump(g,open(G,'w'),indent=0,ensure_ascii=False); sys.exit()
K=[l.split('#')[0].strip() for l in open('/home/claude/tw/kanaele.txt') if l.split('#')[0].strip()]; tage=float(sys.argv[1]) if len(sys.argv)>1 else 4
def y(*a): return subprocess.run(['yt-dlp','-q','--no-warnings',*a],capture_output=True,text=True,timeout=90)
jetzt=D.datetime.now(Z('Europe/Berlin'))
for l in K:
    kanal,konto=(l.split()+['main'])[:2]; r=y('--flat-playlist','--playlist-end','6','--print','%(id)s|%(title)s',f'https://www.twitch.tv/{kanal}/videos?filter=archives&sort=time')
    if r.returncode: print(kanal,'FEHLER',r.stderr.strip()[-200:]); continue
    for z in r.stdout.strip().split('\n'):
        if not z: continue
        i,t=z.split('|',1); i=i.lstrip('v')
        q=y('--skip-download','--print','%(timestamp)s|%(duration)s|%(is_live)s',f'https://www.twitch.tv/videos/{i}').stdout.strip().split('|')
        if len(q)<3 or not q[0].isdigit(): print(kanal,i,'keine Daten'); continue
        s=D.datetime.fromtimestamp(int(q[0]),Z('Europe/Berlin')); d=float(q[1]); e=s+D.timedelta(seconds=d)
        if (jetzt-e).total_seconds()>tage*86400: break
        st='LAEUFT NOCH' if q[2]=='True' else ('bearbeitet: '+g[i] if i in g else 'NEU')
        print(f"{st:12} {kanal:9} -> {konto:5} {i}  {s:%a %d.%m. %H:%M}-{e:%H:%M}  {d/3600:.1f} h  {t[:70]}")
