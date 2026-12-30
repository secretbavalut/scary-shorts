from horror import *
import json,soundfile as sf
from scipy.signal import butter,sosfilt
T=json.load(open('timing.json')); D=T['duration']; S={s['id']:s for s in T['shots']}; n=int(D*SR); t=np.arange(n)/SR; r=np.random.default_rng(51); W=T['words']
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
# a hive: hundreds of wings reduced to 14 detuned buzzes, tuned to a sour chord (E, G, B flat, D sharp)
x=0
for i in range(14):
    f=(207.7,246.9,293.7,392)[i%4]*(1+r.normal(0,.006)); wob=np.cumsum(r.normal(0,1,int(D*6)+2)); wob=np.interp(t,np.arange(len(wob))/6,wob-np.linspace(wob[0],wob[-1],len(wob))); wob/=np.abs(wob).max()+1e-6
    ph=2*np.pi*np.cumsum(f*(1+.012*wob+.003*np.sin(2*np.pi*r.uniform(4,8)*t+i)))/SR; x=x+(1,.75,.6,.35)[i%4]*sum(np.sin(ph*m+i*m)/m**1.35 for m in range(1,6))*(.8+.2*np.sin(2*np.pi*r.uniform(.05,.2)*t+i))
x=sosfilt(butter(2,1500,'low',fs=SR,output='sos'),x); x/=np.abs(x).std()
# from "breathe" on, the hum itself goes in and out like lungs
b=S['breathe']['start']; br=np.interp(t,[0,b-.3,b+.8,D],[0,0,1,1]); x*=1+.24*br*np.sin(2*np.pi*(t-b)/2.9-1.2); x+=br*.20*bp(r.normal(0,1,n),350,900)/.12*np.clip(np.sin(2*np.pi*(t-b)/2.9-1.2),0,1)*.6
x*=np.interp(t,[0,.25,S['face']['start'],S['neighbor']['start'],S['breathe']['start'],S['attic']['start'],S['drip']['start'],S['empty']['start'],S['steps']['start'],D],[.45,1,1.2,1.0,1.25,1.0,1.25,.95,1.15,1.45])
def put(y,at,g): i=int(at*SR); y=y[:n-i]; x[i:i+len(y)]+=y*g
u=np.arange(int(.4*SR))/SR; k=(np.sin(2*np.pi*150*u*(1-.25*u))+.5*np.sin(2*np.pi*310*u)+.9*bp(r.normal(0,1,len(u)),400,1500)*np.exp(-u*18))*np.exp(-u*11)*np.minimum(1,u/.006)
for j in range(4): put(k,S['steps']['start']+.30+.60*j,1.3+.15*j)          # wet steps on boards
u=np.arange(int(.62*SR))/SR; put((r.normal(0,1,len(u))*.7+np.sign(np.sin(2*np.pi*93*u)))*(np.sin(2*np.pi*17*u)>-.2)*np.linspace(.3,1,len(u)),D-.5,1.6)
st=np.stack([x,x],1); d=int(.011*SR); st[d:,1]=x[d:]*.93+x[:-d]*.07; sf.write('bed.wav',st/np.abs(st).max()*.8,SR)
