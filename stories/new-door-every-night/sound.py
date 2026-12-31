from bedx import *
# old organ pipe with a leak (C, E flat, G flat, D flat) and house timbers; three knocks, twice in the story
r=np.random.default_rng(6)
def kn(f):
    u=np.arange(int(.9*SR))/SR; y=0*u
    for q in (0,.24,.48): v=(u-q).clip(0); y=y+(u>=q)*(np.sin(2*np.pi*f*v)+.6*np.sin(2*np.pi*f*2.3*v)+.3*r.normal(0,1,len(u))*np.exp(-v*90))*np.exp(-v*24)
    return y
bed([(261.6,1,.05,.0006),(262.9,.8,.08,.0006),(311.1,.55,.07,.0008),(370,.5,.09,.0008),(554.4,.16,.1,.001),(130.8,.4,.04,.0005)],[1,.55,.25,.3,.08,.1],(380,700),{'solid+':1.1,'knock':.85,'knock+':1.25,'nail':1,'close+':1.2,'none+':.6,'relief':.8,'handle':1.05,'chest+':1.35,'end+':1.5},[(kn(190),S['knock']['punch']-.95,1.5),(kn(140),S['end']['punch']-.52,.8)],seed=60,buzz=(60,19))
