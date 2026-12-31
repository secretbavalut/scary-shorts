from bedx import *
# clarinets very low in the dusk (E, G, B flat, D sharp) and crickets that are not quite crickets
u=np.arange(int(1.1*SR))/SR; cut=bp(np.random.default_rng(3).normal(0,1,len(u)),350,2200)*np.exp(-((u-.35)/.22)**2); cut/=cut.std()
bed([(329.6,1,.07,.0016),(331.0,.6,.05,.001),(392,.6,.10,.002),(466.2,.5,.08,.0015),(311.1,.5,.12,.001),(164.8,.5,.06,.001)],[1,0,.45,0,.2,0,.08],(500,800),{'gran':1.1,'knife':.95,'teeth+':1.3,'phone':1,'back':1.15,'miss+':1.25,'safe':.9,'stem+':1.4,'end+':1.5},[(cut,S['knife']['start']+.55,.9)],seed=12)
