from bedx import *
# low brass and a ticking that is really a pulse (D flat, G, A flat, D); it slows down with the story and almost stops at the end
u=np.arange(int(.5*SR))/SR; th=lambda f,d:np.sin(2*np.pi*np.cumsum(np.interp(u,[0,.06,.5],[f*1.7,f,f*.8]))/SR)*np.exp(-u*d); b=th(105,16)+.5*th(210,24)+.22*th(420,40); b=b/np.abs(b).max()
Ts=[]; a=.4; rate=[(0,1.0),(S['slow']['start'],.55),(S['sleep']['start'],1.35),(S['stop']['start'],.95),(S['fix']['start'],1.0),(S['key']['start'],1.15),(S['end']['start'],1.5)]
while a<D-1.2:
    g=[v for s,v in rate if s<=a][-1]; skip=S['stop']['punch']-1.0<a<S['stop']['punch']+.3
    if not skip: Ts+=[(b,a,1.3),(b,a+.24*min(1,g),.8)]
    a+=g
bed([(277.2,1,.06,.0012),(278.5,.6,.05,.001),(392,.55,.08,.0014),(415.3,.4,.1,.0012),(293.7,.4,.07,.001),(138.6,.45,.04,.0008)],[1,.5,.35,.2,.14,.08],(320,620),{'open+':1.1,'heart':1.25,'stop+':.9,'again+':1.2,'fix+':1.15,'key':1.2,'end+':1.5},Ts,seed=120,wl=.2,buzz=(64,12))
