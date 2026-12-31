from bedx import *
# electric hum of the needle turned into a drone (E, F, B flat, G sharp); claws on wood once
r=np.random.default_rng(3); u=np.arange(int(1.2*SR))/SR; k=bp(r.normal(0,1,len(u)),700,3600)*(np.sin(2*np.pi*5.2*u).clip(0)**.6)*(.6+.4*np.sign(np.sin(2*np.pi*47*u))); k/=k.std()
bed([(329.6,1,.05,.0008),(331.2,.8,.06,.0008),(349.2,.5,.08,.001),(466.2,.45,.07,.001),(207.7,.6,.05,.0008),(164.8,.4,.03,.0005)],[1,.6,.3,.35,.12,.1,.06],(420,800),{'rose+':1.15,'doctor':.95,'pale+':1.2,'cage':1.1,'clean+':1.2,'door':.9,'wolf':1.3,'walk':1.05,'see+':1.25,'end+':1.5},[(k,S['door']['start']-.25,.55)],seed=91,wl=.2,buzz=(98,31))
