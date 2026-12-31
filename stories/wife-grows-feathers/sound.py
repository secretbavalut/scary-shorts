from bedx import *
# breathy flute and low strings (E, G, B flat, F), feathers moving; wings once
r=np.random.default_rng(21); u=np.arange(int(1.6*SR))/SR; k=bp(r.normal(0,1,len(u)),220,1800)*sum(np.exp(-((u-c)/.085)**2) for c in (.15,.48,.82,1.18)); k/=k.std()
bed([(329.6,1,.07,.0026),(331.0,.5,.05,.002),(392,.6,.09,.0026),(466.2,.4,.08,.002),(349.2,.4,.11,.0024),(164.8,.45,.04,.001)],[1,.28,.16,.05,.05],(700,1500),{'pull+':1.15,'doctor':.95,'nest+':1.1,'eggs':1.15,'knock+':1.3,'stairs':1.2,'kiss':1.15,'ask':.95,'end+':1.55},[(k,S['stairs']['start']-.1,.6)],seed=150,lp=1500,wl=.42,buzz=(74,22))
