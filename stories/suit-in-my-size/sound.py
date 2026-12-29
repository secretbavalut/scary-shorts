from horror import *
import json,soundfile as sf
from scipy.signal import butter,sosfilt
T=json.load(open('timing.json')); D=T['duration']; S={s['id']:s for s in T['shots']}; n=int(D*SR); t=np.arange(n)/SR; r=np.random.default_rng(33); W=T['words']
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
# bowed, reedy chord: G, B flat, D, F sharp, each with string overtones and a nervous tremble, never resolving
x=0
for f,g,q in ((196,1,.10),(233.1,.7,.13),(293.7,.55,.08),(370,.38,.17)):
    ph=2*np.pi*np.cumsum(f*(1+.0045*np.sin(2*np.pi*4.6*t+f)+.002*np.sin(2*np.pi*q*t)))/SR; x=x+g*sum(np.sin(ph*m)/m**1.7 for m in (1,2,3,4))*(.78+.22*np.sin(2*np.pi*q*t+f))
x=sosfilt(butter(2,1300,'low',fs=SR,output='sos'),x)*(1+.10*np.sin(2*np.pi*6.3*t)); x+=.10*bp(r.normal(0,1,n),250,700)/.12
x*=np.interp(t,[0,.25,S['street']['start'],S['walk']['start'],S['run']['start'],S['me']['start'],S['ask']['start'],S['box']['start'],D],[.45,1,1.0,1.3,1.1,1.35,1.05,1.2,1.5])
def put(y,at,g): i=int(at*SR); y=y[:n-i]; x[i:i+len(y)]+=y*g
u=np.arange(int(.35*SR))/SR; k=(np.sin(2*np.pi*190*u)+.7*np.sin(2*np.pi*430*u)+.4*r.normal(0,1,len(u))*np.exp(-u*60))*np.exp(-u*20); b=next(a for q,a,_ in W if q=='banged')
for j,d in enumerate((.42,.60,.78)): put(k,b+d,1.9)                 # fists on the window
u=np.arange(int(.62*SR))/SR; put((r.normal(0,1,len(u))*.7+np.sign(np.sin(2*np.pi*110*u)))*(np.sin(2*np.pi*21*u)>-.2)*np.linspace(.3,1,len(u)),D-.5,1.8)
st=np.stack([x,x],1); d=int(.009*SR); st[d:,1]=x[d:]*.93+x[:-d]*.07; sf.write('bed.wav',st/np.abs(st).max()*.8,SR)
