from bedx import *
# plucked harp left to ring and a purr underneath (D, F, A flat, G); one meow
u=np.arange(int(.9*SR))/SR; f=np.interp(u,[0,.18,.55,.9],[420,720,640,380]); ph=2*np.pi*np.cumsum(f)/SR; m=sum(np.sin(k*ph)*a for k,a in ((1,1),(2,.7),(3,.45),(4,.3),(5,.15)))*np.interp(u,[0,.08,.6,.9],[0,1,.7,0]); m=bp(m,350,2600); m/=m.std()
bed([(293.7,1,.07,.0012),(295.1,.6,.05,.001),(349.2,.6,.09,.0014),(415.3,.45,.08,.0012),(392,.35,.11,.0014),(146.8,.5,.04,.0008)],[1,.45,.2,.22,.08],(240,520),{'name+':1.2,'doctor':.95,'phone+':1.15,'scream+':1.2,'floor':1.05,'bowl':.95,'pat':1.1,'end+':1.5},[(m,S['scream']['punch']-.42,.6)],seed=101,wl=.45,buzz=(70,26))
