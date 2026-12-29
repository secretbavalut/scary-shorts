from horror import *
import json,soundfile as sf
from scipy.signal import butter,sosfilt
T=json.load(open('timing.json')); D=T['duration']; S={s['id']:s for s in T['shots']}; n=int(D*SR); t=np.arange(n)/SR; r=np.random.default_rng(21); W=T['words']
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
# glassy held chord, like a wet finger on a rim: D, F, A flat, D flat, with a slow beat; thin wind over the ice
x=sum(g*np.sin(2*np.pi*np.cumsum(f*(1+.0022*np.sin(2*np.pi*q*t+q*7)))/SR)*(.75+.25*np.sin(2*np.pi*q*.8*t+f)) for f,g,q in ((233.1,1,.09),(236.2,.55,.12),(277.2,.6,.07),(349.2,.45,.11),(370,.34,.15),(466.2,.22,.08),(698.5,.09,.19),(116.5,.4,.05)))
x+=.13*bp(r.normal(0,1,n),380,820)*(1+.55*np.sin(2*np.pi*.11*t))/.12
x*=np.interp(t,[0,.25,S['camera']['start'],S['huts']['start'],S['bait']['start'],S['feet']['start'],D],[.45,1,1.0,1.25,1.4,1.1,1.45])
def put(y,at,g): i=int(at*SR); y=y[:n-i]; x[i:i+len(y)]+=y*g
u=np.arange(int(1.1*SR))/SR; f=92+70*np.exp(-u*5)      # the line goes tight on "tug"
put(sum(np.sin(2*np.pi*np.cumsum(f*k)/SR)/k for k in (1,2,3,5))*np.exp(-u*3.6)*np.minimum(1,u/.004),next(a for q,a,b in W if q.startswith('tug'))+.24,2.0)
u=np.arange(int(.62*SR))/SR; put((r.normal(0,1,len(u))*.7+np.sign(np.sin(2*np.pi*71*u)))*(np.sin(2*np.pi*14*u)>-.2)*np.linspace(.3,1,len(u)),D-.5,1.5)
st=np.stack([x,x],1); d=int(.013*SR); st[d:,1]=x[d:]*.93+x[:-d]*.07; sf.write('bed.wav',st/np.abs(st).max()*.8,SR)
