from bedx import *
# piano strings rubbed, never struck (D, E flat, A, C sharp); one bad cluster when the lid bites
u=np.arange(int(1.6*SR))/SR; k=sum(np.sin(2*np.pi*f*u*(1+.0004*n))/n*np.exp(-u*(2.2+.9*n)) for f in (220,233.1,277.2,311.1,155.6) for n in range(1,8)); k/=np.abs(k).max()
bed([(293.7,1,.06,.0008),(294.9,.8,.05,.0008),(311.1,.5,.08,.001),(440,.4,.09,.001),(277.2,.45,.07,.001),(146.8,.5,.04,.0006)],[1,.55,.35,.28,.2,.12,.1],(420,900),{'tooth+':1.15,'tuner':.95,'bite+':1.25,'voice+':1.2,'gap+':1.15,'match+':1.2,'axe':1,'tongue+':1.3,'scream+':.7,'end':1.0,'end+':1.6},[(k,S['bite']['punch']-.05,1.6)],seed=160,wl=.15,buzz=(62,25))
