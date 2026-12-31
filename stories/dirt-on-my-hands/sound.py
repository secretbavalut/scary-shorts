from bedx import *
# bassoon and a loose string (B flat, C flat, E, A), earth being moved once
r=np.random.default_rng(12); u=np.arange(int(1.7*SR))/SR; k=bp(r.normal(0,1,len(u)),240,2400)*sum(np.exp(-((u-c)/.10)**2)*g for c,g in ((.2,1),(.6,.7),(1.05,1),(1.4,.6))); k/=k.std()
bed([(233.1,1,.05,.002),(234.2,.6,.07,.0018),(246.9,.45,.06,.0016),(329.6,.55,.09,.002),(440,.22,.1,.0022),(116.5,.45,.03,.001)],[1,.55,.5,.3,.22,.1,.06],(300,700),{'rope+':1.15,'teeth+':1.3,'camera':.95,'never':.8,'moves':1.05,'climb+':1.3,'in':1.1,'end':.9,'end+':1.5},[(k,S['moves']['start']-.2,.6)],seed=130,lp=1150,buzz=(68,16))
