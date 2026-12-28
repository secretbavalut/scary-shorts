import sys; from ink import *
CREAM='#c9c0a0'; BUS='#8a2f2c'; BUS2='#c9b98a'; LIT='#efc255'; COAT='#565d66'; PALE='#a9b6b0'
# ---------------- people of this story ----------------
def driver(p,x,y,z,look=(4,3),mouth='worry',brow=1,body=True,turn=0,**k):
    if body: p.coat(x,y+138*z,z,'#2f4a6b',hands='#c09068',shirt='#b8bfc4',tie='#1d2430',rim='#6f8fae')
    p.head(x,y,z,'#c09068','#24364e','cap',look,mouth,brow,age=1,turn=turn)
    p.shape([(x-46*z,y+72*z),(x-20*z,y+58*z),(x,y+64*z),(x+20*z,y+58*z),(x+46*z,y+72*z),(x+22*z,y+80*z),(x-22*z,y+80*z)],'#5b524c',lw=5*z,shade=(3*z,3*z))
def tall(p,x,y,z,look=(0,0),body=True,grin=1.0,w=.86,hat=True,**k):
    """the extra passenger: long narrow face, no lids, too much smile. y = eye line"""
    c=p.c
    if body: p.coat(x,y+205*z,z,COAT,shirt='#1c1f24',w=w,rim='#93a3b4',buttons=3,hatch=46,neck=PALE,hands=PALE,arm_len=1.25,**k)
    p.shape([(x-66*z,y-60*z),(x-54*z,y-128*z),(x,y-150*z),(x+54*z,y-128*z),(x+66*z,y-60*z),(x+70*z,y+20*z),(x+58*z,y+110*z),(x+34*z,y+186*z),(x+10*z,y+214*z),(x-10*z,y+214*z),(x-34*z,y+186*z),(x-58*z,y+110*z),(x-70*z,y+20*z)],PALE,shade=(22*z,6*z),lw=8*z,hatch=14,rim='#dfeae2')
    for i in (-1,1):
        glow(c,x+i*29*z,y+2*z,46*z,'#0a0e10',.95,1.1); p.line([(x+i*52*z,y+46*z),(x+i*46*z,y+80*z),(x+i*40*z,y+100*z)],4*z)
        p.line([(x+i*10*z,y-32*z),(x+i*34*z,y-44*z),(x+i*60*z,y-30*z)],7*z)
    p.eyes(x,y,z,look,r=20,pr=3.4,gap=29)
    p.line([(x-2*z,y+34*z),(x-12*z,y+76*z),(x+2*z,y+84*z)],5*z)
    p.teeth(x,y+134*z,(66+40*grin)*z,44*z,z,open_=1,curve=26*grin*z,n=9,col='#d8cf98')
    for i in (-1,1): p.line([(x+i*(40+20*grin)*z,y+92*z),(x+i*(52+16*grin)*z,y+112*z),(x+i*(48+14*grin)*z,y+138*z)],4*z)
    for j in range(3): p.line([(x-38*z,y+(-72-14*j)*z),(x,y+(-78-14*j)*z),(x+38*z,y+(-72-14*j)*z)],3.4*z)
    if hat=='cap':
        p.shape([(x-84*z,y-66*z),(x-104*z,y-118*z),(x-60*z,y-164*z),(x+60*z,y-164*z),(x+104*z,y-118*z),(x+84*z,y-66*z)],'#24364e',lw=7*z,rim='#5a708a'); p.shape([(x-88*z,y-60*z),(x,y-82*z),(x+88*z,y-60*z),(x,y-46*z)],'#12151a',lw=6*z); p.oval(x,y-112*z,15*z,18*z,'#c79a2f',lw=4*z)
    elif hat:
        p.shape([(x-62*z,y-92*z),(x-60*z,y-196*z),(x-20*z,y-216*z),(x+20*z,y-210*z),(x+60*z,y-196*z),(x+62*z,y-92*z)],'#2b3036',lw=7*z,hatch=14,rim='#66727e',smooth_=False); p.shape([(x-116*z,y-84*z),(x-60*z,y-104*z),(x+60*z,y-104*z),(x+116*z,y-84*z),(x+50*z,y-72*z),(x-50*z,y-72*z)],'#22262b',lw=7*z,rim='#66727e',shade=(4*z,4*z))
    if body:
        for i in (-1,1): p.shape([(x+i*36*z,y+176*z),(x+i*96*z,y+214*z),(x+i*84*z,y+290*z),(x+i*20*z,y+250*z)],COAT,smooth_=False,lw=6*z,shade=(10*z,4*z),rim='#93a3b4')
RID=[('#8a5a3c','#1b1719','messy','#7d5a24'),('#c99a76','#5a2e1e','long','#7a2f35'),('#b98a63','#8c8a84','short','#3e5a44'),('#6e4630','#14110f','short','#96702c'),('#c99a76','#3b4a63','beanie','#4a4f6a'),('#a97850','#22181a','long','#2f5c5a')]
def rider(p,i,x,y,z,look=(4,2),mouth='flat',brow=0,h=1200,**k):
    sk,ha,st,co=RID[i%6]; k.setdefault('pattern',('plaid','knit','stripe','plaid','stripe','knit')[i%6]); p.coat(x,y+138*z,z,co,h=h,hatch=16,shirt='#a39c88',neck=sk,hands=sk,**k); p.head(x,y,z,sk,ha,st,look,mouth,brow,age=i%2); 
    if mouth=='flat': p.line([(x-22*z,y+88*z),(x,y+86*z),(x+24*z,y+88*z)],6*z)

# ---------------- the bus ----------------
def busfront(p,x,y,s,faces=(),beam=True,dead=False):
    """front view, x = centre, y = road line, s=1 is 560 wide and 800 tall"""
    c=p.c; q=lambda a,b:(x+a*s,y+b*s); P=lambda *z:[q(*k) for k in z]
    glow(c,x,y,520*s,'#000000',.8,.16)
    for i in (-1,1): p.shape(P((i*250,-10),(i*150,-10),(i*150,-120),(i*250,-120)),'#15171a',lw=7*s)
    p.shape(P((-285,-90),(-292,-560),(-262,-770),(-200,-812),(200,-812),(262,-770),(292,-560),(285,-90)),BUS,smooth_=False,lw=11*s,shade=(40*s,10*s),hatch=30,rim='#d8695c')
    p.shape(P((-280,-330),(-284,-400),(284,-400),(280,-330)),BUS2,smooth_=False,lw=6*s,shade=(30*s,0))
    # destination board
    p.shape(P((-170,-795),(170,-795),(170,-700),(-170,-700)),'#0c0e10',smooth_=False,lw=7*s,shade=None); text(c,'9',x,y-712*s,96*s,'HorrorWord','#ffcf4a' if not dead else '#6a5a30'); 
    if not dead: glow(c,x,y-748*s,170*s,'#ffcf4a',.30,.5)
    glass='#0f1c24' if dead else '#c98f2e'
    def cab(c):
        if not dead: vgrad(c,x-300*s,y-690*s,600*s,300*s,[(0,'#f7cf66',1),(.6,'#b98434',1),(1,'#4a3217',1)])
        for i in range(-3,4): rect(c,x+i*62*s-4*s,y-690*s,8*s,300*s,'#3a2816',.6)
        for (fx,k) in faces: tall(p,x+fx*s,y-(575 if k=='t' else 560)*s,.40*s,hat='cap' if k=='n' else True) if k in 'tn' else (driver(p,x+fx*s,y-560*s,.55*s,(0,0),'grit',1) if k=='d' else None)
        if not dead: glow(c,x,y-690*s,240*s,'#ffe9a8',.5)
    p.shape(P((-250,-420),(-256,-672),(256,-672),(250,-420)),glass,smooth_=False,lw=11*s,shade=None,inner=cab); p.line(P((0,-672),(0,-420)),9*s,smooth_=False,taper=False)
    for i in (-1,1): p.line(P((i*30,-428),(i*120,-440),(i*215,-436)),7*s); p.shape(P((i*292,-640),(i*340,-650),(i*344,-540),(i*296,-536)),'#23272c',lw=6*s,smooth_=False)
    for j in range(5): p.line(P((-110,-300+j*26),(110,-300+j*26)),7*s,smooth_=False,taper=False)
    p.shape(P((-120,-312),(120,-312),(120,-182),(-120,-182)),'#00000000'[:7],smooth_=False,lw=6*s,shade=None,outline=True) if False else None
    for i in (-1,1):
        p.oval(*q(i*200,-240),46*s,46*s,'#ffe59a' if not dead else '#59625f',lw=8*s,shade=None); 
        if not dead: glow(c,*q(i*200,-240),(250 if beam else 170)*s,'#ffe9b0',.5)
        p.oval(*q(i*200,-160),18*s,14*s,'#c9702c',lw=5*s)
    p.shape(P((-296,-120),(296,-120),(290,-62),(-290,-62)),'#8d9698',smooth_=False,lw=8*s,shade=(0,16*s)); p.box(x-62*s,y-116*s,124*s,46*s,'#d6cfae',lw=5*s,shade=None); text(c,'HC 09',x,y-80*s,34*s,'HorrorWord','#1b1d20')
    for _ in range(9): a,b=p.r.uniform(-270,270),p.r.uniform(-380,-130); p.line(P((a,b),(a+18,b+8),(a+30,b+2)),4*s,a=.7)
def busside(p,x,y,s,win,door=None,dead=False,n=6):
    """side view, x = left, y = road; win(i) draws in window i given (p,cx,cy,s)"""
    c=p.c; L=(230*n+260)*s; q=lambda a,b:(x+a*s,y+b*s)
    p.shape([q(0,-80),q(0,-640),q(50,-700),(x+L-60*s,y-700*s),(x+L,y-640*s),(x+L,y-80*s)],BUS,smooth_=False,lw=11*s,shade=(0,-40*s),hatch=30,rim='#d8695c'); p.box(x+6*s,y-330*s,L-12*s,44*s,BUS2,lw=6*s,shade=None)
    for i in range(n):
        X=x+(60+i*230)*s
        if door==i:
            def di(c): vgrad(c,X,y-620*s,190*s,560*s,[(0,'#f7cf66',1),(1,'#7a5424',1)]); [rect(c,X,y-(110+60*j)*s,190*s,12*s,'#2a1c10') for j in range(2)]
            p.box(X-6*s,y-620*s,200*s,560*s,'#0f1a20' if dead else LIT,lw=9*s,shade=None,inner=None if dead else di); p.box(X-34*s,y-616*s,30*s,550*s,'#6b2422',lw=6*s); p.box(X+194*s,y-616*s,30*s,550*s,'#6b2422',lw=6*s)
            continue
        def wi(c,i=i,X=X):
            if not dead: vgrad(c,X,y-620*s,190*s,250*s,[(0,'#f7cf66',1),(.7,'#b98434',1),(1,'#5a3d1b',1)])
            if win: win(p,i,X+95*s,y-500*s,s)
        p.box(X,y-620*s,190*s,250*s,'#13222b' if dead else LIT,lw=9*s,shade=None,inner=wi)
        if not dead: glow(c,X+95*s,y-500*s,230*s,'#f0b93a',.22)
        else: p.line([(X+30*s,y-400*s),(X+110*s,y-600*s)],8*s,col='#5b7684',a=.5)
    for a in (300,230*n-60): p.oval(x+a*s,y-60*s,88*s,88*s,'#15171a',lw=9*s); p.oval(x+a*s,y-60*s,42*s,42*s,'#6d7678',lw=6*s); p.oval(x+a*s,y-60*s,14*s,14*s,'#2c3033',lw=4*s)

# ---------------- places ----------------
def night(seed,hor=1180,houses=True,dawn=False):
    L=Layer(.55); p=Pen(L.c,seed); p.sky(hor=hor,**(dict(top='#33455a',low='#a59c84',tint='#6d7a86',stars=0) if dawn else {}))
    for i in range(8): p.foliage(-220+i*215+p.r.uniform(-30,30),hor-190+p.r.uniform(-60,30),170,p.r.uniform(190,320),'#1c332a' if not dawn else '#34473c',leaves=16,rim='#35564a')
    for i in range(9): p.foliage(-240+i*190+p.r.uniform(-30,30),hor-40,140,p.r.uniform(80,120),'#1f3a2c' if not dawn else '#3c5244',leaves=10)
    if houses: p.house(-60,hor-230,230,240,'#3b5266'); p.house(830,hor-210,260,220,'#5a4a3a')
    for x in (300,770): 
        p.box(x-8,hor-620,16,640,'#2c241e',lw=5,shade=(5,0)); p.line([(x-90,hor-560),(x+90,hor-566)],10,smooth_=False)
    for k in (0,30): p.line([(-240,hor-690+k),(40,hor-600+k),(300,hor-570+k),(540,hor-520+k),(770,hor-570+k),(1040,hor-610+k),(1330,hor-690+k)],3.4)
    c=L.c; vgrad(c,-B,hor,LW,LH,[(0,'#20352a',1),(.12,'#1a2b24',1),(1,'#101a18',1)]); p.line([(-B,hor),(540,hor-3),(W+B,hor)],6); p.grass(-B,W+B,hor+30,60,40)
    return L
def road(p,vx=540,hor=1180,wb=900,col='#39434b'):
    p.shape([(vx-26,hor),(vx+26,hor),(vx+wb,2180),(vx-wb,2180)],col,smooth_=False,lw=8,shade=None); 
    for a,b in ((.06,.11),(.18,.28),(.42,.62),(.8,1.1)): Y=lambda t:hor+(2180-hor)*t; p.shape([(vx-4-22*a,Y(a)),(vx+4+22*a,Y(a)),(vx+4+22*b,Y(b)),(vx-4-22*b,Y(b))],'#b8ac7c',smooth_=False,lw=4,shade=None)
    p.cracks(vx-wb*.5,vx+wb*.5,hor+160,2100,18)
def tree_front(side=1,seed=5,x=None):
    L=Layer(1.35); p=Pen(L.c,seed,lw=9); x=(1050 if side>0 else 30) if x is None else x; p.trunk(x,130,lean=30*side); 
    p.arm([(x,120),(x-150*side,20),(x-330*side,-10),(x-480*side,-60)],[70,46,26,8],'#3a2a20',lw=8,rim='#a8743a'); p.arm([(x-160*side,20),(x-240*side,90),(x-300*side,120)],[30,16,5],'#3a2a20',lw=6); p.grass(-B,W+B,1930,70,110); return L
def seats(p,rows,col='#4a5f4c'):
    for x,y,z in rows: p.shape([(x-105*z,y+300*z),(x-112*z,y+30*z),(x-80*z,y-20*z),(x+80*z,y-20*z),(x+112*z,y+30*z),(x+105*z,y+300*z)],col,lw=8*z,hatch=16,rim='#7f9a80'); p.line([(x-70*z,y+40*z),(x,y+30*z),(x+70*z,y+40*z)],4*z)
def interior(seed,vx=540,vy=880,lit=True):
    """looking down the aisle"""
    L=Layer(.8); p=Pen(L.c,seed); c=L.c; rect(c,-B,-B,LW,LH,'#26352f')
    f=lambda x,y,t:(lerp(x,vx,t),lerp(y,vy,t)); T=.70
    p.shape([(-60,-80),(1140,-80),f(1140,-80,T),f(-60,-80,T)],'#4a4a3c',smooth_=False,lw=7,shade=None); p.shape([(-60,2060),(1140,2060),f(1140,2060,T),f(-60,2060,T)],'#20262a',smooth_=False,lw=7,shade=None)
    for i in (0,1): X=-60 if i==0 else 1140; p.shape([(X,-80),(X,2060),f(X,2060,T),f(X,-80,T)],'#33483f',smooth_=False,lw=7,shade=None,hatch=20)
    for i in (0,1):       # windows
        X=-60 if i==0 else 1140
        for a,b in ((.02,.26),(.32,.48),(.53,.63)): 
            q=[f(X,330,a),f(X,330,b),f(X,1010,b),f(X,1010,a)]; p.shape(q,'#14263a',smooth_=False,lw=9,shade=None); m=[f(X,430,a+.03),f(X,700,b-.03)]; p.line(m,5,col='#4c6c86',a=.6,smooth_=False)
    x0,y0=f(-60,-80,T); x1,y1=f(1140,2060,T); p.box(x0,y0,x1-x0,y1-y0,'#2b3d36',lw=8,shade=None); p.box(x0+44,y0+90,x1-x0-88,190,'#101c2b',lw=8,shade=None)
    for i in range(4):    # ceiling lamps
        a,b=(.05,.2,.38,.55)[i],(.14,.28,.45,.6)[i]; p.shape([f(430,-80,a),f(650,-80,a),f(650,-80,b),f(430,-80,b)],'#fff0b8' if lit else '#4b5148',smooth_=False,lw=6,shade=None); 
        if lit: X,Y=f(540,-80,(a+b)/2); glow(c,X,Y+20,380*(1-a),'#ffdf8a',.35)
    for i in (0,1):       # rails + straps
        X=250 if i==0 else 830; p.line([f(X,120,0),f(X,120,T)],13,col='#9aa39b',smooth_=False,taper=False); 
        for t in (.12,.3,.44,.55): a,b=f(X,120,t); z=1-t; p.line([(a,b),(a+4*z,b+90*z)],8*z); p.oval(a+4*z,b+118*z,26*z,30*z,'#1a2420',lw=9*z,shade=None)
    return L
def room(seed,col='#24432f'):
    L=Layer(.7); p=Pen(L.c,seed); c=L.c; rect(c,-B,-B,LW,LH,col); p.boards(-B,W+B,-B,1500,col,86); vgrad(c,-B,-B,LW,900,[(0,'#05080a',.75),(1,'#05080a',0)]); return L,p

# ---------------- shots ----------------
def S_bus():
    A=night(1); M=Layer(1.0); p=Pen(M.c,2); road(p); busfront(p,540,1560,.98,faces=((150,'t'),(-120,'d'))); return Shot([A,M,tree_front(-1,5)],(1.02,1.16,30,-20,10,-10),focus=(600,980),seed=1,punch=(1.75,690,960))
def queue(p,xs,z0,y,look,extra=None):
    for i,(x,d) in enumerate(xs): rider(p,i+d,x,y+p.r.uniform(-16,16),z0,look,'flat',0)
def S_board():
    A=night(3,1080,False); M=Layer(1.0); p=Pen(M.c,4); rect(M.c,-B,1440,LW,900,'#343d44'); p.line([(-B,1440),(W+B,1440)],7,smooth_=False); p.cracks(-200,1200,1500,2000); busside(p,430,1500,1.12,lambda p,i,x,y,s:None,door=0)
    p.coat(640,1010+138*.62,.62,'#2f4a6b',shirt='#b8bfc4',tie='#1d2430',rim='#6f8fae',h=560,legs=330,hands='#c09068'); driver(p,640,1010,.62,(-8,6),'smirk',0,body=False); p.shape([(748,1370),(812,1360),(820,1450),(756,1460)],'#d6c795',smooth_=False,lw=5)
    F=Layer(1.35); q=Pen(F.c,6); rider(q,4,360,960,.82,(10,2)); rider(q,1,170,1000,1.0,(10,0)); rider(q,2,-60,1040,1.2,(10,0)); glow(F.c,560,900,420,'#f0b93a',.12); return Shot([A,M,F],(1.05,1.10,40,-50,0,0),seed=2)
def S_off():
    A=night(5,1080,False); M=Layer(1.0); p=Pen(M.c,6); rect(M.c,-B,1500,LW,900,'#343d44'); p.line([(-B,1500),(W+B,1500)],7,smooth_=False); busside(p,-640,1560,1.12,lambda p,i,x,y,s:None,door=4)
    tall(p,560,860,.80,(-6,2),grin=.7,h=760,legs=330); F=Layer(1.35); q=Pen(F.c,8); rider(q,3,250,1090,1.0,(-8,4)); rider(q,0,930,1130,1.12,(8,4)); return Shot([A,M,F],(1.02,1.24,-10,-14,0,30),focus=(560,900),seed=3)
def S_stop():
    A=night(7); M=Layer(1.0); p=Pen(M.c,8); rect(M.c,-B,1420,LW,900,'#3a444b'); p.line([(-B,1420),(W+B,1420)],7,smooth_=False); p.cracks(-200,1200,1470,2000,30)
    for x in (270,830): p.box(x,760,22,700,'#4d5a60',lw=6,shade=(7,0))
    p.box(290,860,540,430,'#1c2f3c',lw=6,shade=None); p.line([(340,1250),(520,900)],8,col='#56758a',a=.5); p.line([(400,1250),(560,940)],4,col='#56758a',a=.5); p.shape([(210,770),(250,690),(880,690),(920,770)],'#5a3034',smooth_=False,lw=9,shade=(0,16),hatch=14,rim='#a85a56'); p.box(300,1290,500,36,'#6b4a2c',lw=7); p.box(340,1326,24,110,'#2a2f33',lw=5); p.box(740,1326,24,110,'#2a2f33',lw=5)
    p.box(120,640,20,830,'#4d5a60',lw=6,shade=(6,0)); p.oval(130,600,86,86,'#d6cfae',lw=9,shade=(14,8)); text(M.c,'9',124,642,110,'HorrorWord','#7d2422')
    # something left on the bench: only the hat
    p.shape([(500,1236),(504,1186),(536,1172),(572,1180),(588,1236)],'#2b3036',lw=6,hatch=6,smooth_=False); p.shape([(456,1262),(500,1236),(590,1236),(634,1262),(590,1280),(500,1280)],'#22262b',lw=6)
    F=tree_front(1,9); q=Layer(.95); pp=Pen(q.c,10); pp.lamp(960,520,1000,1.1); return Shot([A,q,M,F],(1.0,1.20,0,0,0,-30),focus=(540,1180),seed=4)
def S_witness():
    A,p=room(11,'#2b4436'); c=A.c; p.box(80,240,260,330,'#0f1c2b',lw=9,shade=None); p.line([(210,240),(210,570)],7,smooth_=False); p.line([(80,405),(340,405)],7,smooth_=False); p.box(700,280,280,210,'#5a4326',lw=8); p.box(724,304,232,162,'#33505e',lw=5,shade=None)
    M=Layer(1.0); p=Pen(M.c,12); rider(p,1,190,900,1.12,(10,2),'worry',1); rider(p,3,890,880,1.16,(-10,2),'grit',1); F=Layer(1.3); q=Pen(F.c,13); rider(q,2,540,1010,1.3,(0,3),'worry',1); 
    q.shape([(400,1500),(690,1476),(706,1800),(416,1826)],'#d9d0b2',smooth_=False,lw=8,rim=None,shade=(10,10)); tall(q,556,1580,.42,body=False,grin=1); [q.hand(x,1700,1.1,'#b98a63',a,m) for x,a,m in ((410,-1.5,1),(706,1.5,-1))]
    glow(A.c,540,60,620,'#f0c860',.35); return Shot([A,M,F],(1.02,1.12,-20,20,0,0),focus=(540,1000),seed=5)
def S_row():
    A=interior(14); M=Layer(1.0); p=Pen(M.c,15); seats(p,[(410,1000,.62),(540,1000,.62),(670,1000,.62)],'#6b3a34'); tall(p,540,905,.56,(0,2),grin=.8,h=480,legs=420)
    seats(p,[(210,1130,1.0),(870,1130,1.0)]); F=Layer(1.5); q=Pen(F.c,16); seats(q,[(30,1400,1.7),(1050,1400,1.7)]); return Shot([A,M,F],(1.0,1.34,0,0,0,-10),focus=(540,930),seed=6)
def S_smile():
    A=Layer(.7); p=Pen(A.c,17); rect(A.c,-B,-B,LW,LH,'#31443a'); p.boards(-B,W+B,-B,2100,'#2d4036',150); glow(A.c,200,100,900,'#f0c860',.35)
    M=Layer(1.0); q=Pen(M.c,18,lw=10); tall(q,560,800,2.35,(-10,2),grin=1.0,w=1.0)
    F=Layer(1.4); c=F.c; f=Pen(c,19); 
    for x,w in ((60,90),(170,26),(700,60)): c.move_to(x,-B); c.line_to(x+w,-B); c.line_to(x+w-620,2180); c.line_to(x-620,2180); fill(c,'#a9c6d2',.10)
    f.box(-B,-B,B+54,LH,'#6b2422',lw=12,shade=(-14,0)); f.box(-B,1720,LW,500,'#6b2422',lw=12,shade=(0,-20)); 
    q.hand(170,1500,2.3,PALE,math.pi+.15,-1,long=1.35); return Shot([A,M,F],(1.0,1.22,0,0,20,-10),focus=(560,900),seed=7,sway=9)
def S_office():
    A,p=room(20); c=A.c; p.box(600,360,330,250,'#4a3624',lw=9); [p.box(626+(i%3)*96,384+(i//3)*110,80,92,'#c9c0a0',lw=5) for i in range(6)]; p.box(60,380,250,330,'#101c2b',lw=9,shade=None); [p.line([(60,380+k*33),(310,380+k*33)],8,smooth_=False,col='#58645c') for k in range(1,10)]
    M=Layer(1.0); q=Pen(M.c,21); q.coat(700,1010+0,1.15,'#6b5530',shirt='#cfc7b2',tie='#7a2422',rim='#b8975a'); q.head(700,870,1.15,'#c99a76','#6a6660','bald',(-8,2),'shout',-.6,age=1); q.shape([(-B,1430),(W+B,1400),(W+B,2200),(-B,2200)],'#5a3a22',smooth_=False,lw=10,hatch=30,shade=(0,-30),rim='#9a6a3c')
    q.shape([(420,1500),(690,1480),(730,1600),(440,1626)],'#d9d0b2',smooth_=False,lw=6); [q.line([(462+i*3,1524+i*24),(680+i*4,1508+i*24)],4,smooth_=False) for i in range(4)]; q.box(860,1390,90,110,'#23272c',lw=7); q.oval(905,1392,45,14,'#0b0d0f',lw=5)
    q.arm([(860,1200),(930,1330),(820,1440)],[100,84,60],'#6b5530',lw=8); q.hand(800,1440,1.15,'#c99a76',1.2)
    F=Layer(1.45); f=Pen(F.c,22); f.coat(200,1190,1.35,'#2f4a6b',lapel=False,rim='#6f8fae'); f.oval(200,1040,118,140,'#a87c58',lw=9); f.shape([(74,1040),(70,930),(120,860),(280,860),(330,930),(326,1040),(200,1070)],'#24364e',lw=9,hatch=12,rim='#6f8fae'); 
    c=F.c; f2=Pen(M.c,23); f2.line([(560,-B),(560,170)],9,smooth_=False); f2.shape([(440,330),(480,190),(640,190),(680,330)],'#c9962e',smooth_=False,lw=9,shade=(20,0)); glow(M.c,560,350,520,'#ffd870',.55,.8); return Shot([A,M,F],(1.02,1.10,-16,30,0,0),focus=(640,900),seed=8)
def S_cctv():
    A=Layer(.6); p=Pen(A.c,24); rect(A.c,-B,-B,LW,LH,'#161c20'); p.boards(-B,W+B,-B,2100,'#1a2226',130); M=Layer(1.0); q=Pen(M.c,25); c=M.c
    q.shape([(40,420),(1040,420),(1070,470),(1070,1450),(1040,1500),(40,1500),(10,1450),(10,470)],'#3d3a34',smooth_=False,lw=12,shade=(20,24),rim='#7f7868'); 
    def scr(c):
        rect(c,0,400,1100,1200,'#2f473f'); rect(c,0,1180,1100,400,'#24362f')
        for x in (110,330,550,770,990): q.box(x-86,560,172,220,'#0e1a18',lw=6,shade=None)
        for k,(x,y,z) in enumerate(((200,830,.52),(420,830,.52),(860,830,.52),(140,1020,.66),(400,1020,.66))): seats(q,[(x,y,z*1.05)],'#40584c'); sk,ha,st,co=RID[k]; q.coat(x,y+138*z,z,'#4d6459',hatch=6,shirt='#7f968a',h=400); q.head(x,y,z,'#93a89b','#1c2824',st,(2,2),'worry')
        x,y,z=760,960,1.0; seats(q,[(x,y+190,1.12)],'#40584c'); q.coat(x,y+130,z,'#6d8478',neck=None,hands=None,shirt='#050807',h=700,rim='#b8d0c2',buttons=3,hatch=30); q.oval(x,y+146,46,18,'#040706',lw=6,shade=None)
        q.shape([(x-62,y-10),(x-58,y-104),(x,y-122),(x+58,y-104),(x+62,y-10)],'#2a3a34',smooth_=False,lw=7,hatch=8,rim='#8aa496'); q.shape([(x-116,y),(x-60,y-22),(x+60,y-22),(x+116,y),(x+50,y+16),(x-50,y+16)],'#22302b',lw=7)
        for Y in range(400,1600,8): rect(c,0,Y,1100,3,'#000000',.22)
        c.arc(130,560,14,0,7); fill(c,'#d8392f'); text(c,'REC',165,576,44,'HorrorWord','#d6e6d8',align='l')
    q.shape([(90,500),(980,500),(1000,540),(1000,1370),(980,1410),(90,1410),(70,1370),(70,540)],'#2f473f',lw=12,smooth_=False,shade=None,inner=scr); glow(c,540,900,900,'#9fe0c0',.10); [q.oval(820+i*80,1455,18,18,'#8c8674',lw=5) for i in range(3)]
    def live(img,t,p_):
        Y=int((t*420)%1500)+300; img[Y:Y+46]=cv2.add(img[Y:Y+46],(16,24,16,0)); return img
    return Shot([A,M],(1.0,1.36,0,-60,0,20),focus=(720,980),seed=9,sway=5,live=live,punch=(1.4,700,1080))
def S_driver():
    A=interior(26); M=Layer(1.0); p=Pen(M.c,27); seats(p,[(210,1080,.9),(870,1080,.9)]); F=Layer(1.35); q=Pen(F.c,28); driver(q,540,930,1.5,(0,6),'grit',1); 
    q.shape([(150,1700),(260,1520),(540,1450),(820,1520),(930,1700),(960,1900),(860,1900),(800,1720),(540,1560),(280,1720),(220,1900),(120,1900)],'#14171a',lw=9,rim='#4d5a60'); q.hand(300,1540,1.5,'#c09068',2.6,1); q.hand(790,1540,1.5,'#c09068',-2.6,-1); return Shot([A,M,F],(1.02,1.14,14,-14,0,0),focus=(540,950),seed=10)
def mirrorframe(p,x,y,w,h,inn): p.shape([(x-w*.5,y-h*.38),(x-w*.44,y-h*.5),(x+w*.44,y-h*.5),(x+w*.5,y-h*.38),(x+w*.5,y+h*.38),(x+w*.44,y+h*.5),(x-w*.44,y+h*.5),(x-w*.5,y+h*.38)],'#22282c',lw=11,smooth_=False,shade=(8,12),rim='#7a8a92'); p.shape([(x-w*.45,y-h*.38),(x+w*.45,y-h*.38),(x+w*.45,y+h*.38),(x-w*.45,y+h*.38)],'#1a2a34',lw=8,smooth_=False,shade=None,inner=inn)
def windshield(seed,rain=False):
    A=night(seed,1020); p=Pen(A.c,seed+1); road(p,540,1020,1100); return A
def S_mirror():
    A=windshield(29); M=Layer(1.1); p=Pen(M.c,30); p.box(500,-B,60,B+420,'#22282c',lw=9)
    def inn(c):
        rect(c,0,300,1100,600,'#2b3d36'); [p.box(130+i*230,500,150,130,'#101c2b',lw=6,shade=None) for i in range(4)]; seats(p,[(250,720,.7),(830,720,.7),(540,690,.5)]); glow(c,540,480,420,'#ffdf8a',.4)
        # a strip of tape does not quite cover it
        tall(p,905,600,.36,(-4,2),grin=1)
        for y0,r in ((560,-.06),(650,.05),(735,-.03)): c.save(); c.translate(520,y0); c.rotate(r); p.shape([(-330,-44),(290,-44),(300,40),(-322,44)],'#b8ac84',smooth_=False,lw=6,shade=(4,8),hatch=6); c.restore()
    mirrorframe(p,540,620,960,440,inn); F=Layer(1.4); q=Pen(F.c,31); q.shape([(-B,1560),(540,1500),(W+B,1560),(W+B,2200),(-B,2200)],'#22303a',lw=10,hatch=20,shade=(0,-20)); q.hand(860,1080,1.9,'#c09068',math.pi+.3,1); q.arm([(890,1080),(980,1400),(1060,1900)],[100,170,230],'#2f4a6b',lw=10,rim='#6f8fae',hatch=16)
    return Shot([A,M,F],(1.0,1.26,20,-60,0,40),focus=(700,640),seed=11)
def S_road():
    A=night(32); M=Layer(1.0); p=Pen(M.c,33); rect(M.c,-B,1440,LW,900,'#3a444b'); p.line([(-B,1440),(W+B,1440)],7,smooth_=False); p.cracks(-200,1200,1500,2000,20); busside(p,-760,1500,1.0,lambda p,i,x,y,s:driver(p,x-10,y+10,.62,(8,3),'worry',1) if i==5 else None,n=6)
    Q=Layer(1.15); q=Pen(Q.c,34); q.box(930,620,20,1100,'#4d5a60',lw=7,shade=(6,0)); q.oval(940,600,80,80,'#d6cfae',lw=9,shade=(14,8)); text(Q.c,'9',934,640,104,'HorrorWord','#7d2422'); q.lamp(780,420,1300,1.15); return Shot([A,M,Q,tree_front(-1,35)],(1.02,1.10,90,-70,0,0),focus=(540,1100),seed=12)
def S_alone():
    A=windshield(36); M=Layer(1.2); p=Pen(M.c,37); c=M.c
    for x in (120,800): glow(c,540,1150,700,'#ffe9b0',.10)
    p.box(-B,-B,B+70,LH,'#26352f',lw=11); p.box(1010,-B,B+70,LH,'#26352f',lw=11); p.box(-B,-B,LW,B+190,'#26352f',lw=11,hatch=12); p.shape([(-B,1500),(540,1440),(W+B,1500),(W+B,2200),(-B,2200)],'#22303a',lw=11,hatch=20,rim='#5a7282')
    F=Layer(1.35); q=Pen(F.c,38); q.shape([(150,1640),(280,1480),(540,1420),(800,1480),(930,1640),(890,1660),(780,1530),(540,1470),(300,1530),(190,1660)],'#101316',lw=9,rim='#4d5a60'); q.coat(540,1240,1.7,'#2f4a6b',lapel=False,rim='#6f8fae',hatch=40); q.box(500,1130,80,140,'#8f6a4c',lw=8); q.oval(540,1040,142,160,'#a87c58',lw=10); [q.oval(540+i*146,1060,24,42,'#c09068',lw=7) for i in (-1,1)]; q.shape([(388,1050),(380,930),(440,830),(640,830),(700,930),(692,1050),(540,1090)],'#24364e',lw=10,hatch=16,rim='#6f8fae')
    return Shot([A,M,F],(1.0,1.12,-24,24,0,0),focus=(540,1000),seed=13,sway=12)
def S_bell():
    A=interior(39); M=Layer(1.35); p=Pen(M.c,40); p.line([(-B,560),(200,610),(560,650),(900,612),(W+B,560)],16,col='#c9b98a',taper=False); p.box(130,440,110,150,'#8c9698',lw=9,shade=(14,8)); p.oval(185,505,34,34,'#c9962e',lw=7); 
    p.arm([(1330,1700),(1080,1260),(800,900)],[330,230,130],COAT,lw=11,hatch=30,rim='#93a3b4',shade=(30,0)); p.arm([(840,950),(770,850),(730,790)],[110,100,96],PALE,lw=8); 
    for i in range(4): p.arm([(770-i*42,800-i*6),(700-i*48,690-i*4),(650-i*40,640+i*8),(640-i*36,720+i*10)],[42,34,28,10],PALE,lw=7,shade=(8,4)); p.line([(700-i*48-10,690-i*4),(700-i*48+12,700-i*4)],4)
    p.arm([(760,850),(660,830),(600,760)],[46,36,16],PALE,lw=7,shade=(8,4))
    def live(img,t,q): return img
    return Shot([A,M],(1.0,1.20,30,-10,-16,20),focus=(620,740),seed=14)
def S_look():
    A=windshield(41); M=Layer(1.0); p=Pen(M.c,42,lw=9); c=M.c
    def inn(c):
        rect(c,-100,200,1300,1300,'#26382f'); glow(c,300,360,600,'#ffdf8a',.35); [p.box(40+i*300,420,200,260,'#101c2b',lw=7,shade=None) for i in range(4)]; tall(p,735,800,1.65,(-6,4),grin=1.0,w=.9); driver(p,300,960,1.35,(9,0),'shout',1,body=True)
        for a in (0,60): c.move_to(80+a*3,300); c.line_to(140+a*3,300); c.line_to(-60+a*3,1400); c.line_to(-140+a*3,1400); fill(c,'#bcd4dc',.10)
    mirrorframe(p,540,820,1130,1180,inn); return Shot([A,M],(1.06,1.30,0,-50,0,20),focus=(640,860),seed=15,sway=14)
def S_found():
    A=night(43,1160,False,True); c=A.c; M=Layer(1.0); p=Pen(M.c,44); rect(M.c,-B,1470,LW,900,'#3c4644'); p.line([(-B,1470),(W+B,1470)],7,smooth_=False); p.cracks(-200,1200,1520,2000,20); busside(p,-420,1530,.92,None,door=5,dead=True); glow(M.c,300,1500,900,'#aab4ac',.22,.3)
    F=Layer(1.4); q=Pen(F.c,45); q.coat(930,1230,1.3,'#22344c',lapel=False,rim='#6f8fae'); q.oval(930,1080,112,134,'#8a5f43',lw=9); q.shape([(806,1080),(800,980),(850,900),(1010,900),(1060,980),(1054,1080),(930,1110)],'#1b2a40',lw=9,hatch=12,rim='#6f8fae'); return Shot([A,M,F],(1.02,1.10,40,-40,0,0),seed=16)
def S_doors():
    A=night(46,1160,False,True); M=Layer(1.0); p=Pen(M.c,47); rect(M.c,-B,1700,LW,700,'#3c4644'); busside(p,-960,1760,2.1,None,door=2,dead=True,n=4); c=M.c; X=-960+(60+460)*2.1
    vgrad(c,X,560,390,1070,[(0,'#05090b',.2),(1,'#05090b',.9)]); 
    for j in range(3): p.box(X+4,1420+j*80,384,30,'#4a5458',lw=7)
    p.line([(X+330,760),(X+330,1420)],18,col='#c9b98a',smooth_=False,taper=False); 
    glow(c,300,900,800,'#aab4ac',.14); return Shot([A,M],(1.0,1.20,0,0,0,-20),focus=(330,1100),seed=17,punch=(1.45,330,1000))
def S_note():
    A=Layer(.9); p=Pen(A.c,48); rect(A.c,-B,-B,LW,LH,'#4a2f1c'); 
    for i in range(12): p.box(-B,-B+i*200,LW,196,('#5a3a22','#523420')[i%2],lw=7,shade=(0,16),hatch=10)
    M=Layer(1.0); q=Pen(M.c,49); c=M.c; c.save(); c.translate(540,940); c.rotate(-.10); q.shape([(-400,-560),(400,-560),(410,560),(-396,566)],'#3a2320',smooth_=False,lw=11,shade=(24,28)); q.shape([(-370,-530),(376,-536),(382,530),(-368,536)],'#d6c795',smooth_=False,lw=7,shade=(14,16),hatch=6)
    for i in range(11): q.line([(-350,-420+i*88),(364,-424+i*88)],3,a=.35,smooth_=False)
    for i in range(8): q.oval(-300+i*86,-548,13,22,'#8d9698',lw=5)
    for (a,b,y) in (('11','12',-340),('11','12',-250),('11','12',-160)): text(c,f'ON {a}   OFF {b}',0,y,84,'HorrorHand','#2b2620')
    text(c,'ON',-190,190,170,'HorrorHand','#1a1512'); text(c,'0',-170,390,230,'HorrorHand','#7d1f1c'); text(c,'OFF',180,190,170,'HorrorHand','#1a1512'); text(c,'2',190,390,230,'HorrorHand','#7d1f1c'); q.line([(90,420),(190,434),(300,416)],12,col='#7d1f1c'); q.line([(100,446),(200,456),(290,440)],7,col='#7d1f1c'); c.restore()
    c.save(); c.translate(900,1300); c.rotate(.6); q.box(-16,-330,32,420,'#c9962e',lw=7,shade=(10,0)); q.shape([(-16,90),(16,90),(0,150)],'#d9b98a',smooth_=False,lw=6); c.restore()
    F=Layer(1.5); f=Pen(F.c,50); glow(F.c,240,60,900,'#ffe3a0',.28); f.shape([(-120,-120),(260,-160),(330,60),(60,170),(-140,120)],'#22303a',lw=11,hatch=14,rim='#7a94a4'); return Shot([A,M,F],(1.0,1.30,0,-20,0,-120),focus=(540,1180),seed=18,word_y=800,punch=(1.5,760,1180,1330))
def S_end():
    A=night(51); M=Layer(1.0); p=Pen(M.c,52); road(p); busfront(p,540,1660,1.22,faces=((135,'t'),(-125,'n'))); 
    return Shot([A,M,tree_front(1,53,1100)],(1.0,1.55,0,0,0,40),focus=(545,960),seed=19,sway=9,punch=(1.4,545,930))
SHOTS={k[2:]:v for k,v in list(globals().items()) if k.startswith('S_')}
if __name__=='__main__':
    if sys.argv[1]=='still':      # story.py still out.jpg id id ...
        T=[]
        for i in sys.argv[3:]: s=SHOTS[i](); T.append(cv2.resize(grade(s.frame(.6,1.0)),(405,720),interpolation=cv2.INTER_AREA))
        T+=[np.zeros_like(T[0])]*(-len(T)%5); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[j:j+5]) for j in range(0,len(T),5)]))
    else: render(SHOTS,'v.mp4')
