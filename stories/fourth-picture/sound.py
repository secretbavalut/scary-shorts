from horror import *
import json,soundfile as sf
from scipy.signal import butter,sosfilt
T=json.load(open('timing.json')); D=T['duration']; S={s['id']:s for s in T['shots']}; n=int(D*SR); t=np.arange(n)/SR; r=np.random.default_rng(44)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
# an empty station: strip lights humming a little out of tune (B, F, G flat) and glass tones over them, air moving in the tunnel
x=0
for f,g,q in ((246.9,1,.05),(248.3,.8,.07),(349.2,.7,.09),(370.0,.55,.06),(466.2,.30,.12),(123.5,.4,.04)):
    ph=2*np.pi*np.cumsum(f*(1+.0012*np.sin(2*np.pi*q*t+q*50)))/SR; x=x+g*(np.sin(ph)+.5*np.sin(3*ph)*(.6+.4*np.sin(2*np.pi*.21*t+f))+.22*np.sin(5*ph)+.10*np.sin(7*ph))*(.85+.15*np.sin(2*np.pi*q*2*t+f))
x=sosfilt(butter(2,1500,'low',fs=SR,output='sos'),x); x/=x.std(); w=bp(r.normal(0,1,n),240,420); x+=.36*w/w.std()*(.55+.45*np.sin(2*np.pi*.07*t+2)); hum=np.sign(np.sin(2*np.pi*100*t))*(.5+.5*np.sign(np.sin(2*np.pi*.9*t)+np.sin(2*np.pi*2.3*t)-.2)); hum=bp(hum,300,1400); x+=.10*hum/hum.std()
x*=np.interp(t,[0,.25,S['three']['punch'],S['me']['start'],S['sit']['start'],S['f1']['start'],S['door']['start'],S['bed']['punch'],S['know']['start'],S['eyes']['punch'],S['plug']['start'],S['print']['start'],S['all']['start'],S['end']['punch'],D],[.5,1,1.15,.95,1.0,.85,1.1,1.3,1.0,1.35,1.0,.85,1.2,1.5,1.55])
def put(y,at,g): i=int(at*SR); y=y[:n-i]; x[i:i+len(y)]+=y*g
u=np.arange(int(.42*SR))/SR; pop=bp(r.normal(0,1,len(u)),500,3200)*np.exp(-u*60)*1.8+.16*np.sin(2*np.pi*(1500+2600*u)*u)*np.minimum(1,u*9)*np.exp(-u*5)      # flash bulb: a dull pop and the recharge whine
for k in ('f1','f2','f3'): put(pop,S[k]['start']-.12,.45)
u=np.arange(int(.62*SR))/SR; put((r.normal(0,1,len(u))*.7+np.sign(np.sin(2*np.pi*90*u)))*(np.sin(2*np.pi*17*u)>-.2)*np.linspace(.3,1,len(u)),D-.5,1.7)
st=np.stack([x,x],1); d=int(.013*SR); st[d:,1]=x[d:]*.93+x[:-d]*.07; sf.write('bed.wav',st/np.abs(st).max()*.8,SR)
