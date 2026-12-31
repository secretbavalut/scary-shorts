from bedx import *
# an old television jingle that never resolves (G, B, C sharp, F), mains whine; slow steps on the stairs once
u=np.arange(int(2.4*SR))/SR; st=0*u
for q in (0,.62,1.24,1.86): v=(u-q).clip(0); st=st+(u>=q)*(np.sin(2*np.pi*150*v)+.6*np.sin(2*np.pi*330*v))*np.exp(-v*18)
bed([(392,1,.06,.0014),(393.6,.6,.05,.0012),(493.9,.4,.09,.0014),(277.2,.6,.07,.0012),(349.2,.4,.1,.0014),(196,.4,.04,.0008)],[1,.12,.33,.05,.2,0,.1],(1200,2400),{'rain':1.05,'call':.95,'steps+':1.15,'two':.9,'unplug':1,'still+':1.2,'move+':1.15,'door+':1.35,'tomorrow':.95,'end+':1.55},[(st,S['two']['start']-.2,1.2)],seed=140,lp=1700,wl=.14,buzz=(88,28))
