from bedx import *
# refrigerator hum and glass harmonica (F sharp, A, C, F), a dry rustle of legs; one hiss
r=np.random.default_rng(8); u=np.arange(int(1.0*SR))/SR; h=bp(r.normal(0,1,len(u)),1500,6500)*np.minimum(1,u*8)*np.minimum(1,(1.0-u)*6); h/=h.std()
v=np.arange(int(.9*SR))/SR; buzzp=np.sin(2*np.pi*180*v)*np.sign(np.sin(2*np.pi*360*v))*((v<.32)|(v>.52)); buzzp=bp(buzzp,150,1200)
bed([(370,1,.06,.0008),(371.6,.7,.04,.0008),(440,.5,.09,.001),(523.3,.4,.07,.001),(349.2,.5,.11,.0008),(185,.4,.05,.0005)],[1,.18,.1,.3,0,.12],(900,1900),{'word2+':1.15,'word3+':1.25,'call':1,'man+':1.25,'sleep':.85,'few':1,'never':1.35,'ring':1.0,'sorry+':1.2,'end+':1.5},[(h,S['spray']['start']-.15,.5),(h,S['end']['end']-1.45,.8)],seed=21,lp=1700,wl=.22,buzz=(66,27))
