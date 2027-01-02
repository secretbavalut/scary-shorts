from bedx import *
# warm low strings that swell like breathing (F sharp, G, C sharp, E); a soft double heartbeat when the road has a pulse, and again at the end
def beat(f=92): u=np.arange(int(.22*SR))/SR; return (np.sin(2*np.pi*f*u*(1-.5*u))+.55*np.sin(2*np.pi*f*2.6*u)+.3*np.sin(2*np.pi*f*4.1*u))*np.exp(-u*17)*np.minimum(1,u*300)
def heart(t0,t1,step,g): return [(beat(),t0+k*step+d,g*(1 if d==0 else .7)) for k in range(int((t1-t0)/step)) for d in (0,.2)]
ev=heart(S['door']['punch'],S['tower']['start']-.1,.95,1.9)+heart(S['fold']['punch'],S['open']['start'],.9,1.7)+heart(S['lights']['start'],D-.7,.85,1.9)
bed([(370,1,.05,.0016),(371.4,.6,.07,.0014),(392,.4,.06,.0016),(277.2,.55,.05,.0014),(329.6,.4,.08,.0018),(185,.5,.04,.001),(554.4,.16,.09,.002)],[1,.5,.34,.2,.14,.08,.05],(220,750),{'line+':1.1,'nobody':.85,'hall':.9,'nine+':1.1,'door+':1.15,'pulse':.95,'lines':.9,'lines+':1.3,'fold+':1.2,'open':.9,'end':.9,'end+':1.45},ev,seed=415,wl=.3,lp=1150,buzz=(72,17))
