from horror import *
import json,soundfile as sf
from scipy.signal import butter,sosfilt
T=json.load(open('timing.json')); D=T['duration']; S={s['id']:s for s in T['shots']}; n=int(D*SR); t=np.arange(n)/SR; r=np.random.default_rng(31)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
# bowed cellos far off, D, A flat, C sharp, E: a tritone with a semitone rubbing on top; wind that never drops
x=0
for f,g,q in ((293.7,1,.08),(295.0,.6,.05),(415.3,.62,.11),(277.2,.55,.07),(329.6,.40,.13),(146.8,.45,.06),(554.4,.12,.09)):
    ph=2*np.pi*np.cumsum(f*(1+.0022*np.sin(2*np.pi*(4.6+q)*t+q*40)+.0015*np.sin(2*np.pi*q*t)))/SR; x=x+g*sum(np.sin(k*ph)/k**1.25 for k in range(1,7))*(.82+.18*np.sin(2*np.pi*q*1.4*t+f))
x=sosfilt(butter(2,1300,'low',fs=SR,output='sos'),x); x/=x.std(); w=bp(r.normal(0,1,n),300,520); x+=.34*w/w.std()*(.6+.4*np.sin(2*np.pi*.13*t))
x*=np.interp(t,[0,.25,S['scar']['start'],S['house']['start'],S['salt']['start'],S['slide']['punch'],S['forty']['end'],S['hide']['start'],S['run']['start'],S['look']['start'],S['end']['punch'],D],[.5,1,1.05,1.2,1,1.2,1.25,.9,1.15,1.05,1.5,1.55])
def put(y,at,g): i=int(at*SR); y=y[:n-i]; x[i:i+len(y)]+=y*g
u=np.arange(int(2.0*SR))/SR; k=bp(r.normal(0,1,len(u)),180,900)*(.55+.45*np.sign(np.sin(2*np.pi*(13+2*np.sin(3*u))*u)))*np.sin(np.pi*u/2.0)**.7; put(k/k.std(),S['slide']['punch'],1.0)      # stone dragged over stones, the one story sound
u=np.arange(int(.62*SR))/SR; put((r.normal(0,1,len(u))*.7+np.sign(np.sin(2*np.pi*74*u)))*(np.sin(2*np.pi*23*u)>-.2)*np.linspace(.3,1,len(u)),D-.5,1.7)
st=np.stack([x,x],1); d=int(.011*SR); st[d:,0]=x[d:]*.93+x[:-d]*.07; sf.write('bed.wav',st/np.abs(st).max()*.8,SR)
