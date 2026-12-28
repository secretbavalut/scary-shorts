from horror import *
from scipy.signal import butter,sosfilt
D=40.9; m=Mix(D); T=np.cumsum([0,5.5,6.1,4.4,3.9,4.7,4.7,5.4])
env=lambda n,p:np.interp(np.arange(n)/SR,*zip(*p))
bp=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
# plucked strings: a slow waltz in D minor, my own tune, slipping out of tune later
def pluck(f,d=2.6):
    n=int(d*SR); p=int(SR/f); y=np.zeros(n+p); y[:p]=bp(m.r.normal(0,1,p*3),150,5000)[p:2*p]; y[:p]-=y[:p].mean()
    for i in range(p,n,p): seg=y[i-p:i]; y[i:i+p]=(.5*(seg+np.roll(seg,1)))*.996
    y=y[:n]; return y/np.abs(y).max()*np.exp(-np.arange(n)/SR*1.1)
B=.52; tune=[(0,293.7),(2,349.2),(3,440),(5,392),(6,349.2),(8,329.6),(9,293.7),(12,466.2),(14,440),(15,392),(17,349.2),(18,329.6),(20,277.2),(21,293.7)]
bass=[146.8,110,116.5,146.8,98,110,110,146.8]
for b,f in tune:
    t=.05+b*B
    if t<16: m.add(pluck(f),t,.20,.25,.4)
for i,f in enumerate(bass): 
    t=.05+i*3*B
    if t<15.8: m.add(pluck(f,3),t,.17,-.3,.4); m.add(pluck(f*1.5,2),t+B,.07,-.1,.4); m.add(pluck(f*2.38 if i%2 else f*2.4,2),t+2*B,.07,.1,.4)
for b,f in tune[:9]:       # comes back wrong
    t=24.7+b*B*1.45; f2=f*(1-.0035*b)
    if t<34.4: m.add(pluck(f2,3),t,.15,.3,.6); m.add(pluck(f2*1.045,3),t+.03,.05,-.3,.6)
# fire crackle
for t in np.arange(0,34.5,.09):
    if m.r.uniform()<.45: k=m.r.uniform(.004,.016); x=m.noise(.05,1200,9000)*np.exp(-np.arange(int(.05*SR))/SR/k); m.add(x,t+m.r.uniform(0,.08),m.r.uniform(.03,.13),m.r.uniform(-.8,.1),.15)
f0=m.noise(D,120,900); m.add(f0*env(len(f0),[(0,1),(34.6,1),(34.9,.25),(41,.2)]),0,.035,-.4,.1)
# needle: pop through the cloth, then the thread drawn after it
def sew(t,g=1,pull=.42):
    m.add(m.noise(.035,900,4200)*np.exp(-np.arange(int(.035*SR))/SR*150),t,.55*g,.15,.1); n=int(pull*SR); x=m.noise(pull,2200,8000)*np.linspace(.2,1,n)*np.sin(np.linspace(0,np.pi,n))**.6; x*=.6+.4*np.sin(np.linspace(0,260*pull,n)); m.add(x,t+.06,.13*g,.2,.15)
for t in (.45,2.3,4.1,6.6,8.4): sew(t)
for i in range(5): sew(9.55+i*.24,.9,.16)
for i in range(15): sew(16.35+i*.2,.75 if i>7 else .22,.12)
# tall clock strikes while the six sit there; one stroke too many
for i in range(7): m.add(m.tone(311 if i<6 else 293,2.8,((1,1),(2.4,.5),(3.1,.35),(5.2,.18)),1.6),11.75+i*.62,.13 if i<6 else .2,-.4,.5)
# a bowed string takes over when the seventh appears
def bow(f,d,dep=.012):
    t=np.arange(int(d*SR))/SR; ph=2*np.pi*np.cumsum(f*(1+dep*np.sin(2*np.pi*4.7*t)*t/d))/SR; x=sum(np.sin(ph*k)/k for k in range(1,12))+.12*m.noise(d,800,4000); return bp(x,200,3200)*np.minimum(1,t/.7)*np.minimum(1,(d-t)/.4)
for t,f,d in ((17.2,233.1,3),(19.9,220,4.8),(19.9,311.1,4.8),(24.6,207.7,4.9),(29.4,220,5.2),(29.4,233.1,5.2)): m.add(bow(f,d),t,.045,.3,.5)
m.add(m.hit(),18.9,.7,0,.4); m.add(m.hit(),23.35,1.05,0,.4); sc=m.screech(1.4,930); m.add(sc,22.0,.3,.2,.4)
# whispering at the ear: breath shaped by moving vowels
def whisper(d,seed):
    r=np.random.default_rng(seed); n=int(d*SR); out=np.zeros(n); i=0
    while i<n-6000:
        L=int(r.uniform(.07,.19)*SR); L=min(L,n-i); a=r.choice([400,550,700,850]); b=r.choice([1200,1600,2100,2500]); z=r.normal(0,1,L+2000)
        y=bp(z,a*.85,a*1.2)[2000:]*1.2+bp(z,b*.92,b*1.1)[2000:]+.35*bp(z,4200,8000)[2000:]*(r.uniform()<.45); out[i:i+L]+=y*np.sin(np.linspace(0,np.pi,L))**.8; i+=int(L*r.uniform(.8,1.15))+(int(.12*SR) if r.uniform()<.15 else 0)
    return out
for t,d,g,p,sd in ((20.2,3.2,.20,.7,1),(27.4,1.8,.30,.75,2),(32.7,1.9,.42,.7,3),(34.8,2.6,.55,.45,4)): m.add(whisper(d,sd),t,g,p,.25)
# candles flare: rush of air, big hit on the reveal; then the whisper stops and it looks at us
n=int(1.2*SR); m.add(m.noise(1.2,200,2500)*np.linspace(0,1,n)**3,33.6,.35,.2,.3)
m.add(m.hit(),T[7]+.1,1.35,0,.4); m.add(m.hit(),T[7]+2.7,1.25,0,.4)
for f in (277.2,293.7,415.3,440,622.3): m.add(bow(f,3.0,.03),T[7]+2.65,.075,(f-430)/250,.4)
sc=m.screech(3.2,1180); m.add(sc,T[7]+2.6,.5,0,.4)
dr=m.drone(D,49); m.add(dr*env(len(dr),[(0,.2),(16,.4),(24,.8),(34,.9),(41,1.2)]),0,.12,0,.2)
m.save('audio.wav',end_cut=40.4)
