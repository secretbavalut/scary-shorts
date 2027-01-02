from bedx import *
# bowed bronze (D, E flat, A flat, B), metal partials that are not harmonic; a dull hammer-on-metal note when something turns
def clang(f=410,l=1.3): u=np.arange(int(l*SR))/SR; return sum(g*np.sin(2*np.pi*f*k*u+k)*np.exp(-u*d) for k,g,d in ((1,1,3.5),(1.52,.7,4.5),(2.31,.6,6),(3.44,.35,9),(5.1,.2,16)))*np.minimum(1,u*600)
r=np.random.default_rng(9)
def crack(): u=np.arange(int(.05*SR))/SR; return bp(r.normal(0,1,len(u)),900,3200)*np.exp(-u*90)*3
ev=[(clang(),S['stubble']['punch']-.05,.7),(clang(360),S['warm']['punch']-.05,.6),(clang(300),S['last']['start']-.15,.8),(clang(270),S['end']['punch']-.4,.9)]+[(crack(),S['knee']['punch']-.35+t_,1.3) for t_ in (0,.07,.19,.26)]+[(crack(),S['stretch']['start']+t_,1.1) for t_ in (.05,.17,.24,.42,.6)]
bed([(293.7,1,.04,.0012),(295.2,.6,.07,.001),(311.1,.4,.05,.0012),(415.3,.5,.08,.0014),(493.9,.28,.06,.0012),(146.8,.45,.03,.0008),(447,.18,.11,.002)],[1,.3,.16,.3,.06,.14],(500,1700),{'mayor':.9,'warm+':1.15,'knee+':1.15,'pigeon+':1.1,'names+':1.15,'last':1.0,'down':1.15,'still':1.0,'still+':1.25,'girl':.85,'end':.85,'end+':1.5},ev,seed=310,wl=.22,lp=1500,buzz=(96,13))
