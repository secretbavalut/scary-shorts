from bedx import *
# wet glass tones, each one answered late (F, G flat, C, B); a door latch, once
u=np.arange(int(1.5*SR))/SR; f=np.interp(u,[0,.7,1.5],[310,420,360]); k=(np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(4*np.pi*np.cumsum(f)/SR))*(.35+.65*(np.sin(2*np.pi*31*u)>.2))*np.sin(np.pi*u/1.5); k=bp(k,250,2200); k/=k.std()
bed([(349.2,1,.05,.0005),(350.9,.8,.06,.0005),(370,.45,.09,.0006),(523.3,.3,.08,.0007),(493.9,.22,.11,.0007),(174.6,.5,.03,.0004)],[1,.1,.24,.04,.08],(340,560),{'glass':.95,'empty':1.1,'morning+':1.05,'dark':.85,'open+':1.2,'thing+':1.35,'bag':1.1,'wear+':1.35,'smile':1.2,'end':.9,'end+':1.6},[(k,S['open']['punch']-.45,.5)],seed=170,lp=1500,wl=.28,buzz=(80,17))
