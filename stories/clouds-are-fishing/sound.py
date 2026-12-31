from bedx import *
# a long wire in high wind (A, C, E flat, B) and a fishing reel, once, when the dog goes up
u=np.arange(int(1.2*SR))/SR; r=np.random.default_rng(4); k=(np.sin(2*np.pi*np.cumsum(np.interp(u,[0,.4,1.2],[16,46,60]))/SR)>.75)*r.normal(0,1,len(u)); k=bp(k,900,4200)*np.interp(u,[0,.05,.9,1.2],[0,1,.8,0]); k/=k.std()
bed([(440,1,.04,.0016),(441.8,.6,.06,.0014),(523.3,.45,.09,.002),(311.1,.7,.07,.0016),(493.9,.25,.11,.002),(220,.5,.03,.001)],[1,.3,.24,.12,.06],(520,1100),{'up+':1.2,'police':.95,'shoes':1.1,'learn+':1.3,'inside':.85,'knock':1,'wife+':1.05,'line':1.2,'end':1.1,'end+':1.5},[(k,S['up']['punch']-.30,.5)],seed=111,lp=1500,wl=.5,buzz=(76,20))
