from bedx import *
# celesta left ringing in a cold room (A, B flat, E, C sharp), wind behind glass; the rumble when the world is shaken
r=np.random.default_rng(5); u=np.arange(int(2.6*SR))/SR; k=bp(r.normal(0,1,len(u)),110,520)*(.6+.4*np.sin(2*np.pi*7*u))*np.sin(np.pi*u/2.6)**.6; k/=k.std()
bed([(440,1,.05,.0006),(441.5,.7,.07,.0006),(466.2,.5,.09,.0008),(329.6,.7,.06,.001),(554.4,.28,.11,.0008),(220,.5,.04,.0005)],[1,.1,.05,.28],(700,1300),{'mine+':1.1,'hold+':1.25,'wave':1.1,'phone':1,'wall+':1.2,'dark':1.0,'fing+':1.4,'end+':1.5},[(k,S['shake']['start']-.3,1.0)],seed=40,wl=.4,buzz=(72,18))
