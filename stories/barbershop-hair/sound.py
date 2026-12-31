from bedx import *
# barbershop chord gone wrong (B flat, D, E, A) hummed by low voices, and one snip that rings too long
r=np.random.default_rng(7); u=np.arange(int(.7*SR))/SR; s=0*u
for q in (0,.10): v=(u-q).clip(0); s=s+(u>=q)*(bp(r.normal(0,1,len(u)),2500,7000)*np.exp(-v*60)*1.2+.25*np.sin(2*np.pi*3150*v)*np.exp(-v*12))
bed([(233.1,1,.06,.0035),(234.4,.7,.09,.003),(293.7,.7,.07,.0035),(329.6,.55,.08,.004),(440,.25,.11,.004),(116.5,.4,.05,.002)],[1,.6,.42,.3,.12,.06,.04],(480,760),{'long+':1.1,'eye+':1.15,'mirror':.95,'chair+':1.25,'man+':1.2,'voice':1.3,'trim':1,'blood+':1.4,'done':1.1,'end+':1.5},[(s,S['blood']['punch']-.22,1.1)],seed=71,lp=1100,wl=.2,buzz=(84,22))
