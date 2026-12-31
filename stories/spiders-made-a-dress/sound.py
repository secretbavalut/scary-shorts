from bedx import *
# a music box spring that never plays: high thin strings (G, A flat, D, F sharp) over a low viola; one creak on the stairs
u=np.arange(int(1.3*SR))/SR; f=150+90*np.sin(2.1*u)+30*np.sin(19*u); k=sum(np.sin(2*np.pi*np.cumsum(f)*(h+1)/SR)/(h+1) for h in range(9))*(.4+.6*(np.sin(2*np.pi*23*u*(1+.2*u))>0))*np.sin(np.pi*u/1.3); k=bp(k,200,2600); k/=k.std()
bed([(392,1,.08,.0024),(415.3,.55,.06,.002),(293.7,.8,.05,.0018),(370,.5,.11,.002),(587.3,.18,.09,.003),(146.8,.4,.04,.001)],[1,.5,.33,.2,.14,.1],(600,1000),{'veil':1.05,'sleeve+':1.3,'trunk':.95,'baby':1.15,'ring2+':1.2,'door':1,'guests':1.2,'music':.9,'steps+':1.35,'end+':1.55},[(k,S['music']['punch']-.1,.7)],seed=33,wl=.25,buzz=(95,24))
