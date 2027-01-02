from inkx import *
PAR='#e2c98e'; PAR2='#b8935a'; RED='#d8323a'; MOS='#1d3428'; MOS2='#2f5238'; SKY='#101f20'; LOW='#4a5a34'; LIT='#ffd470'; SK='#d8a47c'; SK2='#a87450'; BRD='#1c1a1c'; UNI='#41648f'; CRM='#f2e6c8'; GRY='#5a5e58'; PLM='#5a3a52'; TEA='#3a7a78'
K=dict(smooth_=False)
# ---------------- people ----------------
def cap(p,x,y,z): p.shape([(x-98*z,y-74*z),(x-122*z,y-130*z),(x-60*z,y-186*z),(x+60*z,y-186*z),(x+122*z,y-130*z),(x+98*z,y-74*z)],UNI,lw=8*z,hatch=12,rim='#a8c8f0'); p.shape([(x-112*z,y-58*z),(x-60*z,y-88*z),(x+60*z,y-88*z),(x+112*z,y-58*z),(x+50*z,y-44*z),(x-50*z,y-44*z)],'#2a1a1c',lw=8*z,rim='#8a6a6a'); p.box(x-34*z,y-150*z,68*z,44*z,CRM,lw=6*z,shade=None); p.line([(x-34*z,y-150*z),(x,y-124*z),(x+34*z,y-150*z)],5*z,smooth_=False)
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1.2,body=True,eye=26,bag=False,**k):
    """the mailman: dull red uniform, round nose, big black beard"""
    if body:
        p.coat(x,y+138*z,z,UNI,shirt=CRM,tie='#2a1a1c',hands=k.pop('hands',SK),neck=SK2,rim='#a8c8f0',buttons=0,**k); [p.oval(x+s*44*z,y+(420+j*100)*z,12*z,12*z,LIT,lw=5*z) for s in (-1,1) for j in range(3) if k.get('h',1200)>400]
        if bag: p.line([(x-120*z,y+190*z),(x+20*z,y+420*z),(x+130*z,y+600*z)],40*z,col='#2a1a14',taper=False); p.line([(x-120*z,y+190*z),(x+20*z,y+420*z),(x+130*z,y+600*z)],28*z,col='#8a5a34',taper=False); p.box(x+50*z,y+570*z,220*z,190*z,'#8a5a34',lw=10*z,hatch=14,rim='#dca070'); p.shape([(x+44*z,y+566*z),(x+276*z,y+566*z),(x+240*z,y+670*z),(x+80*z,y+670*z)],'#a8703e',lw=9*z,rim='#dca070',**K); [p.box(x+(80+i*56)*z,y+(528-i%2*16)*z,60*z,44*z,CRM,lw=6*z,shade=None) for i in range(3)]
    p.head(x,y,z,SK,BRD,'bare',look,None,brow,eye=eye); [p.shape([(x+s*78*z,y-60*z),(x+s*96*z,y-40*z),(x+s*92*z,y+50*z),(x+s*74*z,y+50*z)],BRD,lw=6*z,hatch=4) for s in (-1,1)]
    p.shape([(x-92*z,y+36*z),(x-62*z,y+60*z),(x-30*z,y+62*z),(x,y+74*z),(x+30*z,y+62*z),(x+62*z,y+60*z),(x+92*z,y+36*z),(x+102*z,y+120*z),(x+72*z,y+190*z),(x+40*z,y+186*z),(x,y+226*z),(x-40*z,y+186*z),(x-72*z,y+190*z),(x-102*z,y+120*z)],BRD,lw=8*z,hatch=0,rim='#6a6a7a'); [p.line([(x+a*z,y+(90+abs(a)*.1)*z),(x+a*1.05*z,y+(168-abs(a)*.4)*z)],4*z,col='#5a5a68') for a in (-76,-56,-40,40,56,76,-14,14)]
    p.oval(x+4*z,y+40*z,27*z,24*z,'#e08a72',lw=7*z,rim='#ffd0c0')
    if mouth=='worry': p.shape([(x-34*z,y+112*z),(x,y+98*z),(x+34*z,y+112*z),(x,y+120*z)],'#8a3a34',lw=6*z,shade=None)
    elif mouth=='o': p.oval(x,y+112*z,25*z,27*z,'#1c0a0a',lw=7*z,shade=None)
    elif mouth=='smile': p.teeth(x,y+108*z,80*z,26*z,z,curve=9*z,n=7)
    elif mouth=='shout': p.teeth(x,y+114*z,86*z,62*z,z,open_=1,curve=-5*z,n=6)
    cap(p,x,y,z)
# ---------------- the map ----------------
def spline(P): return Pen.curve(P,False,8)
CRV=[[(-330,40),(-180,-40),(0,-20),(180,60),(330,70)],[(-300,70),(-150,90),(-50,200),(-30,420)],[(340,-120),(190,-60),(20,-110),(-60,-230)],[(40,60),(46,160),(26,290),(40,430)],[(330,170),(220,190),(130,260),(105,390)],[(-330,-90),(-230,-130),(-130,-240)],[(330,-10),(230,10),(120,-10)],[(-200,250),(-130,330),(-90,430)],[(180,330),(220,390),(210,450)],[(-60,-330),(10,-300),(90,-330)],[(160,-300),(220,-270),(290,-300)],[(-250,170),(-190,210),(-170,260)]]
def icon(p,x,y,s,c_): p.box(x-s*.5,y-s*.5,s,s*.6,c_,lw=max(4,s*.09),shade=(4,0)); p.shape([(x-s*.62,y-s*.5),(x,y-s*1.05),(x+s*.62,y-s*.5)],PLM,lw=max(4,s*.09),**K)
def paper(p,x,y,z,a=0,n=0,home=True,folds=True):
    """old map; n = how many red streets it has drawn"""
    def f():
        p.shape([(-420,-560),(-140,-572),(140,-556),(424,-566),(430,-180),(420,180),(432,566),(140,556),(-140,574),(-426,560),(-416,180),(-430,-180)],PAR,lw=14,hatch=30,shade=(20,18),rim='#fff0c0',**K)
        c=p.c; 
        for k in range(7): X,Y=p.r.uniform(-360,360),p.r.uniform(-500,500); c.arc(X,Y,p.r.uniform(26,70),0,7); fill(c,PAR2,.22)
        [p.line(P,10,col='#4a3626',taper=False,a=.85) for P in ([(-420,-420),(-120,-400),(160,-430),(424,-410)],[(-420,470),(0,480),(428,460)],[(-380,-556),(-370,0),(-384,556)],[(384,-560),(376,0),(390,556)])]
        [icon(p,X,Y,52,c_) for X,Y,c_ in ((-250,-470,TEA),(-60,-478,CRM),(150,-490,TEA),(300,-476,CRM),(-280,520,CRM),(-100,526,TEA),(120,522,CRM),(290,512,TEA))]
        if home: icon(p,0,-140 if n<2 else -470,84,UNI)
        for i in range(min(n,len(CRV))): P=CRV[i]; p.line(P,24,col='#5a1418',taper=True,a=.5); p.line(P,16,col=RED)
        if folds: [p.line(P,6,col='#8a6a3a',a=.8,taper=False) for P in ([(-140,-566),(-136,566)],[(140,-556),(142,556)],[(-424,-186),(424,-180)],[(-420,186),(424,182)])]
        p.oval(310,-330,44,44,CRM,lw=7,shade=None); p.shape([(310,-384),(322,-330),(310,-276),(298,-330)],RED,lw=5,shade=None,**K)
    at(p,x,y,a,z,f)
# ---------------- the hand, as land and as skin ----------------
def hand_(p,x,y,z,land=True,lights=1.0,a=0,seed=1,creases=True):
    """palm up, 2 thumbs wide; land: fields, houses and red streets on a hand-shaped hill"""
    r=np.random.default_rng(seed); C_='#5a8a4c' if land else '#9a6a50'; R_='#9ac07a' if land else '#ffe0c0'
    def f():
        p.arm([(-60,1100),(-20,700),(0,380)],[470,430,420],C_,lw=16,hatch=30,rim=R_)
        for X,L_,w in ((-235,400,118),(-82,500,128),(78,480,126),(228,360,108)):
            p.arm([(X*.92,-220),(X*1.04,-220-L_*.5),(X*1.12,-250-L_)],[w*1.05,w,w*.72],C_,lw=15,hatch=16,rim=R_,shade=(16,8)); [p.line([(X*(.98+k*.05)-w*.4,-(250+L_*q)),(X*(.98+k*.05),-(238+L_*q)),(X*(.98+k*.05)+w*.4,-(252+L_*q))],9,col=RED if land else '#8a4a34') for k,q in ((1,.34),(2,.66))]
        p.arm([(-240,300),(-430,90),(-510,-150)],[240,170,104],C_,lw=15,hatch=18,rim=R_,shade=(16,8))
        p.shape([(-310,-230),(-150,-292),(0,-300),(150,-290),(296,-226),(330,30),(300,330),(190,500),(-170,510),(-320,350),(-340,60)],C_,lw=15,hatch=60,shade=(30,20),rim=R_)
        p.c.save(); p.c.new_path(); q=p.curve([(-296,-250),(0,-310),(290,-240),(318,30),(290,330),(180,480),(-160,490),(-400,300),(-440,100),(-326,60)]); p.path(q); p.c.clip(); p.c.new_path()
        if land: 
            for _ in range(34): X,Y=r.uniform(-320,300),r.uniform(-290,480); p.foliage(X,Y,24,20,MOS,lobes=6,leaves=2)
        H=[]
        for i,P in enumerate(CRV if creases else []):
            p.line(P,(34 if land else 15) if i<5 else (22 if land else 9),col='#2a0c10' if land else '#7a3c2a',taper=True)
            if land: p.line(P,22 if i<5 else 13,col=RED)
            S_=spline(P); H+=[(S_[j],S_[min(j+1,len(S_)-1)]) for j in range(3,len(S_)-2,4 if land else 3)]
        for i,(A_,B_) in enumerate(H):
            d=B_-A_; n_=np.array([-d[1],d[0]])/(np.hypot(*d)+1e-6)*(40 if land else 24)*(1 if i%2 else -1); X,Y=A_+n_
            if r.uniform()>lights: continue
            s=30 if land else 21; glow(p.c,X,Y,s*3.2,LIT,.5)
            if land: p.box(X-s*.6,Y-s*.5,s*1.2,s*.9,(CRM,TEA,PLM)[i%3],lw=5,shade=None); p.shape([(X-s*.8,Y-s*.5),(X,Y-s*1.25),(X+s*.8,Y-s*.5)],'#a83a3a',lw=5,shade=None,**K); p.box(X-s*.2,Y-s*.25,s*.42,s*.42,LIT,lw=3,shade=None)
            else: p.box(X-s*.4,Y-s*.5,s*.8,s,'#ffe89a',lw=4,shade=None); p.line([(X,Y-s*.5),(X,Y+s*.5)],2.5,smooth_=False)
        p.c.restore(); p.c.new_path()
        if not land: [p.oval(X*1.11,-(230+L_),20,20,'#f0c4a0',lw=5,shade=None) for X,L_ in ()]
    at(p,x,y,a,z,f)
# ---------------- places ----------------
def night(seed,hor=1000,old=True,depth=.55,moon=(850,230)):
    A=Layer(depth); p=Pen(A.c,seed); p.sky(SKY,LOW,hor=hor,clouds=6,tint='#263a34',stars=40)
    if moon: glow(A.c,*moon,360,'#f4ecc0',.35); p.oval(*moon,76,76,'#f2eac4',lw=9,shade=(14,8))
    if old: [p.house(x,hor-h,w,h+30,c_,roof='#3a2430',lit=LIT) for x,w,h,c_ in ((-230,230,260,TEA),(30,200,330,PLM),(270,190,230,'#7a6a4a'),(480,220,300,TEA),(740,200,260,'#8a4a40'),(970,260,340,PLM))]
    p.box(-B,hor,LW,1400,'#3a4438',lw=12,shade=None,hatch=40); p.cracks(-200,1280,hor+60,2000,18); shadow(A.c,.35); return A
def room(seed,y=1260,col='#4a5a3e'):
    A,p=bg(seed,col); [p.line([(x,-B),(x+4,y)],22,col='#58694a',taper=False,wob=.4) for x in range(-230,1340,92)]; p.box(-B,y,LW,1100,'#3a2a26',lw=12,hatch=24); p.box(90,150,300,400,SKY,lw=17,shade=None); p.oval(300,260,40,40,'#f2eac4',lw=7); p.line([(240,150),(240,550)],12,col=PAR2,taper=False); p.line([(90,350),(390,350)],12,col=PAR2,taper=False); shadow(A.c,.4); return A
def table(seed): A,p=bg(seed,'#5a3c2a',.9); [p.line([(-B,y),(W+B,y+8)],9) for y in range(-200,2200,210)]; [p.line([(X,Y),(X+160,Y+6),(X+330,Y-4)],5,a=.6) for X,Y in [(p.r.uniform(-B,900),p.r.uniform(-200,2100)) for _ in range(26)]]; glow(A.c,540,640,900,LIT,.4); shadow(A.c,.5); return A
def sleeve(p,P,w): p.arm(P,w,UNI,lw=14,hatch=12,rim='#a8c8f0')
def curved(p,seed,far=640,lamps=True,houses=True,sag=0):
    """the new street: everything leans and bends, road like a fold of skin"""
    p.shape([(-B,2200),(-B,1500),(200,1180),(520,960),(640,far+60),(700,far),(760,far),(790,far+80),(820,1000),(960,1340),(1340,1700),(1340,2200)],'#8a4a44',lw=14,hatch=50,rim='#e09a84'); [p.line([(540+(k-3)*120+(k%2)*30,1900),(600+(k-3)*60,1400),(690+(k-3)*18,far+120)],8,a=.6) for k in range(1,7)]
    if houses:
        for x,y,w,h,ln,c_ in ((560,820,120,210,.05,PLM),(870,800,120,220,-.06,TEA),(360,980,210,340,.07,'#7a6a4a'),(1010,980,210,360,-.08,PLM),(90,1260,300,520,.09,TEA)): at(p,x,y,ln,1,lambda:(p.house(-w/2,-h,w,h,c_,roof='#3a2430',lit=LIT,win=((.25,.3),(.75,.3))),p.box(-w*.13,-h*.36,w*.26,h*.36,'#2a1418',lw=7,shade=None)))
    if lamps: [p.lamp(x,y,h,z) for x,y,h,z in ((700,560,200,.45),(470,700,330,.75),(940,690,420,.8))]
# ---------------- shots ----------------
def S_map():
    A=table(1); M=Layer(1); q=Pen(M.c,2); paper(q,540,760,1.02,.03,7); F=Layer(1.1); f=Pen(F.c,3); [(sleeve(f,[(540+s*700,1900),(540+s*560,1500),(540+s*450,1180)],[230,190,130]),at(f,540+s*430,1150,s*-.35,2.0,lambda s=s:f.hand(0,0,1,SK,math.pi,s))) for s in (-1,1)]; a=Shot([A,M,F],(1,1.12,0,0,0,0),focus=(540,780),seed=4,word_y=1520)
    A=table(5); M=Layer(1); q=Pen(M.c,6); paper(q,540,760,1.75,-.05,9); q.oval(905,640,34,26,RED,lw=9,shade=(5,5)); glow(M.c,900,640,220,'#ff6a5a',.5); return Swap(a,Shot([A,M],(1,1.14,0,0,0,0),focus=(620,760),seed=7,word_y=1520))
def S_post():
    A=night(8,1060); M=Layer(1); q=Pen(M.c,9); me(q,520,640,1.25,(6,0),'smile',0,bag=True,arms=True,h=900,legs=200); F=Layer(1.25); f=Pen(F.c,10); f.box(820,1240,60,900,'#3a2a24',lw=12); f.shape([(730,1080),(745,1020),(850,990),(955,1020),(970,1080),(970,1250),(730,1250)],RED,lw=14,hatch=12,rim='#ff9a8a'); f.box(770,1100,160,30,'#1a0c0c',lw=8,shade=None); return Shot([A,M,F],(1,1.12,16,-16,0,0),focus=(520,760),seed=11,word_y=1500)
def S_line():
    A=table(12); M=Layer(1); q=Pen(M.c,13); paper(q,540,800,1.15,-.03,0); a=Shot([A,M],(1,1.08,0,0,0,0),focus=(540,760),seed=14,word_y=1540)
    A=table(15); M=Layer(1); q=Pen(M.c,16); paper(q,540,1000,2.3,-.03,1); F=Layer(1.1); f=Pen(F.c,17); sleeve(f,[(1250,2000),(1100,1700),(960,1480)],[230,190,140]); f.arm([(960,1480),(820,1290),(730,1130)],[120,92,62],SK,lw=13,hatch=6,rim='#ffe0c0'); f.oval(738,1146,22,28,'#f4d0b0',lw=7,rot=-.6,shade=None); return Swap(a,Shot([A,M,F],(1,1.16,0,0,0,0),focus=(540,900),seed=18,word_y=1560))
def S_there():
    A=night(19,1060); M=Layer(1); q=Pen(M.c,20); me(q,520,700,1.4,(9,-3),'worry',bag=True,arms=True); a=Shot([A,M],(1,1.1,0,0,0,0),focus=(520,760),seed=21,word_y=1540)
    A=night(22,700,old=False,moon=(200,200)); M=Layer(1); q=Pen(M.c,23); curved(q,24); F=Layer(1.25); f=Pen(F.c,25); bareback(f,330,1240,1.15,SK2,BRD,UNI,h=900); cap(f,330,1240,1.15); f.shape([(210,1168),(450,1168),(450,1200),(210,1200)],UNI,lw=9,**K); return Swap(a,Shot([A,M,F],(1,1.14,0,0,0,0),focus=(660,820),seed=26,word_y=1560))
def S_houses():
    A=night(27,1250,old=False,moon=None); M=Layer(1); q=Pen(M.c,28); [at(q,x,1300,ln,1,lambda w=w,h=h,c_=c_:(q.house(-w/2,-h,w,h,c_,roof='#3a2430',lit=LIT,win=((.25,.2),(.75,.2),(.25,.55),(.75,.55))),q.box(-w*.12,-h*.25,w*.24,h*.25,'#2a1418',lw=9,shade=None))) for x,w,h,ln,c_ in ((140,340,760,.08,TEA),(560,380,860,-.05,PLM),(960,340,720,-.11,'#7a6a4a'))]; q.box(-B,1290,LW,900,'#8a4a44',lw=14,hatch=40,rim='#e09a84'); return Shot([A,M],(1.02,1.12,20,-20,0,0),focus=(540,900),seed=29,word_y=1480)
def S_lamps():
    A=night(30,1150,old=False,moon=None); M=Layer(1); q=Pen(M.c,31); q.box(-B,1150,LW,1000,'#8a4a44',lw=14,hatch=40,rim='#e09a84'); [at(q,x,y,l,z,lambda h=h:q.lamp(0,0,h,1.3)) for x,y,l,z,h in ((190,420,.10,.6,1300),(430,360,.03,.8,1150),(800,260,-.06,1.2,900))]; return Shot([A,M],(1.02,1.14,0,0,0,0),focus=(700,560),seed=32,word_y=1500)
def S_nobody():
    A=night(33,1250,old=False,moon=None); M=Layer(1); q=Pen(M.c,34); q.box(-B,-B,LW,2500,TEA,lw=10,hatch=90); [q.line([(-B,y),(W+B,y+3)],6,a=.5) for y in range(-200,2100,70)]; glow(M.c,540,720,800,LIT,.4); q.box(200,240,680,960,PAR2,lw=18,rim='#fff0c0'); q.box(250,290,580,860,LIT,lw=14,shade=None); [q.shape([(540+s*290,290),(540+s*150,290),(540+s*190,700),(540+s*240,1150),(540+s*290,1150)],RED,lw=12,hatch=14,rim='#ff9a8a',**K) for s in (-1,1)]; q.box(360,930,360,30,'#5a3a2a',lw=10); [q.box(x,960,26,190,'#5a3a2a',lw=8) for x in (390,664)]; q.box(330,760,24,390,'#5a3a2a',lw=8); q.box(330,980,90,24,'#5a3a2a',lw=8); q.oval(540,912,60,16,CRM,lw=8); [q.line([(520+k*20,890),(510+k*20,840),(526+k*20,790)],7,col='#ffffff',a=.9) for k in range(3)]; q.line([(540,290),(540,1150)],18,col=PAR2,taper=False); return Shot([A,M],(1.02,1.16,0,0,0,0),focus=(540,780),seed=35,word_y=1440)
def S_hall():
    A,p=bg(36,'#5a3a52'); [p.box(x,-60,150,700,'#7a5a3a',lw=12,hatch=12) for x in (-60,140,790,980)]; [(p.box(x+12,y,126,120,PAR2,lw=8),p.oval(x+75,y+70,14,9,'#2a1a14',lw=4)) for x in (-60,140,790,980) for y in range(-40,600,150)]; glow(A.c,540,300,700,LIT,.4); shadow(A.c,.4); M=Layer(1); q=Pen(M.c,37); x,y,z=540,700,1.4; q.coat(x,y+138*z,z,TEA,shirt=CRM,arms=False,hands=None,neck='#c89880',rim='#a0e0d8',pattern='plaid'); q.shape([(x-116*z,y-20*z),(x-130*z,y-120*z),(x-60*z,y-236*z),(x+60*z,y-236*z),(x+130*z,y-120*z),(x+116*z,y-20*z)],'#c8c4b8',lw=12,hatch=24,rim='#ffffff'); q.head(x,y,z,'#eabca0','#8a8478','bare',(-6,6),None,-.5,age=2,eye=23); q.shape([(x-94*z,y-40*z),(x-70*z,y-130*z),(x,y-150*z),(x+70*z,y-130*z),(x+94*z,y-40*z),(x+50*z,y-104*z),(x-50*z,y-104*z)],'#c8c4b8',lw=10,hatch=8); [q.line([(x+s*34*z+math.cos(a)*38*z,y+math.sin(a)*30*z) for a in np.linspace(0,6.28,14)[:-1]],9,closed=True,col=RED) for s in (-1,1)]; q.line([(x-28*z,y+98*z),(x,y+92*z),(x+28*z,y+98*z)],11,col='#a83a4a'); [q.oval(x+a*z,y+(168+abs(a)*-.25)*z,13*z,13*z,CRM,lw=6) for a in (-60,-36,-12,12,36,60)]
    q.box(-B,1260,LW,900,'#7a5a3a',lw=14,hatch=30,rim='#dca070'); at(q,540,1390,0,.62,lambda:paper(q,0,0,1,1.57,2)) if 0 else None; q.shape([(160,1290),(900,1290),(1000,1560),(70,1560)],PAR,lw=13,hatch=12,**K); [q.line(P,15,col=RED) for P in ([(300,1330),(480,1380),(560,1500)],[(820,1330),(640,1380),(600,1440)])]; q.arm([(330,1120),(180,1260),(400,1370)],[150,130,90],TEA,lw=12,rim='#a0e0d8'); q.hand(410,1370,1.3,'#eabca0',-1.35,1); return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,780),seed=38,word_y=1640)
def S_nine():
    def m(sd,n,z): A=table(sd); M=Layer(1); q=Pen(M.c,sd+1); paper(q,540,780,z,.02,n); return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,780),seed=sd,word_y=1560)
    return Swap(m(39,3,1.1),m(41,12,1.3))
def S_curve():
    A=night(43,560,old=False,moon=(840,170)); M=Layer(1); q=Pen(M.c,44); q.shape([(-B,2200),(-B,620),(200,560),(700,590),(W+B,550),(W+B,2200)],MOS2,lw=13,hatch=60,rim='#9ac07a')
    for k in range(6): y=700+k*k*26+k*80; w=16+k*13; P=[(-B,y+90+k*20),(200,y+10),(540,y-20),(880,y+20),(W+B,y+110+k*20)]; q.line(P,w*1.7,col='#2a0c10',taper=False); q.line(P,w,col='#a84a44',taper=False); z=.16+k*.09; [q.house(x,y-30-h*1.0,190*z*1.3,h,(TEA,PLM,'#7a6a4a')[(k+j)%3],roof='#3a2430',lit=LIT) for j,x in enumerate(np.arange(-160+(k%2)*90,1200,300-k*-20)) for h in (200*z*1.3,)]
    return Shot([A,M],(1,1.14,-16,16,0,0),focus=(540,900),seed=45,word_y=1560)
def S_door():
    def dr(sd,soft):
        A=night(sd,1300,old=False,moon=None); M=Layer(1); q=Pen(M.c,sd+1); q.box(-B,-B,LW,2500,PLM,lw=10,hatch=80); [q.line([(-B,y),(W+B,y+3)],6,a=.5) for y in range(-200,2100,70)]; glow(M.c,540,500,700,LIT,.3)
        q.box(170,120,740,1700,PAR2,lw=18,hatch=20,rim='#fff0c0'); q.box(230,190,620,1640,SK if soft else RED,lw=16,hatch=40,shade=(40,14),rim='#ffe0c0' if soft else '#ff9a8a'); [q.box(x,y,220,h,SK2 if soft else '#b02a30',lw=11,shade=(12,12)) for x in (290,570) for y,h in ((260,330),(1090,520))]
        if soft:
            [q.line([(270+k*6,y),(540,y+30+k*6),(810-k*6,y)],8,col='#8a4a34') for k,y in enumerate((230,640,1040,1660))]; q.shape([(430,820),(540,780),(660,830),(680,960),(560,1030),(430,970)],SK2,lw=12,hatch=14,shade=(-16,-16)); [q.arm([(980-k*6,900+k*64),(820,850+k*58),(600+k*14,846+k*50)],[84,74,58],SK,lw=12,rim='#ffe0c0',shade=(6,8)) for k in range(4)]; sleeve(q,[(1400,1350),(1200,1150),(960,1010)],[260,230,170]); [q.line([(420+k*80,700),(400+k*80,640),(430+k*80,580)],11,col='#ffe8c8',a=.9) for k in range(4)]
        else: q.box(440,700,200,60,LIT,lw=12,shade=None); q.oval(790,900,30,30,LIT,lw=10); sleeve(q,[(-200,1400),(60,1180),(330,990)],[260,220,160]); q.oval(410,930,92,84,SK,lw=13,hatch=8,rim='#ffe0c0'); [q.line([(390+k*36,880+k*6),(400+k*36,930+k*6)],9) for k in range(3)]; [q.line([(520+math.cos(a)*50,880+math.sin(a)*50),(520+math.cos(a)*110,880+math.sin(a)*110)],12,col='#ffffff') for a in (-1.2,-.5,.2,.8)]
        return Shot([A,M],(1,1.14,0,0,0,0),focus=(540,860),seed=sd,word_y=1500)
    return Swap(dr(46,False),dr(48,True))
def S_pulse():
    A,p=bg(50,'#8a4a44',.9); [p.line([(x,-B),(x+p.r.uniform(-60,60),700),(x+p.r.uniform(-60,60),2200)],8,a=.5) for x in range(-200,1300,110)]; M=Layer(1); q=Pen(M.c,51); [q.arm(P,w,'#6a3a6a',lw=12,hatch=10,rim='#c08ac0') for P,w in (([(-B,700),(250,820),(540,1100),(800,1200),(W+B,1150)],[70,90,110,90,70]),([(540,1100),(420,1400),(460,2200)],[90,76,60]),([(250,820),(300,500),(200,-200)],[70,56,40]))]; glow(M.c,540,1080,420,'#ff6a5a',.5); [q.line([(540+math.cos(a)*R_,1080+math.sin(a)*R_*.55) for a in np.linspace(.2+j,2.2+j,8)],11,col='#ffd0c0',a=.8) for R_ in (290,400) for j in (0,3.1)]
    for s in (-1,1): X=540+s*130; q.shape([(X-70,1080),(X-84,860),(X-60,740),(X+60,740),(X+84,860),(X+70,1080),(X,1110)],'#2a1a1c',lw=14,hatch=12,rim='#8a7a7a'); q.arm([(X,780),(X-s*6,420),(X-s*20,-B)],[130,150,180],'#3a2a34',lw=14,hatch=20,rim='#8a7a9a'); [q.line([(X-34,790+k*44),(X+34,806+k*44)],9,col=CRM) for k in range(3)]
    return Shot([A,M],(1,1.14,0,0,0,0),focus=(540,1000),seed=52,sway=16,word_y=1500)
def S_tower():
    A=night(53,1500,old=False,moon=(190,230)); p=Pen(A.c,54); [p.house(x,1500-h,w,h,c_,roof='#3a2430',lit=LIT) for x,w,h,c_ in ((-220,150,150,TEA),(0,140,190,PLM),(820,150,170,'#7a6a4a'),(1000,170,210,TEA))]; M=Layer(1); q=Pen(M.c,55); q.box(260,900,560,1300,GRY,lw=16,hatch=60,shade=(70,0),rim='#c8d0c0'); [q.box(260+(j%2)*60+i*130,950+j*90,120,80,('#686c64','#545850')[(i+j)%2],lw=6,shade=(4,4)) for j in range(12) for i in range(4)]; q.box(300,330,480,580,'#1c1a22',lw=14,shade=None); glow(M.c,540,560,420,LIT,.5); q.shape([(470,400),(610,400),(640,520),(440,520)],LIT,lw=11,hatch=6); me(q,540,660,.95,(0,14),'o',1.6,arms=False,hands=None,h=200); q.box(300,840,480,170,GRY,lw=12,hatch=10); q.box(240,860,600,80,GRY,lw=14,rim='#c8d0c0'); [q.hand(540+s*150,850,1.1,SK,-s*.1,s) for s in (-1,1)]; [q.box(x,330,70,560,GRY,lw=13,rim='#c8d0c0',shade=(14,0)) for x in (250,760)]; q.shape([(200,340),(540,-120),(880,340)],UNI,lw=16,hatch=30,rim='#a8c8f0',**K); return Shot([A,M],(1,1.16,0,0,0,0),focus=(540,660),seed=56,word_y=1420)
def S_lines():
    A,p=bg(57,MOS,.7); [p.foliage(p.r.uniform(-250,1330),p.r.uniform(-250,2150),p.r.uniform(60,120),p.r.uniform(50,90),('#16281e','#1f3a2a')[int(p.r.integers(0,2))],lobes=8,leaves=3) for _ in range(90)]; shadow(A.c,.5); B_=[A]
    def g(z,y,sd,fc,w_): M=Layer(1); q=Pen(M.c,sd); hand_(q,560,y,z,True); return Shot([A,M],w_,focus=fc,seed=sd,word_y=1600)
    a=g(2.1,760,58,(540,800),(1.02,1.10,0,0,0,0)); b=g(.98,1010,60,(540,860),(1,1.10,0,0,0,0)); return Swap(a,b)
def S_fold():
    A=room(62); M=Layer(1); q=Pen(M.c,63); me(q,560,640,1.3,(-2,13),'shout',1.5,arms=False,hands=None); glow(M.c,540,1150,420,LIT,.25); q.shape([(250,1000),(540,1080),(830,1000),(860,1330),(540,1420),(220,1330)],PAR,lw=14,hatch=20,rim='#fff0c0',**K); q.line([(540,1080),(540,1420)],9,smooth_=False); [q.line(P,15,col=RED) for P in ([(300,1080),(420,1160),(500,1340)],[(780,1080),(660,1150),(600,1320)],[(290,1230),(400,1290),(430,1370)])]; [(sleeve(q,[(560+s*200,960),(560+s*420,1150),(560+s*350,1250)],[150,130,100]),q.hand(540+s*310,1230,1.5,SK,s*1.2,s)) for s in (-1,1)]; a=Shot([A,M],(1,1.12,0,0,0,0),focus=(540,860),seed=64,word_y=1560,sway=12)
    A=table(65); M=Layer(1); q=Pen(M.c,66); sleeve(q,[(500,2200),(520,1700),(540,1330)],[440,380,310]); q.shape([(360,1380),(290,1100),(300,800),(420,700),(660,700),(780,800),(790,1100),(720,1380)],SK,lw=16,hatch=24,rim='#ffe0c0',shade=(30,16)); [q.arm([(330+k*138,760),(324+k*140,620-abs(k-1.5)*-20),(372+k*118,690),(380+k*112,940)],[126,134,124,96],SK,lw=14,hatch=7,rim='#ffe0c0',shade=(12,8)) for k in range(4)]; q.arm([(290,1170),(330,1040),(520,1010),(660,1050)],[130,134,120,84],SK,lw=14,hatch=8,rim='#ffe0c0',shade=(8,14)); [q.line([(540+math.cos(t)*420,900+math.sin(t)*440),(540+math.cos(t)*520,900+math.sin(t)*540)],14,col='#fff0c0') for t in (-2.6,-2.1,-1.57,-1.0,-.5)]; return Swap(a,Shot([A,M],(1.1,1.0,0,0,0,0),focus=(540,900),seed=67,sway=14,word_y=1560))
def S_open():
    A=room(68); M=Layer(1); q=Pen(M.c,69); me(q,540,640,1.55,(0,15),'worry',1.8,arms=False,hands=None,eye=29); glow(M.c,540,1230,520,LIT,.5); F=Layer(1.1); f=Pen(F.c,70); sleeve(f,[(-60,1900),(160,1620),(330,1440)],[230,200,150]); f.shape([(300,1430),(420,1280),(620,1240),(780,1290),(760,1420),(600,1500),(400,1530)],SK,lw=14,hatch=14,rim='#ffe0c0'); [f.arm([(640+k*36,1270+k*36),(740+k*30,1160+k*44),(700+k*40,1080+k*52)],[74,66,50],SK,lw=12,hatch=4,rim='#ffe0c0') for k in range(4)]; f.arm([(440,1300),(470,1170),(560,1120)],[86,76,56],SK,lw=12,rim='#ffe0c0'); return Shot([A,M,F],(1,1.14,0,0,0,0),focus=(540,860),seed=71,word_y=1620)
def S_lights():
    A,p=bg(72,'#171d18',.7); glow(A.c,540,900,900,LIT,.25); M=Layer(1); q=Pen(M.c,73); sleeve(q,[(500,2400),(510,2000),(530,1720)],[520,500,480]); hand_(q,560,1010,1.05,False); glow(M.c,540,1020,460,LIT,.15); return Shot([A,M],(1,1.24,0,0,0,0),focus=(540,1000),seed=74,word_y=1620)
def S_end():
    A,p=bg(75,SK,.8); [p.line([(X,Y),(X+p.r.uniform(20,60),Y+p.r.uniform(-20,20))],5,col=SK2) for X,Y in [(p.r.uniform(-B,W+B),p.r.uniform(-B,2100)) for _ in range(110)]]; glow(A.c,540,900,800,LIT,.35); shadow(A.c,.5); M=Layer(1); q=Pen(M.c,76)
    for P,w in (([(-B,1500),(200,1290),(560,1240),(900,1330),(W+B,1560)],150),([(-B,560),(300,440),(700,470),(W+B,340)],70)): q.line(P,w*1.25,col='#4a1c14',taper=False); q.line(P,w,col='#8a4a34',taper=False)
    [(glow(M.c,x,y-h*.5,w*1.2,LIT,.4),q.house(x-w/2,y-h,w,h,c_,roof='#3a2430',lit='#ffe89a')) for x,y,w,h,c_ in ((130,1230,200,260,TEA),(930,1240,210,280,PLM),(200,420,140,170,PLM),(520,400,130,170,TEA),(860,420,140,180,'#7a6a4a'))]; me(q,540,820,.72,(0,-17),'o',1.8,h=420,legs=160,eye=29); a=Shot([A,M],(1,1.1,0,0,0,0),focus=(540,900),seed=77,word_y=1600)
    A=Layer(.6); p=Pen(A.c,78,lw=10); p.sky('#0a1414','#2a3a2c',hor=1500,clouds=2,tint='#1c2c28',stars=30); glow(A.c,540,760,900,LIT,.25); me(p,540,620,2.75,(0,15),'o',1.9,arms=False,hands=None,eye=33,body=False); M=Layer(1); q=Pen(M.c,79); q.box(-B,1560,LW,900,'#8a4a44',lw=14,hatch=40,rim='#e09a84'); [q.house(x,1570-h,w,h,c_,roof='#3a2430',lit='#ffe89a') for x,w,h,c_ in ((-170,230,330,TEA),(90,170,230,PLM),(820,170,250,'#7a6a4a'),(1000,240,350,PLM))]
    F=Layer(1.15); f=Pen(F.c,80); z=.62; x,y=540,1420; bareback(f,x,y,z,SK2,BRD,UNI,h=420,legs=150); f.shape([(x-106*z,y-60*z),(x-122*z,y-120*z),(x-60*z,y-186*z),(x+60*z,y-186*z),(x+122*z,y-120*z),(x+106*z,y-60*z)],UNI,lw=7,hatch=8,rim='#a8c8f0'); return Swap(a,Shot([A,M,F],(1,1.2,0,0,0,0),focus=(540,760),seed=81,word_y=1240,sway=10,grade=1.4))
if __name__=='__main__': main(globals(),{'map': 0.66, 'line': 0.58, 'there': 0.95, 'houses': 0.9, 'lamps': 0.88, 'nobody': 0.62, 'hall': 0.7, 'nine': 0.56, 'door': 0.66, 'pulse': 0.86, 'lines': 0.85, 'fold': 0.86, 'open': 0.9, 'lights': 0.85, 'end': 0.85})
