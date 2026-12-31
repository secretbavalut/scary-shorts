"""bed(notes, wind, env, sound): held uneasy chord + air, one optional story sound, tape failure at the end -> bed.wav
notes: [(hz, level, drift hz, vibrato depth)], harm: harmonic levels, env: {shot id or 'id+' for its punch: level}, sound: (array, time, level)"""
from horror import *
import json,soundfile as sf
from scipy.signal import butter,sosfilt
T=json.load(open('timing.json')); D=T['duration']; S={s['id']:s for s in T['shots']}; n=int(D*SR); t=np.arange(n)/SR
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def word_at(w): return next(a for q,a,_ in T['words'] if q.lower().strip('.,')==w)
def bed(notes,harm,wind,env,sounds=(),seed=1,lp=1300,wl=.35,buzz=(80,20)):
    r=np.random.default_rng(seed); x=0
    for f,g,q,v in notes: ph=2*np.pi*np.cumsum(f*(1+v*np.sin(2*np.pi*(4.4+q)*t+q*40)+.0014*np.sin(2*np.pi*q*t)))/SR; x=x+g*sum(h*np.sin((k+1)*ph) for k,h in enumerate(harm) if h)*(.82+.18*np.sin(2*np.pi*q*1.5*t+f))
    x=sosfilt(butter(2,lp,'low',fs=SR,output='sos'),x); x/=x.std(); w=bp(r.normal(0,1,n),*wind); x+=wl*w/w.std()*(.55+.45*np.sin(2*np.pi*.11*t+seed))
    K=[(0,.5),(.25,1)]+sorted(((S[k.strip('+')]['punch'] if k.endswith('+') else S[k]['start']),v) for k,v in env.items())+[(D,1.5)]; x*=np.interp(t,*zip(*K))
    def put(y,at,g): i=int(at*SR); y=y[:n-i]; x[i:i+len(y)]+=y*g
    for y,a,g in sounds: put(y,a,g)
    u=np.arange(int(.62*SR))/SR; put((r.normal(0,1,len(u))*.7+np.sign(np.sin(2*np.pi*buzz[0]*u)))*(np.sin(2*np.pi*buzz[1]*u)>-.2)*np.linspace(.3,1,len(u)),D-.5,1.7)
    st=np.stack([x,x],1); d=int(.012*SR); st[d:,seed%2]=x[d:]*.93+x[:-d]*.07; sf.write('bed.wav',st/np.abs(st).max()*.8,SR)
