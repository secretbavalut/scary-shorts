from bedx import *
# hollow reeds, minor second under a tritone (E flat, E, A, B flat); one tiny cage bell, heard at the start and explained at the end
def bell(f=2350): u=np.arange(int(1.5*SR))/SR; return sum(g*np.sin(2*np.pi*f*k*u)*np.exp(-u*d) for k,g,d in ((1,1,3.2),(2.01,.5,5),(2.76,.45,7),(4.1,.2,11)))*np.minimum(1,u*900)
ev=[(bell(),S['say']['start']+.12,.35),(bell(),S['copy']['start']-.25,.4),(bell(),S['phone']['punch']-.1,.35),(bell(),S['mirror']['punch']-.35,1.0),(bell(),S['mirror']['punch']+1.25,.6),(bell(),S['end']['punch']-.35,.45)]
bed([(311.1,1,.05,.0016),(312.6,.6,.08,.0012),(329.6,.42,.06,.0014),(440,.5,.07,.0018),(466.2,.26,.09,.0014),(233.1,.45,.05,.001),(155.6,.35,.03,.0008)],[1,.12,.5,.08,.26,.04,.1],(300,1100),{'joke+':1.15,'shop':.9,'chest':1.05,'chest+':1.2,'small':.9,'phone+':1.15,'cry+':1.2,'voice':.95,'mirror':.85,'mirror+':1.3,'end':.9,'end+':1.5},ev,seed=203,wl=.3,lp=1400,buzz=(64,16))
