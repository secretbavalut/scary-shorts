import sys; from ink import *
WAX='#e2a83a'; WAX2='#f4cf6a'; COMB='#b8741c'; HON='#ffbe3c'; CRM='#d8cda8'; BARN='#7a2c26'; SKIN='#c79a72'; GRN='#3c5238'; WOOD='#7b5a38'
# ---------------- people ----------------
def curls(p,x,y,z,col='#2a1d18'):
    p.shape([(x-98*z,y+6*z),(x-112*z,y-40*z),(x-104*z,y-100*z),(x-70*z,y-150*z),(x,y-168*z),(x+70*z,y-150*z),(x+104*z,y-100*z),(x+112*z,y-40*z),(x+98*z,y+6*z),(x+80*z,y-60*z),(x+40*z,y-84*z),(x,y-72*z),(x-40*z,y-88*z),(x-80*z,y-60*z)],col,lw=7*z,hatch=14,rim='#8a6a4a')
    for i in range(9): a=math.pi*(1.05+.9*i/8); X,Y=x+math.cos(a)*88*z,y-50*z+math.sin(a)*90*z; p.line([(X-13*z,Y+8*z),(X-12*z,Y-12*z),(X+10*z,Y-13*z),(X+13*z,Y+4*z),(X+1*z,Y+8*z)],5*z)
def strawhat(p,x,y,z,veil=True):
    """wide beekeeper hat, net thrown back over the brim"""
    if veil: p.shape([(x-170*z,y-70*z),(x-196*z,y+40*z),(x-176*z,y+190*z),(x-120*z,y+170*z),(x-112*z,y-40*z)],'#4a5148',lw=5*z,hatch=26,sa=.2); p.shape([(x+170*z,y-70*z),(x+196*z,y+40*z),(x+176*z,y+190*z),(x+120*z,y+170*z),(x+112*z,y-40*z)],'#4a5148',lw=5*z,hatch=26,sa=.2)
    p.shape([(x-206*z,y-70*z),(x-110*z,y-104*z),(x+110*z,y-104*z),(x+206*z,y-70*z),(x+100*z,y-48*z),(x-100*z,y-48*z)],'#c9a45a',lw=8*z,shade=(6*z,-12*z),rim='#f2d890'); p.shape([(x-104*z,y-88*z),(x-92*z,y-178*z),(x-40*z,y-204*z),(x+40*z,y-204*z),(x+92*z,y-178*z),(x+104*z,y-88*z),(x,y-74*z)],'#c9a45a',lw=8*z,shade=(22*z,6*z),rim='#f2d890'); p.shape([(x-104*z,y-88*z),(x-101*z,y-122*z),(x,y-108*z),(x+101*z,y-122*z),(x+104*z,y-88*z),(x,y-74*z)],BARN,lw=6*z,shade=None)
    for j in range(4): p.line([(x-86*z,y-(140+j*14)*z),(x,y-(130+j*15)*z),(x+86*z,y-(140+j*14)*z)],3*z,a=.6)
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,hat=True,body=True,**k):
    if body: p.coat(x,y+138*z,z,CRM,lapel=False,hands=k.pop('hands',SKIN),rim='#fff2c4',**k); p.line([(x,y+190*z),(x+3*z,y+700*z)],8*z); p.shape([(x-90*z,y+132*z),(x+90*z,y+132*z),(x+108*z,y+190*z),(x,y+214*z),(x-108*z,y+190*z)],'#b9ad86',lw=7*z)
    p.head(x,y,z,SKIN,'#2a1d18','bare',look,mouth,brow); curls(p,x,y,z)
    p.shape([(x-40*z,y+72*z),(x-14*z,y+58*z),(x,y+64*z),(x+14*z,y+58*z),(x+40*z,y+72*z),(x+20*z,y+76*z),(x,y+72*z),(x-20*z,y+76*z)],'#2a1d18',lw=4*z,shade=None)
    if hat: strawhat(p,x,y,z)
def meback(p,x,y,z,h=1200,**k):
    p.coat(x,y+138*z,z,CRM,lapel=False,hands='#8a6a3a',rim='#fff2c4',h=h,**k); p.shape([(x-120*z,y-60*z),(x+120*z,y-60*z),(x+150*z,y+190*z),(x+60*z,y+226*z),(x-60*z,y+226*z),(x-150*z,y+190*z)],'#4a5148',lw=7*z,hatch=50,rim='#8a9880')
    for j in range(5): p.line([(x-(124+j*5)*z,y+(-10+j*42)*z),(x,y+(8+j*44)*z),(x+(124+j*5)*z,y+(-10+j*42)*z)],3*z,a=.6)
    strawhat(p,x,y,z,False)
def cells(p,x0,y0,x1,y1,s,col='#8a4e10',a=1,w=None,fillp=.0):
    """honeycomb lines"""
    j=0; y=y0
    while y<y1:
        x=x0+(s*.87 if j%2 else 0)
        while x<x1:
            H_=[(x+math.sin(k*math.pi/3)*s*.93,y+math.cos(k*math.pi/3)*s*.93) for k in range(7)]
            if p.r.uniform(0,1)<fillp: p.path(np.array(H_[:-1])); fill(p.c,('#ffd866','#6a3a0c','#f0a52a')[int(p.r.integers(0,3))],.75)
            p.line(H_,w or max(2.5,s*.13),smooth_=False,col=col,a=a,taper=False,wob=.6); x+=s*1.74
        y+=s*1.5; j+=1
def drips(p,x0,x1,y,z,n=6,col=WAX2):
    for i in range(n): X=lerp(x0,x1,(i+.5)/n)+p.r.uniform(-8,8)*z; l=p.r.uniform(40,170)*z; p.shape([(X-15*z,y-10*z),(X+15*z,y-10*z),(X+9*z,y+l*.6),(X+14*z,y+l),(X,y+l+16*z),(X-14*z,y+l),(X-9*z,y+l*.6)],col,lw=5*z,shade=(5*z,0),rim='#fff0b0')
def waxface(p,x,y,z,open_=False,grin=0,look=(0,0),neck=True):
    """the man the bees made; y = eye line"""
    c=p.c
    if neck: p.shape([(x-46*z,y+100*z),(x+46*z,y+100*z),(x+62*z,y+240*z),(x+190*z,y+300*z),(x+210*z,y+900*z),(x-210*z,y+900*z),(x-190*z,y+300*z),(x-62*z,y+240*z)],WAX,lw=8*z,shade=(34*z,8*z),hatch=20,rim='#fff0b0',inner=lambda c:cells(p,x-220*z,y+280*z,x+220*z,y+900*z,30*z,a=.6))
    for i in (-1,1): p.oval(x+i*92*z,y+16*z,19*z,34*z,WAX,lw=6*z)
    F=[(x-88*z,y-50*z),(x-78*z,y-116*z),(x-34*z,y-150*z),(x+34*z,y-150*z),(x+78*z,y-116*z),(x+88*z,y-50*z),(x+84*z,y+44*z),(x+60*z,y+112*z),(x+20*z,y+148*z),(x-20*z,y+148*z),(x-60*z,y+112*z),(x-84*z,y+44*z)]
    def inn(c):
        c.save(); c.rectangle(x-120*z,y-170*z,240*z,95*z); c.clip(); cells(p,x-110*z,y-160*z,x+110*z,y-60*z,17*z,a=.8,fillp=.2); c.restore()
        c.save(); c.rectangle(x+46*z,y-40*z,70*z,200*z); c.clip(); cells(p,x+40*z,y-40*z,x+110*z,y+160*z,15*z,a=.7,fillp=.15); c.restore(); glow(c,x-40*z,y+20*z,90*z,'#fff2b8',.4)
    p.shape(F,WAX,shade=(26*z,10*z),lw=9*z,rim='#fff4c0',inner=inn); p.line([(x+4*z,y+2*z),(x+18*z,y+46*z),(x-7*z,y+55*z)],6*z)
    for i in (-1,1):
        if open_:
            p.oval(x+i*37*z,y,35*z,37*z,'#4a2606',lw=6*z,shade=None)
        else:
            p.oval(x+i*37*z,y+2*z,32*z,24*z,WAX2,lw=5*z,shade=(3*z,-6*z)); p.line([(x+(i*37-34)*z,y+4*z),(x+i*37*z,y+20*z),(x+(i*37+34)*z,y+4*z)],8*z); [p.line([(x+(i*37+q*11)*z,y+(17-abs(q)*4)*z),(x+(i*37+q*13)*z,y+(28-abs(q)*4)*z)],4*z) for q in (-2,-1,0,1,2)]
        p.line([(x+i*66*z,y-42*z),(x+i*38*z,y-54*z),(x+i*12*z,y-44*z)],8*z,col='#8a4e10')
    if open_: p.eyes(x,y,z,look,r=26,pr=4,gap=37)
    if grin:
        w=150*grin*z; f=lambda t:y+92*z-34*grin*z*(2*t-1)**2; h=lambda t:(5+24*(1-(2*t-1)**2))*z; X=lambda t:x-w/2+w*t; U=np.linspace(0,1,9)
        def m(c):
            c.set_source_rgba(*rgb('#2a1204')); c.paint(); n=12
            for i in range(n):
                t=(i+.5)/n; b=w/n*.46; [p.shape([(X(t)-b,f(t)+s*h(t)*1.1),(X(t)+b,f(t)+s*h(t)*1.1),(X(t)+b*.8,f(t)+s*2*z),(X(t)-b*.8,f(t)+s*2*z)],'#ffe9a0',smooth_=False,lw=2.6*z,shade=(2*z,0),sa=.3) for s in (-1,1)]
        p.shape([(X(t),f(t)-h(t)) for t in U]+[(X(t),f(t)+h(t)) for t in U[::-1]],'#2a1204',inner=m,shade=None,lw=7*z)
    else: p.line([(x-34*z,y+92*z),(x-8*z,y+86*z),(x+10*z,y+88*z),(x+36*z,y+92*z)],8*z); p.line([(x-16*z,y+106*z),(x+16*z,y+106*z)],4*z)
def bee(p,x,y,z,rot=0):
    c=p.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z)
    for i in (-1,1): p.shape([(0,-8),(i*10-14,-46),(i*18+2,-58),(i*14+12,-34)],'#dfe6df',lw=3.4,shade=None)
    p.oval(0,0,32,19,HON,lw=5,shade=(4,6)); [p.line([(a,-16),(a+3,0),(a,16)],7,taper=False) for a in (-12,2,15)]; p.oval(-32,0,12,12,'#1c1410',lw=3,shade=None); c.restore()
def swarm(p,x0,x1,y0,y1,n,z=.6):
    for _ in range(n): bee(p,p.r.uniform(x0,x1),p.r.uniform(y0,y1),z*p.r.uniform(.6,1.2),p.r.uniform(-.8,.8))
SPR=None
def bees(seed,n=9,box=(0,1080,250,1100),z=.62):
    """bees that really fly: small sprites pasted over the finished drawing"""
    r=np.random.default_rng(seed); global SPR
    if SPR is None:
        SPR=[]
        for f in (1,-1):
            for a in (-.35,.25):
                s=cairo.ImageSurface(cairo.FORMAT_ARGB32,96,96); c=cairo.Context(s); q=Pen(c,5); c.translate(48,56); c.scale(f,1); bee(q,0,0,.9,a); s.flush(); SPR.append(np.frombuffer(s.get_data(),np.uint8).reshape(96,96,4).copy())
    P=[(r.uniform(*box[:2]),r.uniform(*box[2:]),r.uniform(50,190),r.uniform(1.6,3.4),r.uniform(0,6),r.uniform(.6,1.25)*z/.62) for _ in range(n)]
    def live(img,t,p):
        img=img.copy()
        for x,y,a,w,ph,k in P:
            X=x+a*math.sin(w*t+ph)+14*math.sin(17*t+ph); Y=y+a*.5*math.sin(w*1.7*t+ph*2)+10*math.sin(23*t+ph*3); d=math.cos(w*t+ph)>0; s=SPR[(2 if not d else 0)^2 | (int(t*15+ph)%2)] ; m=int(96*k); s=cv2.resize(s,(m,m),interpolation=cv2.INTER_AREA); X,Y=int(X-m/2),int(Y-m/2)
            if X<0 or Y<0 or X+m>=W or Y+m>=H: continue
            R=img[Y:Y+m,X:X+m,:3]; img[Y:Y+m,X:X+m,:3]=cv2.add(cv2.multiply(R,cv2.merge([255-s[:,:,3]]*3),scale=1/255),s[:,:,:3])
        return img
    return live
# ---------------- things and places ----------------
def hivebox(p,x,y,w,h,col,n=1):
    p.box(x-w/2,y,w,h,col,lw=10,shade=(w*.14,0),hatch=14,rim='#e8e0c0'); p.box(x-w*.13,y+h*.26,w*.26,h*.2,'#1d1a18',lw=6,shade=None); [p.line([(x-w/2+10,y+h*k),(x+w/2-10,y+h*k)],3,a=.45,smooth_=False) for k in (.33,.66)]
def hive(p,x,y,z,n=3,lid=0):
    """painted wooden hive, y = ground"""
    c=p.c; W0=360*z; hh=190*z
    for i in (-1,1): p.box(x+i*130*z-20*z,y-70*z,40*z,80*z,'#4a3422',lw=8*z)
    p.box(x-210*z,y-86*z,420*z,30*z,'#6b4a30',lw=8*z)
    for k in range(n): hivebox(p,x,y-86*z-(k+1)*hh,W0,hh,('#b9b48e','#6f8a86','#b9b48e','#8a5a4a')[k%4])
    p.shape([(x-140*z,y-86*z),(x-140*z,y-118*z),(x,y-132*z),(x+140*z,y-118*z),(x+140*z,y-86*z)],'#120c08',lw=7*z,shade=None,smooth_=False)
    top=y-86*z-n*hh; c.save(); c.translate(x+(150*z if lid else 0),top); c.rotate(lid); c.translate(-(150*z if lid else 0),0); p.shape([(-215*z,0),(-215*z,-46*z),(0,-74*z),(215*z,-46*z),(215*z,0)],'#8d9a98',smooth_=False,lw=10*z,hatch=8,rim='#dfe8e0'); c.restore(); return top
def tree(p,x,y,h,col=GRN):
    p.arm([(x,y+20),(x-10,y-h*.3),(x+8,y-h*.6)],[h*.13,h*.09,h*.07],'#33241a',lw=8,hatch=8); p.arm([(x-4,y-h*.36),(x+h*.12,y-h*.55)],[h*.06,h*.03],'#33241a',lw=6)
    p.foliage(x,y-h*.72,h*.34,h*.30,col,rim='#7d9a5e',leaves=18); [p.oval(x+a*h,y-h*.72+b*h,h*.026,h*.028,'#a8342a',lw=5) for a,b in ((-.2,.06),(.12,-.12),(.2,.12),(-.06,.17),(-.1,-.15))]
def orchard(seed,hor=1080,house=True,moon=(210,250)):
    L=Layer(.55); p=Pen(L.c,seed); c=L.c; p.sky('#141a35','#3f4668',hor=hor,clouds=5,tint='#3a4268',stars=50)
    if moon: glow(c,*moon,360,'#f2dfa0',.35); p.oval(*moon,80,80,'#efdfa6',lw=7,shade=(18,10))
    p.shape([(-B,hor+30),(-B,hor-90),(120,hor-160),(420,hor-80),(760,hor-190),(1100,hor-90),(1340,hor-150),(1340,hor+30)],'#26304a',lw=7,hatch=20)
    if house:
        x=760; y=hor-250; p.shape([(x-26,y+10),(x+40,y-90),(x+150,y-150),(x+260,y-90),(x+326,y+10)],'#2a2230',smooth_=False,lw=9,shade=(30,0)); p.box(x,y,300,260,BARN,lw=9,shade=(50,0)); [p.line([(x+30*k,y+4),(x+30*k,y+256)],3,a=.6,smooth_=False) for k in range(1,10)]; [(glow(c,X+34,Y+40,150,HON,.4),p.box(X,Y,68,80,'#ffd870',lw=7,shade=None),p.line([(X+34,Y),(X+34,Y+80)],5,smooth_=False)) for X,Y in ((x+40,y+50),(x+190,y+50))]; p.box(x+114,y+120,74,140,'#3a1a16',lw=7)
    [tree(p,x,hor+20+p.r.uniform(-10,30),p.r.uniform(300,430)) for x in (-120,120,420,1240)]
    vgrad(c,-B,hor+16,LW,LH,[(0,'#3d5038',1),(.3,'#2f4230',1),(1,'#1c2a20',1)]); p.line([(-B,hor+16),(W+B,hor+22)],7); 
    for j in range(14): p.grass(-B,W+B,hor+40+j*70,22,30+j*5)
    return L
def combwall(seed,s=46,lit=(540,780)):
    L=Layer(.9); p=Pen(L.c,seed); c=L.c; rect(c,-B,-B,LW,LH,COMB); glow(c,*lit,900,'#ffd050',.7); cells(p,-B,-B,W+B,H+B,s,'#5e310a',fillp=.34,w=8); glow(c,*lit,700,'#ffe58a',.18); return L,p
def frame_(p,x0,y0,x1,y1): [p.box(*b,WOOD,lw=11,hatch=12,rim='#c99a62') for b in ((x0,y0,x1-x0,66),(x0,y1-66,x1-x0,66),(x0,y0,66,y1-y0),(x1-66,y0,66,y1-y0),(x0-90,y0-10,x1-x0+180,50))]
def room(seed,col='#4c5a52',dado='#5a3c28'):
    L=Layer(.65); p=Pen(L.c,seed); c=L.c; rect(c,-B,-B,LW,LH,col); [p.line([(-B+i*76,-B),(-B+i*76,2200)],5,a=.6,smooth_=False,taper=False) for i in range(22)]
    p.box(-B,1200,LW,1000,dado,lw=10,hatch=20,shade=(0,16)); vgrad(c,-B,-B,LW,800,[(0,'#05080a',.75),(1,'#05080a',0)]); return L,p
def lamp(p,x,y,z=1): p.line([(x,-B),(x,y-80*z)],8,smooth_=False); glow(p.c,x,y,720*z,HON,.5); p.shape([(x-100*z,y),(x-40*z,y-90*z),(x+40*z,y-90*z),(x+100*z,y)],BARN,smooth_=False,lw=9*z,rim='#d8776a'); p.oval(x,y+6*z,30*z,26*z,'#fff0b0',lw=6*z,shade=None)
def glove(p,x,y,z,ang,mir): p.hand(x,y,z,'#c98a3a',ang,mir)
# ---------------- shots ----------------
def S_hive():
    A=orchard(1); M=Layer(1.0); p=Pen(M.c,2); c=M.c; glow(c,560,900,760,HON,.5); x=560; y0,y1=560,1390
    for i in (-1,1): p.box(x+i*190-26,1370,52,130,'#4a3422',lw=10)
    def inn(c):
        rect(c,0,0,W,H,COMB); glow(c,x,840,520,'#ffd860',.9); cells(p,280,540,860,1420,30,'#5e310a',fillp=.35,w=6); waxface(p,x,850,1.12); drips(p,330,800,y0+16,1,9)
    p.box(x-270,y0,540,y1-y0,COMB,lw=13,shade=None,inner=inn)
    for k,(yy,h) in enumerate(((y0,280),(y0+280,280),(y0+560,270))): [p.box(x+i*270-38,yy,76,h,('#b9b48e','#6f8a86','#b9b48e')[k],lw=10,shade=(12,0),hatch=6,rim='#e8e0c0') for i in (-1,1)]
    p.box(x-340,y1-6,680,46,'#6b4a30',lw=11); c.save(); c.translate(x+300,y0); c.rotate(.20); p.shape([(-660,0),(-660,-54),(-320,-92),(40,-54),(40,0)],'#8d9a98',smooth_=False,lw=12,hatch=12,rim='#dfe8e0'); c.restore()
    F=Layer(1.35); f=Pen(F.c,3); meback(f,90,1330,1.1); f.grass(-B,W+B,1960,50,130)
    return Shot([A,M,F],(1.0,1.14,20,-16,0,0),focus=(560,880),seed=1,punch=(1.6,560,870,1300),word_y=1500,live=bees(1,10))
def S_hand():
    A,p=combwall(4,50,(540,700)); M=Layer(1.0); q=Pen(M.c,5); frame_(q,60,200,1020,1420)
    q.shape([(350,1130),(420,1030),(560,1000),(700,1040),(740,1140),(660,1220),(440,1220)],WAX2,lw=11,shade=(16,16),hatch=10); q.arm([(550,1150),(545,1000),(540,860)],[210,160,140],WAX,lw=12,shade=(30,0),hatch=16,rim='#fff4c0',inner=lambda c:cells(q,440,900,680,1180,22,a=.6))
    q.hand(540,850,3.3,WAX,math.pi+.08,1,long=1.25); glow(M.c,470,620,300,'#fff2b8',.22); swarm(q,130,330,430,1000,5,.9); swarm(q,760,940,500,1200,5,.9); drips(q,130,950,262,1.1,9)
    F=Layer(1.25); f=Pen(F.c,6); [(f.arm([(540+i*820,1900),(540+i*640,1500),(540+i*510,1180)],[260,210,130],CRM,lw=11,rim='#fff2c4',hatch=12),glove(f,540+i*500,1190,1.9,math.pi-i*.2,i)) for i in (-1,1)]
    return Shot([A,M,F],(1.0,1.2,0,0,0,0),focus=(540,760),seed=2,word_y=1330,live=bees(2,5))
def ear(p,x,y,z):
    p.shape([(x-90*z,y+150*z),(x-120*z,y+10*z),(x-110*z,y-140*z),(x-20*z,y-220*z),(x+100*z,y-190*z),(x+150*z,y-70*z),(x+110*z,y+60*z),(x+40*z,y+150*z),(x-10*z,y+230*z),(x-70*z,y+220*z)],WAX,lw=13*z,shade=(26*z,14*z),hatch=16,rim='#fff4c0'); p.line([(x-70*z,y+40*z),(x-80*z,y-100*z),(x-10*z,y-170*z),(x+80*z,y-140*z),(x+104*z,y-50*z),(x+60*z,y+50*z),(x+10*z,y+120*z)],12*z); p.line([(x+40*z,y-90*z),(x-10*z,y-60*z),(x-20*z,y+20*z),(x+30*z,y+50*z)],11*z); p.oval(x-24*z,y+20*z,30*z,44*z,'#4a2606',lw=8*z,shade=None)
def S_ear():
    A,p=combwall(7,62,(540,760)); M=Layer(1.0); q=Pen(M.c,8); ear(q,540,770,1.75); bee(q,730,560,1.7,.5); bee(q,330,1110,1.5,-.4); return Shot([A,M],(1.05,1.25,0,0,0,0),focus=(540,780),seed=3,word_y=1360,live=bees(3,5))
def S_face():
    A,p=combwall(9,54,(540,760)); M=Layer(1.0); q=Pen(M.c,10); q.oval(540,790,400,480,'#c98a24',lw=11,shade=(30,30),hatch=40); waxface(q,540,760,2.25,neck=False); drips(q,250,830,420,1.4,5); bee(q,330,520,1.4,.3); bee(q,820,1010,1.5,-.6); return Shot([A,M],(1.0,1.16,0,0,0,0),focus=(540,780),seed=4,punch=(1.7,540,790,1400),word_y=1400,live=bees(4,6))
def S_neighbor():
    A=orchard(11,1000,False,(880,240)); M=Layer(1.0); p=Pen(M.c,12); x,y,z=520,790,1.4
    p.coat(x,y+138*z,z,'#5a4668',lapel=False,pattern='plaid',rim='#b9a0c8',hands=None,neck='#c09a78',arms=False); p.arm([(350,1100),(290,1330),(300,1560)],[150,126,100],'#5a4668',lw=11,rim='#b9a0c8',hatch=8); p.head(x,y,z,'#d2ab88','#c9c6bc','long',(8,3),'grit',-1,age=2); p.shape([(x-104*z,y+20*z),(x-116*z,y-70*z),(x-70*z,y-160*z),(x,y-184*z),(x+70*z,y-160*z),(x+116*z,y-70*z),(x+104*z,y+20*z),(x+84*z,y-66*z),(x,y-112*z),(x-84*z,y-66*z)],BARN,lw=8*z,hatch=16,rim='#d8776a'); [p.oval(x+a*z,y+b*z,7*z,7*z,CRM,lw=3,shade=None) for a,b in ((-80,-90),(-40,-138),(10,-150),(56,-134),(92,-80))]
    p.arm([(720,1150),(900,1180),(900,960)],[150,130,100],'#5a4668',lw=11,rim='#b9a0c8'); p.box(890,560,14,250,'#d8c08a',lw=6); p.hand(896,960,1.6,'#d2ab88',math.pi,1); glow(M.c,897,530,520,'#ffa53c',.6); p.shape([(897,420),(940,500),(925,570),(870,570),(855,500)],'#ff9a2c',lw=8,shade=None); p.shape([(897,480),(918,530),(908,568),(886,568),(876,530)],'#fff0a8',lw=4,shade=None)
    F=Layer(1.3); f=Pen(F.c,13); [f.shape([(x,1500),(x+45,1450),(x+90,1500),(x+90,2200),(x,2200)],'#8a8468',smooth_=False,lw=11,hatch=8,shade=(16,0)) for x in range(-230,1300,130)]; f.box(-B,1620,LW,56,'#8a8468',lw=10)
    return Shot([A,M,F],(1.02,1.12,16,-20,0,0),focus=(540,800),seed=5,word_y=1390)
def S_inspector():
    A,p=room(14,'#50606a','#46382c'); p.box(90,330,360,430,CRM,lw=10); text(A.c,'BEES',270,410,64,'HorrorWord','#3a2c20'); [p.line([(130,460+j*44),(410,456+j*44)],6,a=.7,smooth_=False) for j in range(6)]; p.box(700,300,300,470,'#26304a',lw=12,shade=None); p.line([(850,300),(850,770)],9,smooth_=False); p.oval(900,400,40,40,'#efdfa6',lw=5)
    M=Layer(1.0); q=Pen(M.c,15); lamp(q,540,180,1.0); x,y,z=560,800,1.4; q.coat(x,y+138*z,z,'#4a6a5a',shirt=CRM,tie=BARN,rim='#9ac8a8',hands=None,neck='#6f452c',arms=False); q.arm([(730,1100),(800,1330),(780,1560)],[150,126,100],'#4a6a5a',lw=11,rim='#9ac8a8',hatch=8); q.head(x,y,z,'#8a5a3c','#1a1414','bald',(-8,2),'smirk',-.3,age=1); [q.line([(x+i*33*z+math.cos(a)*34*z,y+math.sin(a)*34*z) for a in np.linspace(0,6.28,14)[:-1]],7*z,closed=True) for i in (-1,1)]; q.shape([(x-46*z,y+72*z),(x,y+56*z),(x+46*z,y+72*z),(x+52*z,y+92*z),(x,y+76*z),(x-52*z,y+92*z)],'#8d8a84',lw=5*z,hatch=6)
    q.arm([(330,1150),(190,1250),(190,1080)],[150,130,100],'#4a6a5a',lw=11,rim='#9ac8a8'); q.shape([(110,900),(250,860),(290,960),(230,1040),(120,1020)],WAX,lw=9,inner=lambda c:cells(q,100,850,300,1050,20)); q.hand(196,1090,1.6,'#8a5a3c',math.pi,1)
    F=Layer(1.35); f=Pen(F.c,16); f.shape([(-B,1520),(W+B,1490),(W+B,2200),(-B,2200)],WOOD,smooth_=False,lw=12,hatch=26,shade=(0,-26)); [(f.box(X,1400,120,150,HON,lw=9,shade=(16,0),rim='#fff0b0'),f.box(X-8,1370,136,40,'#8d9a98',lw=8)) for X in (700,850)]
    return Shot([A,M,F],(1.02,1.12,-16,18,0,0),focus=(560,830),seed=6,word_y=1330)
def S_prints():
    A,p=combwall(17,58,(540,700)); M=Layer(1.0); q=Pen(M.c,18); c=M.c; q.arm([(1300,1700),(1050,1330),(880,1130)],[110,96,84],'#3a2418',lw=12,rim='#a8744a'); q.oval(540,770,440,440,'#8d9a98',lw=13,shade=(20,20),rim='#eef4ea')
    def inn(c):
        rect(c,0,0,W,H,'#c98a24'); q.shape([(300,1300),(280,900),(310,640),(400,470),(540,410),(680,470),(770,640),(800,900),(780,1300)],WAX2,lw=12,shade=(40,14),rim='#fff8d0')
        for k in range(1,9): q.line([(540-k*27+q.r.uniform(-5,5),1240),(540-k*28,800),(540-k*24,700-k*17),(540,680-k*28),(540+k*24,700-k*17),(540+k*28,800),(540+k*27+q.r.uniform(-5,5),1240)],10,col='#7a4208',taper=False)
        q.line([(540,1200),(536,900),(520,760),(548,720),(566,780),(560,900)],10,col='#7a4208'); glow(c,420,560,260,'#ffffff',.25)
    q.oval(540,770,390,390,WAX,lw=10,shade=None,inner=inn); c.arc(540,770,350,3.6,4.4); c.set_source_rgba(1,1,1,.45); c.set_line_width(20); c.stroke(); F=Layer(1.3); f=Pen(F.c,19); f.arm([(1360,2000),(1150,1650),(1010,1420)],[260,190,130],CRM,lw=12,rim='#fff2c4'); [f.arm([(1090,1250+i*62),(1000,1210+i*58),(930,1260+i*52)],[70,64,50],SKIN,lw=9,shade=(4,8)) for i in range(3)]
    return Shot([A,M,F],(1.0,1.22,0,0,0,0),focus=(540,770),seed=7,word_y=1330)
def S_night():
    A=orchard(20,1120); M=Layer(1.0); p=Pen(M.c,21); c=M.c; top=hive(p,330,1480,1.25); glow(c,330,1100,620,HON,.35); glow(c,330,1360,240,'#ffe58a',.7)
    for k in range(4): r=300+k*95; p.line([(330+math.cos(a)*r,1130+math.sin(a)*r*.95) for a in np.linspace(-2.6,-.4,12)],9,col='#ffcf60',a=.55-.1*k)
    F=Layer(1.35); f=Pen(F.c,22); f.trunk(1060,190,col='#33241a',rim='#c99a4a'); f.foliage(980,60,420,210,'#2c3f2b',rim='#7d9a5e'); f.grass(-B,W+B,1960,60,150); return Shot([A,M,F],(1.0,1.18,-30,30,0,0),focus=(400,1100),seed=8,word_y=1620,live=bees(8,6,(80,700,700,1200)))
def S_breathe():
    A=Layer(.95); p=Pen(A.c,23); c=A.c; rect(c,-B,-B,LW,LH,'#6f8a86'); [p.box(-B,-B+j*330,LW,326,('#b9b48e','#6f8a86','#8a5a4a')[j%3],lw=12,hatch=30,shade=(0,18)) for j in range(8)]; [p.line([(p.r.uniform(-B,W+B),y),(p.r.uniform(-B,W+B),y+p.r.uniform(-6,6))],4,a=.5,smooth_=False) for y in range(-200,2100,60)]
    M=Layer(1.0); q=Pen(M.c,24); c=M.c; glow(c,540,820,700,HON,.35)
    def inn(c):
        rect(c,0,0,W,H,'#1c0f06'); glow(c,540,830,420,'#c97a1c',.9); 
        [q.oval(540+i*42,690,24,17,'#1c0f06',lw=8,shade=None) for i in (-1,1)]; q.line([(440,700),(480,640),(540,730),(600,640),(640,700)],9,col='#7a4208')
        q.shape([(270,850),(400,775),(490,752),(540,772),(590,752),(680,775),(810,850),(700,960),(540,990),(380,960)],WAX2,lw=13,shade=(14,22),rim='#fff8d0',hatch=12); q.shape([(320,850),(450,836),(540,846),(630,836),(760,850),(640,886),(540,896),(440,886)],'#140803',lw=9,shade=None)
        [q.line([(x,790+abs(x-540)*.16),(x+4,826+abs(x-540)*.05)],5,a=.7) for x in range(380,710,34)]
    q.shape([(150,1010),(160,680),(260,610),(820,610),(920,680),(930,1010)],'#1c0f06',lw=16,shade=None,inner=inn,smooth_=False); q.box(60,1010,960,70,WOOD,lw=12,hatch=14,rim='#c99a62'); [bee(q,a,b,1.5,r_) for a,b,r_ in ((230,980,.1),(860,985,-.2),(760,560,.4),(180,540,-.3))]
    for k in range(4): q.line([(420+k*80,1080),(400+k*90,1130),(430+k*84,1180),(410+k*92,1240)],12,col='#fff2c8',a=.35)
    return Shot([A,M],(1.0,1.18,0,0,0,0),focus=(540,850),seed=9,sway=9,punch=(1.55,540,830,1400),word_y=1400,live=bees(9,7,(80,1000,300,1250)))
def S_attic():
    A=Layer(.7); p=Pen(A.c,25); c=A.c; rect(c,-B,-B,LW,LH,'#3a2c26'); [p.box(-B+i*120,-B,116,LH,('#44332b','#3a2b25')[i%2],lw=6,hatch=6) for i in range(14)]; p.oval(540,400,120,120,'#26304a',lw=13,shade=None); glow(c,540,400,300,'#cfd8f0',.25); p.line([(420,400),(660,400)],9,smooth_=False); p.line([(540,280),(540,520)],9,smooth_=False)
    [p.shape([(540-i*60,-120),(540+i*0,-120),(540+i*900,1080),(540+i*760,1080)],'#5a3f2a',smooth_=False,lw=11,hatch=16,rim='#a87b4a') for i in (-1,1)]; p.box(-B,1200,LW,1000,'#4a3426',lw=11,hatch=16); [p.line([(540+i*120,1200),(540+i*420,2200)],7,smooth_=False) for i in range(-5,6)]
    M=Layer(1.0); q=Pen(M.c,26); q.box(60,1060,330,230,'#5a4630',lw=11,hatch=14); q.box(50,1010,350,66,'#6b5438',lw=11); q.box(200,1050,46,60,'#c9962e',lw=7); q.box(100,890,230,120,'#6f6a58',lw=10); q.box(130,800,170,90,BARN,lw=9)
    hive(q,900,1330,.72,2); me(q,560,850,1.05,(-9,4),'worry',1,hat=False,arms=False); q.arm([(430,1090),(370,1300),(390,1540)],[112,96,78],CRM,lw=9,rim='#fff2c4',hatch=8); q.hand(392,1530,1.15,SKIN,0,1); q.arm([(690,1070),(800,1140),(810,1000)],[110,96,76],CRM,lw=9,rim='#fff2c4'); glow(M.c,820,830,560,HON,.6); q.box(790,850,60,110,'#ffe59a',lw=8,shade=None); q.shape([(774,850),(820,800),(866,850)],'#4a4a44',smooth_=False,lw=8); q.box(778,956,84,24,'#4a4a44',lw=7); q.hand(814,1010,1.15,SKIN,math.pi,1)
    F=Layer(1.4); f=Pen(F.c,27); [f.line([(X,-B),(X+20,80),(X-20,240+k*60)],5,col='#cfc9b8',a=.5) for k,X in enumerate((120,300,960))]; f.box(-B,1700,700,600,'#3a2a20',lw=12,hatch=14); return Shot([A,M,F],(1.0,1.14,24,-24,0,0),focus=(600,880),seed=10,word_y=1420)
def S_years():
    A,p=room(28,'#46524a','#4a3426'); M=Layer(1.0); q=Pen(M.c,29); c=M.c; c.save(); c.translate(540,790); c.rotate(-.035); q.box(-400,-520,800,1040,'#c9962e',lw=14,shade=(24,26),hatch=20,rim='#ffe9a0')
    def inn(c):
        vgrad(c,-340,-460,680,920,[(0,'#c9b27c',1),(1,'#8a6f42',1)]); q.shape([(-340,90),(-120,40),(120,70),(340,30),(340,460),(-340,460)],'#6f6238',lw=7,hatch=20); q.foliage(230,-120,150,150,'#6a6a40',leaves=10)
        hive(q,-190,330,.86,3); x,y,z=120,-40,.92; q.coat(x,y+138*z,z,'#a89a70',lapel=False,hands='#c9ab7c',neck='#b99a6c'); q.head(x,y,z,'#c9ab7c','#e2dccb','bald',(0,1),None,0,age=2); q.shape([(x-84*z,y+40*z),(x-40*z,y+62*z),(x+40*z,y+62*z),(x+84*z,y+40*z),(x+72*z,y+150*z),(x,y+220*z),(x-72*z,y+150*z)],'#e2dccb',lw=7*z,hatch=20); q.line([(x-20*z,y+92*z),(x,y+100*z),(x+20*z,y+92*z)],6*z); strawhat(q,x,y,z,False)
    q.box(-340,-460,680,920,'#c9b27c',lw=10,shade=None,inner=inn); c.restore(); glow(c,300,300,800,HON,.18); F=Layer(1.3); f=Pen(F.c,30); [(f.arm([(540+i*900,2100),(540+i*700,1650),(540+i*500,1380)],[260,200,130],CRM,lw=11,rim='#fff2c4'),f.hand(540+i*470,1370,2.0,SKIN,math.pi+i*.7,-i)) for i in (-1,1)]
    return Shot([A,M,F],(1.0,1.18,-14,14,10,-10),focus=(600,780),seed=11,word_y=1420)
def S_page():
    A=Layer(.9); p=Pen(A.c,31); rect(A.c,-B,-B,LW,LH,'#4a3426'); p.boards(-B,W+B,-B,2200,'#4a3426',170); M=Layer(1.0); q=Pen(M.c,32); c=M.c; glow(c,300,300,1000,HON,.35); c.save(); c.translate(540,800); c.rotate(.04)
    q.shape([(-450,-590),(450,-600),(470,570),(-460,590)],'#4a2418',smooth_=False,lw=14,shade=(24,28)); q.shape([(-420,-560),(420,-570),(436,540),(-428,556)],'#ddcf9f',smooth_=False,lw=9,hatch=0,shade=(18,0)); [q.line([(-390,-380+j*90),(400,-386+j*90)],3,col='#7a8aa0',a=.7,smooth_=False,taper=False) for j in range(10)]; q.line([(-330,-550),(-326,540)],4,col='#a8342a',a=.7,smooth_=False)
    text(c,'June 1984',40,-400,150,'HorrorHand','#2a1f28'); hive(q,30,180,.95,2); [bee(q,a,b,.8,.2) for a,b in ((-200,-200),(260,-160),(-170,40),(270,60))]; text(c,'they are building again',30,300,84,'HorrorHand','#2a1f28'); text(c,'it is not honey',30,400,84,'HorrorHand','#2a1f28'); [q.oval(a,b,30,26,HON,lw=0.1,outline=False,shade=(3,3),sa=.3) for a,b in ((330,470),(-360,-500))]; c.restore()
    F=Layer(1.3); f=Pen(F.c,33); f.arm([(1300,2100),(1120,1760),(960,1500)],[260,200,130],CRM,lw=11,rim='#fff2c4'); f.hand(940,1490,2.0,SKIN,2.6,1); return Shot([A,M,F],(1.0,1.14,0,0,20,-10),focus=(540,760),seed=12,punch=(1.7,560,400,1330),word_y=1400)
def bundle(p,x,y,z,rot=0):
    """a wax child asleep, wrapped tight; x,y = face centre"""
    c=p.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z); BL='#7f9a98'
    p.shape([(-112,10),(-104,-80),(-50,-136),(0,-150),(50,-136),(104,-80),(112,10),(132,110),(118,260),(70,370),(0,400),(-70,370),(-118,260),(-132,110)],BL,lw=9,hatch=22,rim='#dfeee6',shade=(24,14),inner=lambda c:[p.line([(-160,150+j*62),(0,176+j*62),(160,150+j*62)],11,col='#a8443a',taper=False) for j in range(5)])
    p.shape([(-74,40),(-80,-20),(-64,-78),(0,-104),(64,-78),(80,-20),(74,40),(44,84),(0,98),(-44,84)],WAX,lw=8,shade=(16,8),rim='#fff4c0',inner=lambda c:(c.rectangle(-100,-110,200,58),c.clip(),cells(p,-90,-108,90,-56,12,a=.75)))
    for i in (-1,1): p.line([(i*34-20,2),(i*34,16),(i*34+20,2)],7); p.line([(i*50,-32),(i*32,-38),(i*16,-33)],5,col='#8a4e10'); p.oval(i*48,38,13,9,'#f0a04a',lw=.1,outline=False,shade=None)
    p.line([(2,18),(10,34),(-3,38)],5); p.line([(-16,60),(0,66),(16,60)],6)
    p.shape([(-126,96),(-60,112),(20,170),(100,280),(60,372),(-10,300),(-90,200)],BL,lw=8,hatch=12,rim='#dfeee6',shade=(12,14)); p.shape([(126,96),(60,108),(-10,160),(-104,290),(-70,370),(20,290),(100,196)],'#8fa8a4',lw=8,hatch=12,rim='#dfeee6',shade=(12,14)); c.restore()
def S_boy():
    A,p=combwall(34,48,(540,780)); M=Layer(1.0); q=Pen(M.c,35); c=M.c; q.shape([(200,800),(260,480),(540,360),(820,480),(880,800),(820,1120),(540,1230),(260,1120)],'#4a2606',lw=14,shade=None); glow(c,540,800,460,HON,.75); bundle(q,540,700,1.25); drips(q,300,800,430,.8,6); [bee(q,a,b,1.4,r_) for a,b,r_ in ((250,1010,.4),(830,620,-.4),(700,1130,.1))]
    return Shot([A,M],(1.0,1.2,0,0,0,0),focus=(500,800),seed=13,word_y=1370,live=bees(13,7,(100,980,350,1200)))
def S_keep():
    A,p=room(36,'#5a4a3a','#4a3022'); p.box(120,260,840,1200,'#26304a',lw=16,shade=None,inner=lambda c:(glow(c,300,480,340,'#efdfa6',.5),p.oval(300,480,60,60,'#efdfa6',lw=5),tree(p,820,1180,520),rect(c,0,1160,W,400,'#2f4230'))); p.box(90,230,900,60,WOOD,lw=11)
    M=Layer(1.0); q=Pen(M.c,37); lamp(q,860,240,.9); x,y,z=520,720,1.3; q.coat(x,y+138*z,z,'#466a70',lapel=False,hands=None,rim='#a8d8d8',neck='#cfa382',arms=False); q.head(x,y,z,'#dcb08e','#7a5a34','long',(-3,14),None,.6); q.line([(x-30*z,y+84*z),(x,y+100*z),(x+30*z,y+84*z)],8*z); q.shape([(x-90*z,y+150*z),(x,y+190*z),(x+90*z,y+150*z),(x+70*z,y+200*z),(x,y+230*z),(x-70*z,y+200*z)],CRM,lw=7*z)
    bundle(q,400,1090,1.05,-1.05); q.arm([(350,960),(250,1150),(330,1300),(560,1320)],[150,140,120,96],'#466a70',lw=11,rim='#a8d8d8',hatch=12); q.hand(580,1318,1.5,'#dcb08e',-1.6,1); q.arm([(700,960),(850,1110),(800,1230)],[150,130,110],'#466a70',lw=11,rim='#a8d8d8'); glow(M.c,500,1110,420,HON,.3)
    return Shot([A,M],(1.0,1.14,0,0,14,-14),focus=(520,900),seed=14,word_y=1450)
def S_born():
    A=Layer(.75); p=Pen(A.c,38); rect(A.c,-B,-B,LW,LH,'#33261f'); [p.box(-B+i*150,-B,146,LH,('#44332b','#382920')[i%2],lw=7,hatch=8) for i in range(11)]; M=Layer(1.0); q=Pen(M.c,39); glow(M.c,540,1500,1000,HON,.6); me(q,540,760,1.75,(0,10),'worry',1,hat=False,hands=None,arms=False)
    F=Layer(1.2); f=Pen(F.c,40); f.shape([(120,1420),(540,1470),(960,1420),(1000,1800),(540,1850),(80,1800)],'#4a2418',lw=13,smooth_=False); f.shape([(150,1440),(536,1488),(536,1820),(110,1780)],'#ddcf9f',lw=9,smooth_=False); f.shape([(930,1440),(544,1488),(544,1820),(970,1780)],'#ddcf9f',lw=9,smooth_=False); [f.arm([(540+i*800,2200),(540+i*640,1900),(540+i*470,1720)],[260,200,130],CRM,lw=11) for i in (-1,1)]; [f.hand(540+i*450,1720,1.9,SKIN,math.pi+i*.8,-i) for i in (-1,1)]
    return Shot([A,M,F],(1.0,1.14,0,0,0,0),focus=(540,780),seed=15,punch=(1.6,540,760,1290),word_y=1320)
def S_stove():
    A,p=room(41,'#4c4a5a','#4a3022'); M=Layer(1.0); q=Pen(M.c,42); c=M.c; q.arm([(860,-B),(860,200),(850,560)],[120,120,120],'#3a3a40',lw=11,smooth_=True); glow(c,850,1010,700,'#ff8a2c',.65); q.box(620,560,470,820,'#3a3a40',lw=14,shade=(-30,0),hatch=24,rim='#ffb060'); q.box(580,530,540,60,'#4a4a50',lw=12); q.box(690,860,330,300,'#ff9a2c',lw=13,shade=None,inner=lambda c:(glow(c,855,1100,220,'#fff0a0',1),[q.shape([(730+k*62,1160),(740+k*62,1010),(765+k*62,930+30*(k%2)),(790+k*62,1020),(800+k*62,1160)],'#ffdf60',lw=6,shade=None) for k in range(5)])); [q.line([(690+k*82,860),(690+k*82,1160)],12,smooth_=False,taper=False) for k in range(1,4)]; [q.box(X,1380,60,110,'#2a2a30',lw=10) for X in (660,1010)]; q.box(700,650,310,70,'#2a2a30',lw=9)
    me(q,370,760,1.15,(-10,2),'worry',1,hat=False,arms=False); q.arm([(240,990),(140,1180),(230,1300)],[130,110,86],CRM,lw=10,rim='#ffd090'); q.arm([(500,990),(590,1130),(690,1080)],[130,110,86],CRM,lw=10,rim='#ffd090'); q.hand(700,1078,1.35,SKIN,-1.45,1); q.hand(240,1300,1.3,SKIN,-.8,1)
    return Shot([A,M],(1.0,1.14,30,-24,0,0),focus=(560,860),seed=16,word_y=1480)
def S_drip():
    A=Layer(.75); p=Pen(A.c,43); c=A.c; rect(c,-B,-B,LW,LH,'#33261f'); [p.box(-B+i*150,-B,146,LH,('#46352d','#3a2b23')[i%2],lw=7,hatch=8) for i in range(11)]; glow(c,1080,1000,1100,'#ff8a2c',.55); M=Layer(1.0); q=Pen(M.c,44); c=M.c
    q.arm([(300,2200),(420,1700),(500,1330)],[430,340,250],CRM,lw=14,hatch=24,rim='#ffd090',shade=(36,0)); q.arm([(505,1370),(520,1230)],[210,220],SKIN,lw=12,shade=(24,0))
    # palm toward us, skin going to wax at the fingertips
    T=[((370,900),(300,680),(270,480)),((470,850),(450,590),(440,360)),((590,850),(610,590),(630,370)),((690,900),(760,700),(800,520))]
    for k,P in enumerate(T):
        q.arm(P,[112,100,84],SKIN,lw=12,shade=(18,0),rim='#ffd8a0'); a,b=np.array(P[1]),np.array(P[2]); m=a*.35+b*.65; q.arm([a*.6+b*.4,m,b+(b-a)*.03],[104,100,88],WAX2,lw=11,shade=(16,0),rim='#fffbe0',inner=lambda c,m=m:cells(q,m[0]-120,m[1]-160,m[0]+120,m[1]+160,20,a=.65,w=4))
        for s,l in ((-24,150+40*(k%2)),(22,90+60*((k+1)%2))): X,Y=b[0]+s+(a[0]-b[0])*.3,b[1]+70; q.shape([(X-16,Y-30),(X+16,Y-30),(X+10,Y+l*.6),(X+17,Y+l),(X,Y+l+20),(X-17,Y+l),(X-10,Y+l*.6)],WAX2,lw=7,shade=(5,0),rim='#fffbe0')
    q.arm([(690,1180),(860,1060),(930,880)],[130,110,84],SKIN,lw=12,shade=(18,0),rim='#ffd8a0'); q.arm([(890,980),(915,920),(938,860)],[100,96,84],WAX2,lw=11,shade=(14,0),inner=lambda c:cells(q,800,800,1010,1020,20,a=.65,w=4)); q.shape([(330,880),(520,840),(720,870),(760,1050),(700,1240),(560,1310),(410,1260),(330,1090)],SKIN,lw=13,shade=(40,18),rim='#ffd8a0',hatch=10); [q.line(P,8) for P in ([(370,1060),(480,990),(620,1000)],[(400,1160),(520,1070),(700,1080)],[(600,1230),(570,1130),(650,1020)])]
    [q.shape([(X,Y-34),(X+16,Y),(X,Y+18),(X-16,Y)],WAX2,lw=6,shade=None) for X,Y in ((300,1010),(480,700),(640,760),(820,820))]; return Shot([A,M],(1.0,1.14,0,0,0,0),focus=(560,760),seed=17,punch=(1.75,560,520,1400),word_y=1420,sway=10)
def S_empty():
    A=orchard(45,1060,False); M=Layer(1.0); p=Pen(M.c,46); c=M.c; x=540; y0,y1=520,1420
    def inn(c):
        rect(c,0,0,W,H,COMB); glow(c,x,880,560,'#ffd860',.8); cells(p,220,480,860,1440,32,'#5e310a',fillp=.35,w=6)
        p.shape([(x-70,610),(x,580),(x+70,610),(x+92,700),(x+80,800),(x+50,860),(x+60,910),(x+190,960),(x+220,1440),(x-220,1440),(x-190,960),(x-60,910),(x-50,860),(x-80,800),(x-92,700)],'#160a04',lw=16,shade=None); drips(p,x-180,x+180,970,1,4); drips(p,x-60,x+60,610,.8,2)
    p.box(x-290,y0,580,y1-y0,COMB,lw=14,shade=None,inner=inn)
    for k in range(3): p.box(x-366,y0+k*300,76,300,('#b9b48e','#6f8a86','#b9b48e')[k],lw=10,hatch=6,rim='#e8e0c0'); p.shape([(x+290,y0+k*300),(x+470,y0+k*300-60),(x+470,y0+k*300+250),(x+290,y0+k*300+300)],('#6f8a86','#b9b48e','#8a5a4a')[k],smooth_=False,lw=10,hatch=12,shade=(20,0))
    p.box(x-380,y1-6,760,50,'#6b4a30',lw=11); p.shape([(80,1560),(420,1490),(520,1560),(160,1650)],'#8d9a98',smooth_=False,lw=11,hatch=10,rim='#dfe8e0'); [p.oval(X,Y,44,20,WAX2,lw=7,shade=(4,5)) for X,Y in ((640,1540),(740,1640),(690,1760))]
    F=Layer(1.35); f=Pen(F.c,47); f.grass(-B,W+B,1960,60,150); return Shot([A,M,F],(1.0,1.16,0,0,0,0),focus=(540,900),seed=18,punch=(1.55,540,880,1290),word_y=1290,live=bees(18,5))
def S_steps():
    A=Layer(.95); p=Pen(A.c,48); c=A.c; rect(c,-B,-B,LW,LH,'#4a3a30'); 
    for j in range(15): y=-B+j*(110+j*5); p.box(-B,y,LW,112+j*6,('#5f4a3a','#54412f')[j%2],lw=9,hatch=22,shade=(0,12))
    c.move_to(760,-B); c.line_to(W+B,-B); c.line_to(W+B,1500); fill(c,'#ffc860',.22); M=Layer(1.0); q=Pen(M.c,49)
    for X,Y,z,m in ((470,1560,1.75,1),(690,1160,1.45,-1),(470,820,1.2,1),(660,530,1.0,-1),(500,290,.82,1)):
        glow(M.c,X,Y,230*z,HON,.35); q.shape([(X-62*z*m,Y+150*z),(X-74*z*m,Y+40*z),(X-50*z*m,Y-40*z),(X-70*z*m,Y-110*z),(X+10*z*m,Y-140*z),(X+74*z*m,Y-90*z),(X+58*z*m,Y+10*z),(X+40*z*m,Y+70*z),(X+34*z*m,Y+160*z),(X-14*z*m,Y+190*z)],WAX2,lw=9*z,shade=(9*z,9*z),rim='#fffbe0',inner=lambda c,X=X,Y=Y,z=z:cells(q,X-90*z,Y-150*z,X+90*z,Y+200*z,20*z,a=.45))
        for k in range(5): q.oval(X+(-62+k*34)*z*m,Y+(-160-14*math.sin(k*.9))*z+abs(k-1.2)*9*z,(20-k*2)*z,(22-k*2)*z,WAX2,lw=7*z,shade=(4*z,4*z),rim='#fffbe0')
        q.oval(X+110*z*m,Y+90*z,14*z,9*z,WAX2,lw=5*z,shade=None)
    F=Layer(1.4); f=Pen(F.c,50); f.box(-B,-B,B+70,LH,BARN,lw=13,hatch=20,shade=(20,0),rim='#d8776a'); return Shot([A,M,F],(1.0,1.12,0,0,-60,60),focus=(560,900),seed=19,word_y=1330)
def S_end():
    A=Layer(.6); p=Pen(A.c,51); c=A.c; rect(c,-B,-B,LW,LH,'#2a201c'); p.box(180,60,860,2100,'#1c2444',lw=18,shade=None,inner=lambda c:(glow(c,850,300,360,'#efdfa6',.5),p.oval(850,300,70,70,'#efdfa6',lw=6),tree(p,300,1300,620))); p.box(120,-B,70,LH,WOOD,lw=11); p.box(1030,-B,70,LH,WOOD,lw=11)
    M=Layer(1.0); q=Pen(M.c,52,lw=9); glow(M.c,600,820,900,HON,.45); waxface(q,610,760,2.35,True,1.15,(-6,3)); drips(q,440,790,1130,1.5,4); drips(q,400,480,420,1.2,2); bee(q,760,480,1.6,.4); bee(q,450,1010,1.3,-.5)
    F=Layer(1.3); f=Pen(F.c,53); x,y,z=40,1330,1.75; f.coat(x,y+138*z,z,CRM,lapel=False,rim='#ffd870',hands=None,arms=False); f.oval(x,y+10*z,98*z,124*z,SKIN,lw=9*z); curls(f,x,y+20*z,z*1.02); f.oval(x,y-20*z,104*z,118*z,'#2a1d18',lw=9*z,hatch=40,rim='#ffd870'); [f.line([(x+a*z,y+b*z),(x+(a+14)*z,y+(b-16)*z),(x+(a+26)*z,y+b*z),(x+(a+10)*z,y+(b+10)*z)],7*z,col='#0a0605') for a,b in ((20,-90),(50,-50),(30,0),(60,20),(10,40),(-10,-50))]
    return Shot([A,M,F],(1.0,1.2,10,-6,0,0),focus=(610,800),seed=20,sway=9,punch=(1.5,610,810,1410),word_y=1470,live=bees(20,7,(250,1050,250,1200)))
DIM=dict(hive=.88,hand=.76,ear=.72,face=.72,neighbor=.92,inspector=.84,prints=.70,night=.92,breathe=.80,attic=.86,years=.86,page=.68,boy=.76,keep=.92,born=.80,stove=.84,drip=.86,steps=.90,end=.84)
def dim(k,f):
    def g(): s=f(); s.g*=DIM.get(k,1); return s
    return g
SHOTS={k[2:]:dim(k[2:],v) for k,v in list(globals().items()) if k.startswith('S_')}
if __name__=='__main__':
    if sys.argv[1]=='still':
        T=[]
        for i in sys.argv[3:]:
            i,cl=(i[:-1],True) if i.endswith('+') else (i,False); s=SHOTS[i](); im=grade(s.frame(.6,1.0,cl),s.g); print(i,'mean %.0f'%im.mean()); im=word(im,i,(s.pu[3] if cl and len(s.pu)>3 else s.wy) or 1240); T.append(cv2.resize(im,(405,720),interpolation=cv2.INTER_AREA))
        T+=[np.zeros_like(T[0])]*(-len(T)%5); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[j:j+5]) for j in range(0,len(T),5)]))
    else: render(SHOTS,'v.mp4')
