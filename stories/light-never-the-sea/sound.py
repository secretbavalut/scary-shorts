from horror import *
import json, soundfile as sf
from scipy.signal import butter,sosfilt
# the radio voices: narrow band, crackle, slight overdrive
def radio(id,g=1.0):
    x,sr=sf.read(f'voice_{id}.wav'); x=x/np.abs(x).max(); y=sosfilt(butter(3,[330,3300],'band',fs=sr,output='sos'),x); y=np.tanh(y*4)*.35
    t=np.arange(len(y))/sr; y*=1-.10*(np.sin(2*np.pi*5.3*t)>.6); sf.write(f'voice_{id}.wav',y*g,sr)
radio('4'); radio('9')
D=41.5; m=Mix(D); T=np.cumsum([0,5.4,4.1,3.4,5.5,4.0,3.9,6.1,4.3])
env=lambda n,p:np.interp(np.arange(n)/SR,*zip(*p))
sw=lambda n,f,ph=0:.5+.5*np.sin(2*np.pi*f*np.arange(n)/SR+ph)
# surf: slow swells, near and far
for pan,f,ph in ((-.6,.13,0),(.6,.11,2)):
    s=m.noise(D,250,3800); m.add(s*sw(len(s),f,ph)**2*env(len(s),[(0,1),(5.2,1),(5.6,.35),(22,.35),(22.4,1),(26,.8),(27,.35),(41,.25)]),0,.10,pan,.2)
# foghorn, two notes
def horn(f,d): t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*f*k*t+.3*np.sin(2*np.pi*4*t))/k**.8 for k in range(1,9))*np.sin(np.linspace(0,np.pi,len(t)))**.5
m.add(horn(116.5,2.6),.1,.11,0,.6); m.add(horn(110,2.6),22.6,.11,.2,.6)
# glass harmonica melody, minor and slow
def gl(f,d): t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t+.8*np.sin(2*np.pi*5*t)*.2)+.3*np.sin(4*np.pi*f*t)+.12*np.sin(6.02*np.pi*f*t))*np.sin(np.linspace(0,np.pi,len(t)))**.8
for t,f in ((.8,440),(2.4,523.3),(4.0,493.9),(5.8,440),(7.4,415.3),(9.7,349.2),(11.4,440),(19.0,523.3),(20.4,466.2),(33.4,440),(34.9,415.3),(36.3,466.2)): m.add(gl(f,2.6),t,.085,.25*math.sin(t),.6)
# lens clockwork
for t in np.arange(5.6,9.5,.33): m.add(m.noise(.04,2200,6500)*np.exp(-np.arange(int(.04*SR))/SR*130),t,.22,.3,.3)
# radio static and squeal
st=m.noise(9.2,700,6000); m.add(st*(.5+.5*(m.r.uniform(0,1,len(st))>.6))*env(len(st),[(0,1),(.4,.45),(3.3,.45),(3.5,.75),(8.9,.7),(9.1,0)]),9.5,.055,.1,.05)
t=np.arange(int(1.4*SR))/SR; m.add(np.sin(2*np.pi*np.cumsum(900+1400*np.exp(-t*3)+120*np.sin(t*40))/SR)*np.exp(-t*2.2),9.5,.12,.1,.2)
st=m.noise(4.6,700,6000); m.add(st*env(len(st),[(0,0),(.1,.7),(1.6,.5),(4.3,.9),(4.6,1)]),36.6,.045,.1,.05)
m.add(m.noise(.12,900,5000),34.0,.12,.2,.1)
# chain and iron
for t0 in (18.75,18.9,19.0,19.16,19.4,19.75): m.add(m.tone(1380+400*m.r.uniform(),.5,((1,1),(1.47,.7),(2.63,.5),(3.9,.3)),9),t0,.10,-.3,.4)
n=int(2.8*SR); t=np.arange(n)/SR; g=np.sin(2*np.pi*np.cumsum(240+110*np.sin(t*1.9)+30*np.sin(t*11))/SR); g=np.tanh(g*3+.6*m.noise(2.8,200,1500))*np.sin(np.linspace(0,np.pi,n)); m.add(g,19.4,.09,-.2,.5)
# nothing there, then everyone
m.add(m.hit(),T[5],.6,0,.4)
sc=m.screech(1.5,820); m.add(sc,T[6]-1.5+.35,.35,0,.4); m.add(m.hit(),T[6]+.35,1.2,0,.4)
def choir(f,d): 
    t=np.arange(int(d*SR))/SR; x=0
    for k in range(6): ph=2*np.pi*np.cumsum(f*(1+.006*(k-2.5))*(1+.005*np.sin(2*np.pi*(4.3+k*.35)*t+k)))/SR; x=x+sum(np.sin(ph*h)*math.exp(-((f*h-700)/420)**2)+.35*np.sin(ph*h)*math.exp(-((f*h-1150)/300)**2) for h in range(1,9))
    return x/4*np.minimum(1,t/.8)*np.minimum(1,(d-t)/.3)
for f in (220,233.1,329.6,349.2): m.add(choir(f,14.7),26.75,.050,(f-280)/120,.55)
for f in (246.9,369.9,466.2): m.add(choir(f,4.9),36.6,.060,(f-350)/150,.5)
# footsteps in water, many
for t0 in np.arange(36.7,41,.17): m.add(m.noise(.22,300,2600)*np.exp(-np.arange(int(.22*SR))/SR*18),t0+m.r.uniform(0,.08),.10+.05*(t0-36.7)/4,m.r.uniform(-.9,.9),.3)
m.add(m.hit(),T[8]+.02,1.35,0,.4); m.add(m.hit(),39.35,.9,0,.4)
dr=m.drone(D,55); m.add(dr*env(len(dr),[(0,.5),(26,.6),(27,1),(41,1.2)]),0,.13,0,.2)
sc=m.screech(3.9,1050); m.add(sc,37.1,.42,0,.4)
m.save('audio.wav',end_cut=41.0)
