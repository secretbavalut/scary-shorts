from bedx import *
# foghorn far away and bowed steel (F, G flat, B, E), hull water; the same muffled ringtone three times
def rg(cut):
    u=np.arange(int(1.1*SR))/SR; y=sum(np.sin(2*np.pi*f*u)*(((u*8).astype(int)%4)==k) for k,f in enumerate((880,1108,1318,1108)))*((u%.55)<.5); y=y+.3*np.sign(y)*abs(y); return sosfilt(butter(2,cut,'low',fs=SR,output='sos'),y)
bed([(349.2,1,.05,.001),(350.8,.7,.07,.001),(370,.45,.1,.0014),(246.9,.8,.06,.001),(329.6,.4,.09,.0012),(174.6,.5,.03,.0006)],[1,.5,.2,.26,.1,.07],(260,640),{'knife+':1.05,'pocket+':1.15,'voice+':1.25,'line':1.0,'face+':1.4,'fall+':1.2,'dark':.85,'end+':1.5},[(rg(1500),S['ring']['punch']-.45,.55),(rg(900),S['call']['punch']-.2,.5)],seed=81,wl=.5,buzz=(75,25))
