from bedx import *
# muted strings with a dry rattle (C sharp, D, G, A flat); one long pull of tape at the very end
r=np.random.default_rng(77)
def rattle(f): u=np.arange(int(.09*SR))/SR; return (np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*2.76*u))*np.exp(-u*55)
def shake(at,n,g): return [(rattle(r.uniform(700,1250)),at+k*.085+r.uniform(-.02,.02),g*r.uniform(.5,1)) for k in range(n)]
u=np.arange(int(2.1*SR))/SR; crk=r.normal(0,1,len(u))*(.35+.65*(np.sin(2*np.pi*np.cumsum(np.interp(u,[0,1.2,2.1],[38,70,130]))/SR)>0)); tape=bp(crk,700,3800); tape=tape/tape.std()*np.interp(u,[0,.05,1.4,1.5,1.6,2.1],[0,.7,1,.35,1,1.1])
ev=shake(S['mail']['punch'],6,1.5)+shake(S['rib']['start']+.1,4,1.0)+shake(S['labels']['start']+.2,5,1.0)+[(tape,S['end']['punch']-.45,.75)]
bed([(277.2,1,.05,.0016),(278.9,.6,.07,.0012),(293.7,.45,.06,.0014),(392,.5,.08,.0018),(415.3,.3,.1,.0014),(207.7,.5,.05,.001),(138.6,.35,.03,.0008)],[1,.6,.3,.34,.14,.1,.05],(260,800),{'finger+':1.1,'xray+':1.2,'cops':.9,'lab+':1.2,'pile+':1.1,'address+':1.25,'base':.85,'labels':1.05,'skull+':1.3,'end':.85,'end+':1.4},ev,seed=142,wl=.25,lp=1250,buzz=(88,18))
