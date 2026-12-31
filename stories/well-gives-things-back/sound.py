from bedx import *
# water glass and a slow accordion breath (E flat, F, A, D), drops falling somewhere; barking from deep down
r=np.random.default_rng(9); u=np.arange(int(.9*SR))/SR; b=0*u
for t0 in (.05,.42): e=np.where(u>t0,np.exp(-(u-t0)*16)*np.minimum(1,np.maximum(0,(u-t0))*80),0); f=np.where(u>t0,420-500*(u-t0),300).clip(180); b=b+e*(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))+.8*r.normal(0,1,len(u)))
b=bp(b,200,1100); rv=np.convolve(b,np.exp(-np.arange(int(.25*SR))/SR*14)*r.normal(0,1,int(.25*SR)),'full')[:len(b)]; b=b/b.std()+.8*rv/rv.std()
bed([(311.1,1,.07,.0012),(312.6,.6,.05,.001),(349.2,.6,.09,.0014),(440,.45,.08,.001),(293.7,.5,.11,.0012),(155.6,.5,.04,.0008)],[1,.35,.12,.2,.05],(500,900),{'ticks+':1.1,'dog':1,'teeth+':1.35,'eat':.95,'bark+':.8,'man+':1.25,'scream+':1.35,'think':.95,'end+':1.5},[(b,S['bark']['punch']-.40,.35)],seed=51,buzz=(70,21))
