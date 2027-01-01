from bedx import *
# bowed glass over slow surf (A, B flat, E, F sharp); dry claw steps when something walks sideways
r=np.random.default_rng(41)
def tick(f,g=1.): u=np.arange(int(.07*SR))/SR; y=bp(r.normal(0,1,len(u)),f*.7,f*1.5); return g*y/np.abs(y).max()*np.exp(-u*70)+.5*g*np.sin(2*np.pi*f*.5*u)*np.exp(-u*60)
def walk(t0,t1,step,g): return [(tick(r.uniform(900,2000)),t0+k*step+j*.045+r.uniform(-.008,.008),g*r.uniform(.6,1)) for k in range(int((t1-t0)/step)) for j in range(4)]
ev=walk(S['shells']['start']+.1,S['cup']['start']-.1,.42,1.1)+walk(S['tracks']['punch'],S['wave']['start']-.2,.40,1.3)+walk(S['side']['start']+.3,S['town']['start']-.1,.38,1.5)+walk(S['town']['start'],S['skin']['start']-.3,.33,1.4)+walk(S['end']['punch']-.5,D-.6,.30,1.6)
bed([(220,1,.05,.0014),(221.3,.6,.08,.0012),(233.1,.5,.06,.001),(329.6,.6,.07,.0016),(370,.32,.1,.0018),(440,.2,.09,.002),(110,.4,.04,.0008)],[1,.4,.5,.18,.2,.06],(350,1500),{'car+':1.2,'empty+':1.25,'seam':1.1,'side+':1.2,'skin':.95,'sea':1.15,'end':.95,'end+':1.5},ev,seed=141,wl=.55,lp=1300,buzz=(72,14))
