from bedx import *
# compressor hum and a cheerful chord gone sour (A, C sharp, G, B flat), wrapper tearing overhead once
r=np.random.default_rng(31); u=np.arange(int(1.5*SR))/SR; k=bp(r.normal(0,1,len(u)),1200,6500)*(r.random(len(u))>.6)*np.interp(u,[0,.2,.5,.7,1.1,1.5],[0,1,.35,1,.6,0]); k/=k.std()
bed([(220,1,.04,.0004),(221.3,.8,.05,.0004),(277.2,.6,.08,.0008),(392,.45,.07,.001),(466.2,.3,.1,.001),(110,.5,.03,.0003)],[1,.3,.4,.12,.22,.06,.12],(260,480),{'laugh':1.05,'eye+':1.25,'boss':.95,'cheap':1.1,'night':.8,'hum+':1.15,'name+':1.2,'who':.9,'dark':1.1,'up+':1.35,'end+':1.6},[(k,S['dark']['start']-.35,.45)],seed=180,lp=1300,wl=.3,buzz=(100,14))
