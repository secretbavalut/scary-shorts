from horror import *
import json,soundfile as sf
from scipy.signal import butter,sosfilt
T=json.load(open('timing.json')); D=T['duration']; S={s['id']:s for s in T['shots']}; n=int(D*SR); t=np.arange(n)/SR; r=np.random.default_rng(9); W=T['words']
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
# one held, sour chord in the 200-500 Hz range that never stops: phones can play it
x=sum(g*np.sin(2*np.pi*np.cumsum(f*(1+.0035*np.sin(2*np.pi*q*t+q*9)))/SR)*(.72+.28*np.sin(2*np.pi*q*.61*t+f)) for f,g,q in ((220,1,.11),(261.6,.75,.07),(277.2,.42,.13),(329.6,.30,.09),(440,.22,.17),(110,.55,.05),(523.3,.10,.21)))
x+=.10*bp(r.normal(0,1,n),180,900)*(1+.4*np.sin(2*np.pi*.08*t))/.12; x+=.22*np.sin(2*np.pi*55*t)*(1+.2*np.sin(2*np.pi*7*t))
x*=np.interp(t,[0,.25,S['alone']['start'],S['look']['start'],S['found']['start'],S['found']['start']+1,D],[.4,1,1.1,1.45,1.45,.9,1.25])
def put(y,at,g): i=int(at*SR); y=y[:n-i]; x[i:i+len(y)]+=y*g
m=Mix(4); w=lambda k:next(a for q,a,b in W if q.lower().strip('.,')==k)
put(m.tone(1244,1.6,((1,1),(2.76,.5),(5.4,.25)),3.2),w('bell')+.30,1.1)               # the bell, just after the word
u=np.arange(int(.62*SR))/SR; put((r.normal(0,1,len(u))*.7+np.sign(np.sin(2*np.pi*93*u)))*(np.sin(2*np.pi*17*u)>-.2)*np.linspace(.3,1,len(u)),D-.5,1.6)   # tape failure
st=np.stack([x,x],1); d=int(.011*SR); st[d:,1]=x[d:]*.93+x[:-d]*.07; sf.write('bed.wav',st/np.abs(st).max()*.8,SR)
