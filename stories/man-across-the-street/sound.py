from horror import *
D=38.2; m=Mix(D); T=[0,4.7,8.1,12.9,15.8,20.6,24.6,29.2,33.2]
env=lambda n,p:np.interp(np.arange(n)/SR,*zip(*p))
dr=m.drone(D); m.add(dr*env(len(dr),[(0,.5),(8,.6),(13,.85),(24,.8),(29,.6),(33,.9),(38,1.1)]),0,.19,0,.25)
for pan,s in ((-.7,1),(.7,2)):
    rn=m.noise(D,900,7000); m.add(rn*env(len(rn),[(0,1),(8,1),(8.1,1.2),(15.7,1.2),(16,.45),(20.5,.45),(20.7,1.2),(24.5,1.2),(24.8,.6),(33,.35),(38,.35)]),0,.034,pan,.1)
# a slow music box, one note going flat
for t,f in ((.15,659.3),(1.1,784),(2.05,622.3),(3.5,493.9),(5.0,659.3),(5.9,784),(6.8,587.3),(29.4,659.3),(30.6,784),(32.0,610)): m.add(m.bell(f),t,.15,.25,.55)
# clock
for t in np.arange(.5,33,1.0):
    if 15.8<t<20.6 or t<8 or t>24.6:
        tk=m.noise(.05,1800,5200)*np.exp(-np.arange(int(.05*SR))/SR*110); m.add(tk,t,.5 if int(t)%2 else .36,-.3,.25)
# paper up + hits on the signs
pp=m.noise(.8,1500,9000)*np.sin(np.linspace(0,np.pi,int(.8*SR)))**2; m.add(pp,9.1,.16,0,.2)
m.add(m.hit(),T[3],.95,0,.35); m.add(m.hit(),T[5],1.1,0,.35)
for f in (233.1,246.9,174.6): m.add(m.tone(f,3.5,((1,1),(2,.5),(3,.3),(5,.12)),1.1),T[3],.12,0,.5); m.add(m.tone(f*.944,3.5,((1,1),(2,.5),(3,.3),(5,.12)),1.0),T[5],.14,0,.5)
# door creak
n=int(3.2*SR); t=np.arange(n)/SR; fr=95+70*t/3.2+22*np.sin(t*3.1); ph=np.cumsum(fr)/SR
cr=np.sin(2*np.pi*np.cumsum(620+260*np.sin(t*1.3))/SR)*(ph%1<.13)*np.sin(np.linspace(0,np.pi,n))**.7*(.6+.4*np.sin(t*9)); m.add(cr,16.5,.17,.5,.5)
# buzzing lamp
b=m.tone(100,4,((1,.5),(2,1),(4,.5),(7,.3)))*(np.sin(np.arange(4*SR)/SR*23)+np.sin(np.arange(4*SR)/SR*37)>1); m.add(b,T[5],.07,-.2,.1)
# breath behind you
for a,g in ((26.3,.10),(31.4,.17)):
    br=m.noise(1.7,350,1700)*np.sin(np.linspace(0,np.pi,int(1.7*SR)))**2; m.add(br,a,g*2,.6,.35)
# heartbeat, then the build
for t0 in np.arange(29.4,33.1,.92):
    for o,g in ((0,.5),(.22,.33)): x=np.arange(int(.3*SR))/SR; m.add(np.sin(2*np.pi*(46*x+3*(1-np.exp(-x*30))))*np.exp(-x*15),t0+o,g,0,.1)
sc=m.screech(4.45); m.add(sc,T[8],.55,0,.4)
m.add(m.hit(),T[8]+1.7,1.25,0,.35); th=m.noise(3,40,420)*np.exp(-np.arange(3*SR)/SR*1.3); m.add(th,T[8]+1.75,1.0,.3,.4)
m.save('audio.wav',end_cut=37.65)
