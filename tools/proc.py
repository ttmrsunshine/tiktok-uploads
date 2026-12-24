import subprocess,numpy as np,sys,os,soundfile as sf
from pedalboard import Pedalboard,Reverb,LowShelfFilter,HighShelfFilter,Compressor,Limiter,HighpassFilter,Gain
A='/home/claude/mus/'
T={ # name: (datei, start, laenge der quelle, tempo, hall, bass dB, hoehen dB)
 'n_darktrap':('c1/696246__davejf__dark-trap.mp3',0,54,.88,.18,2,-4),
 'n_suspense':('c1/396765__user391915396__suspensetension-trap-loop.wav',0,45.2,.90,.16,3,-2),
 'n_hardmode':('c2/HoliznaCC0_-_Hard_Mode.mp3',26,60,.88,.16,1,-2),
 'n_basement':('c2/HoliznaCC0_-_Down_In_The_Basement.mp3',0,60,.92,.14,2,-2),
 'n_mutant':('c2/HoliznaCC0_-_Mutant_Club.mp3',0,72,.90,.14,0,-2),
 'n_doomgroove':('c1/437034__akirawakira__80-bpm-doom-industrial-groove.mp3',2.9,48.5,1.0,.12,1,0),
 'n_uberpunch':('c2/Uberpunch.mp3',0,91,.94,.08,2,-3),
 'n_orchmetal':('c1/510957__theojt__orchestral-metal.mp3',4,48,.95,.10,3,-2),
 'n_ultrametal':('c1/Loyalty_Freak_Music_-_ULTRA_METAL.mp3',9,75,.94,.08,4,-4),
 'n_circuit':('c2/Circuit.mp3',100,70,.94,.08,4,-4),
 'n_finallevel':('c2/HoliznaCC0_-_Final_Level.mp3',96,75,.90,.14,1,-2),
 'n_grind':('c2/HoliznaCC0_-_Endless_Grind.mp3',62,75,.90,.14,2,-3),
 'n_crime':('c2/HoliznaCC0_-_Crime.mp3',44,75,.92,.14,1,-3),
 'n_backbeat':('c2/Backbeat.mp3',0,46,.90,.18,2,-2),
 'n_hiphop':('c1/510946__theojt__hip-hop-beat.mp3',0,38,.92,.14,2,-2),
 'n_moody':('c1/699381__seth_makes_sounds__moodybeat.wav',0,61,.92,.16,2,-2),
 'n_phonk':('c1/704410__seth_makes_sounds__phonk-song-preview.wav',46,34,.92,.12,0,0),
 'n_hybrids':('c2/Release_the_Hybrids.mp3',70,45,.92,.10,1,-2),
 'n_hiphop3':('c1/536250__cloud-10__hip-hop-sample-3.mp3',6,72,.90,.14,1,-3),
 'n_mindchaos':('c2/Mind_Chaos.mp3',0,75,.94,.14,2,-2),
 'n_devil':('c2/HoliznaCC0_-_Never_Speak_Of_The_Devil.mp3',18,75,.92,.14,3,-2),
}
def go(n):
    f,ss,ln,sp,wet,lo,hi=T[n]; SR=44100
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(ln),'-i',A+f,'-ac','2','-af',f'aresample={SR},asetrate={int(SR*sp)},aresample={SR}:resampler=soxr','-f','f32le','-'],capture_output=True)
    x=np.frombuffer(r.stdout,np.float32).reshape(-1,2).T.copy()
    if x.shape[1]<SR*3:
        r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(ln),'-i',A+f,'-ac','2','-af',f'aresample={SR},asetrate={int(SR*sp)},aresample={SR}','-f','f32le','-'],capture_output=True); x=np.frombuffer(r.stdout,np.float32).reshape(-1,2).T.copy()
    x*=.12/np.sqrt((x**2).mean())
    b=Pedalboard([HighpassFilter(28),LowShelfFilter(95,lo),HighShelfFilter(7000,hi),Compressor(threshold_db=-14,ratio=2.2,attack_ms=12,release_ms=160),Reverb(room_size=.62,damping=.55,wet_level=wet,dry_level=1-wet*.6,width=1.)])
    y=b(x,SR); y*=.16/np.sqrt((y**2).mean()); y=Limiter(threshold_db=-1.2,release_ms=120)(y,SR)
    k=int(.012*SR); y[:,:k]*=np.linspace(0,1,k); y[:,-k:]*=np.linspace(1,0,k)
    sf.write(f'{A}new/{n}.wav',y.T,SR,subtype='PCM_16'); return y.shape[1]/SR
for n in (sys.argv[1:] or T): print(n,round(go(n),1))
