from horror import *
import json,soundfile as sf
from scipy.signal import butter,sosfilt
T=json.load(open('timing.json')); D=T['duration']; S={s['id']:s for s in T['shots']}; n=int(D*SR); t=np.arange(n)/SR; r=np.random.default_rng(72); W=T['words']
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
# old harmonium in an empty town: C, E flat, F sharp, B, reeds beating slowly against each other, wind in the wires
x=0
for f,g,q in ((261.6,1,.07),(263.1,.7,.11),(311.1,.65,.09),(370,.45,.13),(371.8,.35,.06),(493.9,.22,.10),(130.8,.35,.05)):
    ph=2*np.pi*np.cumsum(f*(1+.0018*np.sin(2*np.pi*q*t+q*9)))/SR; x=x+g*(np.sin(ph)+.42*np.sin(2*ph)+.30*np.sin(3*ph)+.12*np.sin(5*ph))*(.8+.2*np.sin(2*np.pi*q*1.7*t+f))
x=sosfilt(butter(2,1200,'low',fs=SR,output='sos'),x); x/=np.abs(x).std(); w=bp(r.normal(0,1,n),420,560); x+=.38*w/w.std()*(.55+.45*np.sin(2*np.pi*.09*t+1))
x*=np.interp(t,[0,.25,S['nobody']['start'],S['count']['start'],S['nine']['start'],S['blink']['start'],S['drive']['start'],S['last']['start'],S['zero']['start'],D],[.45,1,1.1,1.25,1.0,1.35,1.05,1.0,1.3,1.5])
def put(y,at,g): i=int(at*SR); y=y[:n-i]; x[i:i+len(y)]+=y*g
u=np.arange(int(.3*SR))/SR; k=(np.sin(2*np.pi*230*u)+.6*np.sin(2*np.pi*520*u)+.35*r.normal(0,1,len(u))*np.exp(-u*90))*np.exp(-u*26); b=next(a for q,a,_ in W if q=='knocked')
for d in (.40,.60,.80): put(k,b+d,3.0)                                   # the sheriff at the door
u=np.arange(int(.62*SR))/SR; put((r.normal(0,1,len(u))*.7+np.sign(np.sin(2*np.pi*82*u)))*(np.sin(2*np.pi*19*u)>-.2)*np.linspace(.3,1,len(u)),D-.5,1.7)
st=np.stack([x,x],1); d=int(.012*SR); st[d:,1]=x[d:]*.93+x[:-d]*.07; sf.write('bed.wav',st/np.abs(st).max()*.8,SR)
