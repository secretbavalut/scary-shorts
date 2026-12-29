import sys; from ink import *
ICE='#4d8791'; ICE2='#2f5f6c'; SNOW='#a9c4c4'; ORG='#f08a2c'; RED='#8e2f2a'; DEEP='#04131b'; FISH='#a3bdb0'
# ---------------- people ----------------
def me(p,x,y,z,look=(3,4),mouth='worry',brow=1,body=True,**k):
    """the narrator: red parka, mustard beanie, ginger beard"""
    if body: p.coat(x,y+138*z,z,RED,lapel=False,hands='#3a4a44',rim='#d8776a',**k); p.shape([(x-96*z,y+120*z),(x-60*z,y+176*z),(x,y+192*z),(x+60*z,y+176*z),(x+96*z,y+120*z),(x+104*z,y+186*z),(x,y+244*z),(x-104*z,y+186*z)],'#b9a988',lw=6*z,hatch=14)
    p.head(x,y,z,'#c08e69','#a8792a','beanie',look,None,brow)
    beard(p,x,y,z,'#8a4a22'); 
    if mouth=='shout': p.teeth(x,y+92*z,64*z,44*z,z,open_=1,curve=-6*z,n=5)
    else: p.line([(x-26*z,y+96*z),(x,y+86*z),(x+26*z,y+97*z)],7*z)
def beard(p,x,y,z,col): p.shape([(x-84*z,y+38*z),(x-58*z,y+66*z),(x-30*z,y+60*z),(x,y+66*z),(x+30*z,y+60*z),(x+58*z,y+66*z),(x+84*z,y+38*z),(x+80*z,y+110*z),(x+46*z,y+166*z),(x+16*z,y+178*z),(x-20*z,y+172*z),(x-50*z,y+160*z),(x-80*z,y+108*z)],col,lw=6*z,hatch=16,shade=(16*z,8*z))
def meback(p,x,y,z,h=1200,legs=None):
    p.coat(x,y+138*z,z,RED,lapel=False,hands='#3a4a44',rim='#d8776a',h=h,legs=legs); p.shape([(x-116*z,y+150*z),(x-90*z,y+80*z),(x+90*z,y+80*z),(x+116*z,y+150*z),(x+70*z,y+220*z),(x-70*z,y+220*z)],'#6f2521',lw=7*z,hatch=12)
    p.oval(x,y+10*z,98*z,112*z,'#a57550',lw=7*z); p.shape([(x-106*z,y+44*z),(x-108*z,y-60*z),(x-60*z,y-140*z),(x+60*z,y-140*z),(x+108*z,y-60*z),(x+106*z,y+44*z),(x,y+58*z)],'#a8792a',lw=7*z,hatch=20,rim='#e8c06a'); p.oval(x,y-150*z,30*z,28*z,'#c9bfa4',lw=6*z,hatch=6)
def thing(p,x,y,z,look=(0,-3),body=False,grin=1.0,lit='#d6eadd'):
    """what lives below: wide flat skull, no nose, gill slits, needle teeth. y = eye line"""
    if body: p.arm([(x,y+90*z),(x+4*z,y+260*z),(x-6*z,y+520*z)],[150*z,190*z,150*z],FISH,lw=7*z,hatch=24,shade=(26*z,0),rim=lit); [p.line([(x-60*z,y+(200+40*j)*z),(x,y+(214+40*j)*z),(x+60*z,y+(200+40*j)*z)],4*z,a=.7) for j in range(7)]
    p.shape([(x-128*z,y-30*z),(x-104*z,y-104*z),(x-40*z,y-136*z),(x+40*z,y-136*z),(x+104*z,y-104*z),(x+128*z,y-30*z),(x+134*z,y+60*z),(x+96*z,y+140*z),(x+36*z,y+176*z),(x-36*z,y+176*z),(x-96*z,y+140*z),(x-134*z,y+60*z)],FISH,shade=(26*z,8*z),lw=8*z,hatch=20,rim=lit)
    for i in (-1,1):
        p.oval(x+i*58*z,y+4*z,58*z,62*z,'#1d3a3a',lw=5*z,shade=None,hatch=10); glow(p.c,x+i*58*z,y,70*z,'#020a0c',.9); 
        for j in range(3): p.line([(x+i*(116-j*3)*z,y+(56+j*17)*z),(x+i*(98-j*3)*z,y+(66+j*17)*z),(x+i*(92-j*3)*z,y+(82+j*17)*z)],5*z)
        p.line([(x+i*9*z,y+44*z),(x+i*15*z,y+58*z)],7*z)
    p.eyes(x,y,z,look,r=33,pr=4,gap=58)
    w=(96+96*grin)*z; f=lambda t:y+96*z-46*grin*z*(2*t-1)**2+14*z; h=lambda t:(16+34*(1-(2*t-1)**2))*z; X=lambda t:x-w/2+w*t; U=np.linspace(0,1,9)
    def inn(c):
        n=15
        for i in range(n):
            t=(i+.5)/n; b=w/n*.5; l=p.r.uniform(.75,1.25)*h(t)
            p.shape([(X(t)-b,f(t)-h(t)-3*z),(X(t)+b,f(t)-h(t)-3*z),(X(t)+p.r.uniform(-3,3)*z,f(t)-h(t)+l)],'#dcd8ae',smooth_=False,lw=3*z,shade=(2*z,0)); p.shape([(X(t),f(t)+h(t)+3*z),(X(t)+2*b,f(t)+h(t)+3*z),(X(t)+b,f(t)+h(t)-l*.85)],'#cfcb9c',smooth_=False,lw=3*z,shade=(2*z,0))
    p.shape([(X(t),f(t)-h(t)) for t in U]+[(X(t),f(t)+h(t)) for t in U[::-1]],'#120406',inner=inn,shade=None,lw=7*z)
    for j in range(3): p.line([(x-50*z,y+(-80-15*j)*z),(x,y+(-86-15*j)*z),(x+50*z,y+(-80-15*j)*z)],3.4*z)
    for k in range(16): a=p.r.uniform(-90,90); b=p.r.uniform(-120,-60); p.oval(x+a*z,y+b*z,p.r.uniform(3,7)*z,3*z,'#6f8f84',lw=2*z,shade=None)
def grip(p,x,y,z,col,ang=0):
    """four fingers closed over whatever was just drawn at x,y"""
    c=p.c; c.save(); c.translate(x,y); c.rotate(ang); c.scale(z,z); [p.arm([(-40,-34+i*23),(0,-40+i*23),(38-3*i,-32+i*23)],[24,25,20],col,lw=5,shade=(0,5)) for i in range(4)]; p.arm([(-40,30),(-30,-20),(6,-58)],[26,24,18],col,lw=5,shade=(4,0)); c.restore()
def claw(p,x,y,z,ang=0,mir=1): p.hand(x,y,z,FISH,ang,mir,long=1.7)
# ---------------- things ----------------
def lantern(p,x,y,z):
    """y = base"""
    c=p.c; glow(c,x,y-130*z,620*z,ORG,.6); p.line([(x-70*z,y-250*z),(x-60*z,y-350*z),(x,y-392*z),(x+60*z,y-350*z),(x+70*z,y-250*z)],9*z,taper=False)
    p.box(x-88*z,y-42*z,176*z,42*z,'#5b4a30',lw=7*z,rim='#e0a050'); p.shape([(x-66*z,y-42*z),(x-82*z,y-140*z),(x-60*z,y-236*z),(x+60*z,y-236*z),(x+82*z,y-140*z),(x+66*z,y-42*z)],'#f7b53e',lw=7*z,shade=None)
    glow(c,x,y-120*z,90*z,'#fff6cf',1); p.shape([(x,y-196*z),(x+24*z,y-130*z),(x+16*z,y-80*z),(x-16*z,y-80*z),(x-24*z,y-130*z)],'#fff0b0',lw=4*z,shade=None)
    for i in (-1,1): p.line([(x+i*38*z,y-42*z),(x+i*46*z,y-140*z),(x+i*34*z,y-236*z)],5*z)
    p.shape([(x-84*z,y-232*z),(x-44*z,y-284*z),(x+44*z,y-284*z),(x+84*z,y-232*z)],'#5b4a30',smooth_=False,lw=7*z,rim='#e0a050'); p.box(x-22*z,y-312*z,44*z,30*z,'#5b4a30',lw=6*z)
def lantern_top(p,x,y,z): p.line([(x-60*z,y-350*z),(x,y-392*z),(x+60*z,y-350*z)],9*z,taper=False)
def watch(p,x,y,z):
    c=p.c; glow(c,x,y,420*z,'#f0b93a',.35); p.oval(x,y,160*z,160*z,'#b9842a',lw=11*z,shade=(22*z,18*z),hatch=16,rim='#ffe08a'); p.oval(x,y,124*z,124*z,'#e6dcb8',lw=7*z,shade=(10*z,12*z)); p.box(x-26*z,y-204*z,52*z,46*z,'#b9842a',lw=7*z); p.oval(x,y-226*z,36*z,32*z,'#8a5f1e',lw=7*z)
    for i in range(12): a=i*math.pi/6; p.line([(x+math.sin(a)*96*z,y-math.cos(a)*96*z),(x+math.sin(a)*114*z,y-math.cos(a)*114*z)],(9 if i%3==0 else 5)*z,smooth_=False,taper=False)
    p.line([(x,y),(x-44*z,y-50*z)],11*z,smooth_=False); p.line([(x,y),(x+26*z,y-90*z)],7*z,smooth_=False); p.oval(x,y,9*z,9*z,'#1a1512',lw=2)
def chain(p,P,z):
    Q=p.curve(P,False,9)
    for k,q in enumerate(Q[::2]): p.oval(q[0],q[1],(15 if k%2 else 10)*z,(10 if k%2 else 15)*z,'#c9962e',lw=5*z,shade=None)
def boot(p,x,y,z,mir=1,col='#7a4a26'):
    """side view, toe to the right when mir=1, y = sole"""
    f=lambda P:[(x+a*mir*z,y+b*z) for a,b in P]
    p.shape(f([(-86,-34),(-92,-180),(-84,-330),(60,-336),(56,-190),(110,-140),(196,-108),(220,-34)]),col,lw=10*z,shade=(20*z*mir,10*z),hatch=22,rim='#e09a58'); p.shape(f([(-98,-40),(224,-40),(230,-4),(-96,-2)]),'#1c1a1c',smooth_=False,lw=8*z); p.shape(f([(-98,-40),(224,-40),(232,22),(-98,24)]),'#1c1a1c',smooth_=False,lw=8*z)
    p.shape(f([(-102,-372),(74,-380),(76,-310),(-98,-304)]),'#c9bfa4',lw=8*z,hatch=14)
    for j in range(5): p.line(f([(20,-282+j*34),(48,-270+j*34),(78+j*9,-272+j*34)]),8*z,col='#e2c068')
def bootfront(p,x,y,z,col='#7a4a26',i=1):
    p.shape([(x-70*z,y-300*z),(x+70*z,y-300*z),(x+72*z,y-150*z),(x+104*z,y-60*z),(x+88*z,y),(x-88*z,y),(x-104*z,y-60*z),(x-72*z,y-150*z)],col,lw=10*z,shade=(20*z,8*z),hatch=20,rim='#e09a58'); p.shape([(x-100*z,y-28*z),(x+100*z,y-28*z),(x+98*z,y+34*z),(x-98*z,y+34*z)],'#1c1a1c',smooth_=False,lw=8*z); p.shape([(x-86*z,y-350*z),(x+86*z,y-350*z),(x+82*z,y-280*z),(x-82*z,y-280*z)],'#c9bfa4',lw=8*z,hatch=14)
    for j in range(5): p.line([(x-34*z,y+(-250+j*36)*z),(x+34*z,y+(-232+j*36)*z)],8*z,col='#e2c068'); p.line([(x+34*z,y+(-250+j*36)*z),(x-34*z,y+(-232+j*36)*z)],8*z,col='#e2c068')
def hole(p,x,y,rx,ry,lip=26):
    p.oval(x,y,rx+lip,ry+lip*.7,'#c6dcd8',lw=9,shade=(6,8),hatch=8); p.oval(x,y+lip*.35,rx,ry,DEEP,lw=9,shade=None)
    for k in range(3): p.line([(x-rx*.5+k*rx*.25,y+ry*(.1+.22*k)),(x+k*rx*.1,y+ry*(.18+.22*k)),(x+rx*(.45-.06*k),y+ry*(.08+.22*k))],5,col='#4f8f98',a=.8)
def line_(p,P,w=5): p.line(P,w+5,taper=False,a=.8); p.line(P,w,col='#e9f2df',taper=False)
# ---------------- places ----------------
def pine(p,x,y,h,col='#143236'):
    p.box(x-h*.03,y-h*.12,h*.06,h*.14,'#2b2019',lw=4)
    for j in range(4):
        w=h*(.30-.055*j); a=y-h*(.08+.21*j); P=[(x-w,a)]+[(x-w+2*w*k/6,a+(h*.035 if k%2 else 0)) for k in range(1,6)]+[(x+w,a),(x,a-h*.36)]; p.shape(P,col,smooth_=False,lw=6,shade=(w*.3,0),rim='#3f7a78'); p.shape([(x-w*.55,a-h*.13),(x,a-h*.36),(x+w*.34,a-h*.17),(x+w*.05,a-h*.2),(x-w*.2,a-h*.12)],SNOW,lw=4,shade=(6,4))
def lake(seed,hor=900,aurora=True,cabins=True):
    L=Layer(.55); p=Pen(L.c,seed); c=L.c; p.sky('#071520','#1f4a55',hor=hor,clouds=2,tint='#1d4450',stars=70)
    if aurora:
        for k in range(3):
            pts=p.curve([(-260,300+k*110),(120,180+k*120),(480,330+k*90),(820,200+k*110),(1340,320+k*90)],False,30)
            for x in range(-B,W+B,6): Y=float(np.interp(x,pts[:,0],pts[:,1])); g=cairo.LinearGradient(0,Y-240,0,Y+50); g.add_color_stop_rgba(0,*rgb('#3fae86',0)); g.add_color_stop_rgba(.8,*rgb('#58c79a',.34)); g.add_color_stop_rgba(1,*rgb('#58c79a',0)); c.set_source(g); c.rectangle(x,int(Y)-240,6,290); c.fill()
    p.shape([(-B,hor),(-B,hor-150),(80,hor-250),(300,hor-160),(560,hor-280),(800,hor-150),(1050,hor-240),(1340,hor-130),(1340,hor)],'#17363f',lw=7,hatch=16,rim='#3f7a78')
    for i in range(13): pine(p,-230+i*128+p.r.uniform(-24,24),hor+8,p.r.uniform(170,300))
    if cabins: p.house(130,hor-110,170,120,'#5a3d2c','#1b2c33',win=((.3,.35),(.7,.35)),lit='#f7a23e')
    p.shape([(-B,hor-14),(200,hor-26),(600,hor-8),(1000,hor-24),(W+B,hor-10),(W+B,hor+40),(-B,hor+40)],SNOW,lw=6)
    vgrad(c,-B,hor+30,LW,LH,[(0,'#3c707b',1),(.25,'#3f737d',1),(1,'#1f4550',1)]); p.line([(-B,hor+32),(W+B,hor+32)],6); icing(p,hor+60,2150)
    return L
def icing(p,y0,y1,n=26):
    for _ in range(n):
        X,Y=p.r.uniform(-B,W+B),p.r.uniform(y0,y1); z=.4+(Y-y0)/(y1-y0+1); p.line([(X,Y),(X+70*z,Y+14*z),(X+130*z,Y-8*z),(X+210*z,Y+20*z)],4*z,a=.55); p.line([(X+130*z,Y-8*z),(X+160*z,Y-40*z)],3*z,a=.5)
    for _ in range(n//2): X,Y=p.r.uniform(-B,W+B),p.r.uniform(y0,y1); z=.4+(Y-y0)/(y1-y0+1); p.shape([(X-120*z,Y),(X-40*z,Y-14*z),(X+90*z,Y-6*z),(X+140*z,Y+10*z),(X,Y+16*z)],SNOW,lw=4,shade=(6,5)); 
    for _ in range(n): X,Y=p.r.uniform(-B,W+B),p.r.uniform(y0,y1); p.line([(X,Y),(X+60,Y-26)],3,col='#a8d4d6',a=.4)
def icetop(seed):
    """ice seen from straight above"""
    L=Layer(.9); p=Pen(L.c,seed); c=L.c; rect(c,-B,-B,LW,LH,'#2f5f6b'); glow(c,540,800,1000,'#5f9ea4',.55)
    for _ in range(11):
        a=p.r.uniform(0,6.3); x,y=540+math.cos(a)*p.r.uniform(420,700),900+math.sin(a)*p.r.uniform(500,1000); P=[(x,y)]
        for _ in range(4): a+=p.r.uniform(-.6,.6); P.append((P[-1][0]+math.cos(a)*170,P[-1][1]+math.sin(a)*170))
        p.line(P,8,smooth_=False); p.line([(u+9,v+7) for u,v in P],4,col='#b9dedd',a=.6,smooth_=False)
    for x,y,r in ((-60,160,330),(1160,1560,360),(1120,120,260),(-80,1800,300)): p.foliage(x,y,r,r*.6,SNOW,leaves=9,shade=(18,22))
    return L
def under(seed,top=300):
    """below the ice: ceiling of ice, deep teal water, rays"""
    L=Layer(.5); p=Pen(L.c,seed); c=L.c; vgrad(c,-B,-B,LW,LH,[(0,'#2f7480',1),(.3,'#1b4f5e',1),(.65,'#0b2935',1),(1,'#05161f',1)])
    for x in (120,520,900): c.move_to(x,top); c.line_to(x+90,top); c.line_to(x+330,2200); c.line_to(x-260,2200); fill(c,'#8fd6d0',.05)
    for _ in range(80): c.arc(p.r.uniform(-B,W+B),p.r.uniform(top,2100),p.r.uniform(2,6),0,7); fill(c,'#a9d6cc',p.r.uniform(.12,.45))
    return L
def ceiling(p,y,col='#8fc0c2'):
    p.shape([(-B-40,-B-40)]+[(W+B+40,-B-40)]+[(W+B-i*122,y+(26 if i%2 else -6)+p.r.uniform(-8,8)) for i in range(14)],col,smooth_=False,lw=10,shade=(0,-26),hatch=30); 
    for _ in range(10): X=p.r.uniform(-B,W+B); p.line([(X,y-20),(X+30,y-90),(X+8,y-160)],5,a=.6)
def hut(p,x,y,s,fig=False,lit=ORG,col='#5a4636'):
    """hangs from the ice: y = where its floor meets the ice, grows downward"""
    c=p.c; c.save(); c.translate(x,y); c.scale(1,-1); 
    p.box(-110*s,-250*s,220*s,250*s,col,lw=8*s+2,shade=(24*s,0),rim='#a87b52')
    for j in range(1,8): p.line([(-106*s,-j*31*s),(106*s,-j*31*s)],3,smooth_=False,a=.6)
    p.shape([(-146*s,-244*s),(0,-370*s),(146*s,-244*s)],'#2a3f45',smooth_=False,lw=8*s+2,shade=(20*s,0),hatch=8); p.box(54*s,-376*s,34*s,80*s,'#3a3230',lw=6*s+1)
    glow(c,0,-150*s,300*s,lit,.30); 
    def inn(c): vgrad(c,-60*s,-206*s,120*s,120*s,[(0,'#ffd27a',1),(1,'#d9772a',1)])
    p.box(-58*s,-204*s,116*s,112*s,'#f7a23e',lw=7*s+1,shade=None,inner=inn)
    if fig: p.shape([(-34*s,-94*s),(-30*s,-130*s),(-12*s,-142*s),(-22*s,-160*s),(-16*s,-184*s),(6*s,-190*s),(24*s,-176*s),(22*s,-154*s),(12*s,-142*s),(32*s,-128*s),(36*s,-94*s)],'#0d1b1f',lw=3,shade=None); [(c.arc(i*10*s,-168*s,6*s,0,7),fill(c,'#f6f3e6')) for i in (-1,1)]
    (None if fig else (p.line([(0,-204*s),(0,-92*s)],4*s+1,smooth_=False),p.line([(-58*s,-148*s),(58*s,-148*s)],4*s+1,smooth_=False))); c.restore()
# ---------------- shots ----------------
def S_lake():
    A=lake(1); M=Layer(1.0); p=Pen(M.c,2); hole(p,760,1120,120,38); lantern(p,540,1130,.62); F=Layer(1.3); q=Pen(F.c,3); meback(q,170,1130,1.15); return Shot([A,M,F],(1.02,1.16,20,-20,0,-10),focus=(600,1050),seed=1,punch=(1.9,620,1010),word_y=1400)
def S_watch():
    A=icetop(4); M=Layer(1.0); p=Pen(M.c,5); chain(p,[(520,560),(400,420),(560,300),(760,380),(900,250),(1150,300)],1.5); watch(p,520,800,1.35); F=Layer(1.3); q=Pen(F.c,6); q.arm([(1300,1900),(1120,1600),(960,1400)],[300,230,150],RED,lw=11,hatch=24,rim='#d8776a'); q.hand(930,1420,2.3,'#3a4a44',2.7,1); return Shot([A,M,F],(1.0,1.2,30,-20,0,0),focus=(520,800),seed=2)
def S_lantern():
    A=lake(7,820); M=Layer(1.0); p=Pen(M.c,8); hole(p,840,1090,150,44); lantern(p,470,1130,1.7); F=Layer(1.4); q=Pen(F.c,9); [q.foliage(x,1880,360,170,SNOW,leaves=10) for x in (0,560,1100)]; return Shot([A,M,F],(1.0,1.18,-20,20,0,0),focus=(470,900),seed=3)
def S_boots():
    A=lake(10,700,cabins=False); M=Layer(1.0); p=Pen(M.c,11); hole(p,880,960,150,46); glow(M.c,520,900,700,ORG,.28); boot(p,330,1110,1.25,1,'#6b3f20'); boot(p,560,1170,1.35,1)
    c=M.c; c.save(); c.translate(420,890); c.rotate(.12); p.shape([(0,0),(150,-6),(176,40),(150,86),(0,84)],'#e0d3a8',smooth_=False,lw=7,shade=(6,6)); text(c,'11',84,68,68,'HorrorWord','#7d1f1c'); c.restore(); p.line([(590,950),(612,900),(600,860)],6)
    F=Layer(1.3); q=Pen(F.c,12); lantern(q,960,1840,1.1); q.foliage(40,1880,420,200,SNOW,leaves=12); return Shot([A,M,F],(1.02,1.14,-30,20,0,0),focus=(560,960),seed=4,punch=(1.8,520,930),word_y=1400)
def S_hole():
    A=icetop(13); M=Layer(1.0); p=Pen(M.c,14); p.oval(540,800,372,372,'#c6dcd8',lw=12,shade=(14,16),hatch=30); p.oval(540,808,318,318,DEEP,lw=12,shade=None); 
    for r in (250,180,110): p.line([(540+math.cos(a)*r,820+math.sin(a)*r*.92) for a in np.linspace(.3,2.3,9)],6,col='#3b7d88',a=.75)
    for k in range(6): p.shape([(150+k%2*70,1880-k*130),(190+k%2*70,1860-k*130),(214+k%2*70,1900-k*130),(200+k%2*70,1960-k*130),(160+k%2*70,1956-k*130)],'#2f5f6c',lw=6)
    watch(p,930,1330,.5); return Shot([A,M],(1.0,1.30,0,0,0,30),focus=(540,800),seed=5,word_y=1480)
def S_ranger():
    A=lake(15,980); M=Layer(1.0); p=Pen(M.c,16); x,y,z=640,820,1.35
    p.coat(x,y+138*z,z,'#4f5a34',shirt='#b8a878',tie='#2a2a1c',rim='#a9b06a',buttons=2,hands='#a5714d'); p.head(x,y,z,'#a5714d','#3a2a1c','short',(-10,2),'smirk',-.4,age=1)
    p.shape([(x-74*z,y-84*z),(x-66*z,y-186*z),(x-20*z,y-214*z),(x+6*z,y-196*z),(x+34*z,y-214*z),(x+70*z,y-182*z),(x+74*z,y-84*z)],'#6e5230',lw=10,hatch=14,rim='#c99a56'); p.shape([(x-176*z,y-74*z),(x-80*z,y-100*z),(x+80*z,y-100*z),(x+176*z,y-74*z),(x+70*z,y-58*z),(x-70*z,y-58*z)],'#5c4326',lw=10,rim='#c99a56'); p.shape([(x+62*z,y+290*z),(x+100*z,y+300*z),(x+94*z,y+344*z),(x+78*z,y+360*z),(x+58*z,y+340*z)],'#d8a83a',lw=6)
    q=Pen(M.c,17); q.lamp(170,560,900,1.0); F=Layer(1.4); f=Pen(F.c,18); meback(f,110,1200,1.3); return Shot([A,M,F],(1.02,1.10,-14,24,0,0),focus=(640,850),seed=6)
def S_saw():
    A=under(19,820); M=Layer(1.0); p=Pen(M.c,20); c=M.c; vgrad(c,-B,-B,LW,B+430,[(0,'#071520',1),(1,'#1f4a55',1)]); [pine(p,x,400,h) for x,h in ((-60,340),(110,260),(930,320),(1090,250))]; 
    p.shape([(-B,390),(150,372),(392,384),(400,820),(-B,850)],'#8fc0c2',lw=11,smooth_=False,shade=(20,-20),hatch=40); p.shape([(690,384),(900,370),(W+B,392),(W+B,856),(700,822)],'#8fc0c2',lw=11,smooth_=False,shade=(20,-20),hatch=40); p.shape([(-B,360),(100,340),(396,362),(394,410),(-B,420)],SNOW,lw=8); p.shape([(690,362),(950,338),(W+B,362),(W+B,420),(694,410)],SNOW,lw=8)
    for j in range(9): p.line([(400,440+j*42),(360,452+j*42)],6,smooth_=False); p.line([(696,440+j*42),(734,452+j*42)],6,smooth_=False)
    lantern(p,250,356,.62); q=Pen(M.c,21); q.shape([(596,1090),(606,470),(660,440),(690,500),(690,1090)],'#9aa8a6',smooth_=False,lw=9,shade=(14,0),rim='#e6f2ee'); [q.shape([(690,520+k*44),(724,534+k*44),(690,560+k*44)],'#c9d6d2',smooth_=False,lw=5,shade=None) for k in range(12)];     q.arm([(380,2100),(440,1700),(600,1330)],[230,170,120],FISH,lw=11,hatch=30,rim='#d6eadd',shade=(24,0)); q.oval(630,1290,92,110,FISH,lw=11,shade=(16,8),rim='#d6eadd'); q.shape([(586,1090),(706,1090),(690,1240),(700,1400),(600,1400),(610,1240)],'#6b3f20',lw=10,hatch=10,rim='#c98f52'); grip(q,645,1290,2.5,FISH); return Shot([A,M],(1.0,1.16,0,0,40,-10),focus=(560,900),seed=7,punch=(1.5,610,1060,1560),word_y=1560)
def wood(seed,col='#4a3426'):
    L=Layer(.7); p=Pen(L.c,seed); rect(L.c,-B,-B,LW,LH,col)
    for j in range(20): p.box(-B,-B+j*112,LW,108,('#4e382a','#46301f')[j%2],lw=6,shade=(0,14),hatch=6)
    return L,p
def S_walt():
    A,p=wood(22); p.box(90,330,270,330,'#0c2430',lw=11,shade=None); pine(p,220,650,230); p.line([(225,330),(225,660)],9,smooth_=False); p.line([(90,495),(360,495)],9,smooth_=False); p.box(700,370,320,200,'#5a3a22',lw=9,rim='#b87b4a'); p.shape([(790,470),(730,420),(738,470),(728,522)],'#4a7470',smooth_=False,lw=8); p.shape([(780,470),(850,420),(930,430),(985,472),(930,512),(850,520)],'#5f8a86',lw=9,hatch=10); p.eyes(938,462,.42,r=22,gap=0); p.line([(985,472),(960,486)],5)
    M=Layer(1.0); q=Pen(M.c,23); x,y,z=560,790,1.35; q.coat(x,y+138*z,z,'#2f5a48',lapel=False,pattern='plaid',hands='#b98a63',rim='#7fb89a'); q.head(x,y,z,'#c99a76','#8c8f8a','bald',(8,6),None,.3,age=1); beard(q,x,y,z,'#b9beb8'); q.teeth(x,y+92*z,70*z,24*z,z,curve=9*z,n=6)
    q.shape([(x-112*z,y+40*z),(x-116*z,y-90*z),(x-60*z,y-176*z),(x+60*z,y-176*z),(x+116*z,y-90*z),(x+112*z,y+40*z),(x+84*z,y+30*z),(x+82*z,y-62*z),(x-82*z,y-62*z),(x-84*z,y+30*z)],'#5b4a3a',lw=9,hatch=20,smooth_=False,rim='#a8947a'); q.box(x-78*z,y-118*z,156*z,56*z,'#c9bfa4',lw=8,hatch=16)
    F=Layer(1.25); f=Pen(F.c,24); lantern(f,860,1560,1.25); f.arm([(800,1900),(960,1560),(870,1150)],[190,140,100],'#2f5a48',lw=10,hatch=18,rim='#7fb89a'); f.oval(866,1080,46,52,'#c99a76',lw=8); lantern_top(f,860,1560,1.25); grip(f,862,1086,1.35,'#c99a76',1.57); return Shot([A,M,F],(1.02,1.14,14,-20,0,0),focus=(600,860),seed=8)
def S_cabin():
    A,p=wood(25); c=A.c; c.save(); 
    p.box(560,360,400,900,'#0a1e29',lw=14,shade=None,inner=lambda c:(vgrad(c,560,360,400,520,[(0,'#071520',1),(1,'#1f4a55',1)]),rect(c,560,880,400,400,'#4a818a'),pine(p,640,890,230),pine(p,880,890,300))); c.restore(); p.shape([(960,350),(1130,280),(1130,1400),(960,1262)],'#6b3f26',smooth_=False,lw=11,hatch=12,rim='#b87b4a'); p.oval(990,830,15,18,'#d8a83a',lw=5)
    p.box(110,420,230,260,'#0c2430',lw=10,shade=None); p.line([(225,420),(225,680)],8,smooth_=False); M=Layer(1.0); q=Pen(M.c,26); q.shape([(-B,1262),(W+B,1262),(W+B,2200),(-B,2200)],'#3a281c',smooth_=False,lw=10,shade=None); [q.line([(540+i*150,1262),(540+i*420,2200)],6,smooth_=False) for i in range(-5,6)]
    q.box(60,1000,400,40,'#7a5230',lw=9,rim='#c98f52'); q.box(90,1040,34,330,'#5a3a22',lw=8); q.box(400,1040,34,330,'#5a3a22',lw=8); q.box(300,930,60,70,'#a9382c',lw=7); q.shape([(120,995),(150,960),(230,960),(256,995)],'#c9c0a0',lw=7)
    # chair on its side
    q.box(420,1500,250,34,'#7a5230',lw=9); q.box(640,1310,34,320,'#7a5230',lw=9); q.box(400,1420,30,190,'#5a3a22',lw=8); q.box(540,1534,120,24,'#5a3a22',lw=7)
    q.line([(500,180),(500,330)],8,smooth_=False); glow(M.c,500,380,620,ORG,.5); q.shape([(420,400),(450,320),(550,320),(580,400)],'#c9762a',smooth_=False,lw=9)
    q.shape([(720,1270),(860,1270),(900,1500),(820,1760),(900,2200),(420,2200),(600,1740),(740,1500)],'#1d4a58',lw=8,shade=None); q.line([(780,1340),(800,1500),(720,1720)],7,col='#8fd0d4',a=.7); return Shot([A,M],(1.0,1.18,30,-40,0,0),focus=(700,1000),seed=9)
def S_drag():
    A=lake(27,800,cabins=False); M=Layer(1.0); p=Pen(M.c,28); c=M.c
    p.shape([(500,960),(560,955),(690,1130),(520,1420),(640,1720),(820,2200),(180,2200),(260,1740),(330,1420),(560,1140)],'#16404e',lw=9,shade=None); [p.line(P,7,col='#7fc4c8',a=.7) for P in ([(560,1010),(640,1130),(470,1400)],[(420,1460),(440,1720),(560,2100)])]
    for k in range(7): y=1180+k*120; p.line([(470-k*22,y),(500-k*20,y+34)],8); p.line([(610+k*16,y),(590+k*18,y+34)],8)
    hole(p,540,930,150,40); lantern(p,770,960,.62); return Shot([A,M],(1.0,1.30,0,0,0,0),focus=(560,940),seed=10,word_y=1400)
def S_camera():
    A=lake(30,760); M=Layer(1.0); p=Pen(M.c,31); me(p,540,700,1.25,look=(0,12),h=620); [p.oval(540+i*190,1400,190,150,'#2b3a44',lw=11,hatch=16,rim='#5f7a88') for i in (-1,1)]
    F=Layer(1.15); q=Pen(F.c,32); hole(q,540,1690,330,120,40); q.line([(560,1130),(566,1300),(548,1500)],13,col='#d9b45a',taper=False); q.box(488,1500,120,86,'#23292c',lw=9,rim='#7a8a92'); q.oval(548,1544,30,30,'#5fa6b0',lw=7); glow(F.c,548,1544,120,'#bff0ee',.5); [q.arm([(540+i*260,1010),(540+i*200,1150),(560+i*30,1110+i*40)],[120,110,80],RED,lw=9,hatch=10,rim='#d8776a') for i in (-1,1)]; grip(q,558,1070,1.45,'#3a4a44'); grip(q,562,1190,1.45,'#3a4a44'); lantern(q,150,1720,.85); return Shot([A,M,F],(1.02,1.12,0,0,10,-30),focus=(540,1000),seed=11,word_y=1290)
def S_dark():
    A=icetop(33); M=Layer(1.0); p=Pen(M.c,34); c=M.c; p.shape([(120,380),(960,380),(1000,430),(1000,1130),(960,1180),(120,1180),(80,1130),(80,430)],'#3a4246',smooth_=False,lw=13,shade=(18,20),rim='#8a9a9e',hatch=14)
    def scr(c):
        vgrad(c,130,430,820,700,[(0,'#12414c',1),(.5,'#07222c',1),(1,'#03101a',1)]); glow(c,540,430,420,'#7fd0cc',.35)
        for _ in range(60): c.arc(p.r.uniform(130,950),p.r.uniform(440,1130),p.r.uniform(2,6),0,7); fill(c,'#bfe6dc',p.r.uniform(.2,.6))
        p.line([(540,430),(550,640),(536,860)],6,col='#d9b45a'); text(c,'DEPTH 12 M',540,1096,46,'HorrorWord','#bfe6dc',.8)
    p.shape([(140,440),(940,440),(940,1120),(140,1120)],DEEP,smooth_=False,lw=10,shade=None,inner=scr); F=Layer(1.25); q=Pen(F.c,35); [(q.arm([(540+i*700,2100),(540+i*560,1600),(540+i*440,1200)],[300,220,150],RED,lw=11,hatch=20,rim='#d8776a'),q.hand(540+i*430,1210,2.2,'#3a4a44',math.pi-i*.25,i)) for i in (-1,1)]
    return Shot([A,M,F],(1.0,1.35,0,0,0,20),focus=(540,780),word_y=1360,seed=12)
def S_huts():
    A=under(36,360); q=Pen(A.c,37); ceiling(q,250,'#5d959c'); [hut(q,x,250,.42) for x in (-60,130,330,520,720,900,1090)]; M=Layer(1.0); p=Pen(M.c,38); ceiling(p,190); hut(p,540,200,1.0,True); hut(p,230,190,1.75,True); hut(p,830,196,2.1,True); F=Layer(1.5); f=Pen(F.c,39); hut(f,-270,60,2.6,col='#33281f'); hut(f,1400,90,2.6,col='#33281f'); return Shot([A,M,F],(1.0,1.16,-40,40,0,0),focus=(540,500),seed=13,punch=(1.8,820,560),word_y=1300)
def S_sitter():
    A=under(40,100); M=Layer(1.0); p=Pen(M.c,41); c=M.c; p.shape([(-B,-B),(W+B,-B),(W+B,1700),(-B,1700)],'#4a3a2e',smooth_=False,lw=12,shade=(0,-30)); [p.line([(-B,y),(W+B,y)],6,smooth_=False,a=.7) for y in range(-200,1700,104)]; p.shape([(-B,1640),(W+B,1640),(W+B,1780),(-B,1780)],'#2a3f45',smooth_=False,lw=11)
    glow(c,540,760,900,ORG,.35)
    def inn(c):
        vgrad(c,150,320,780,900,[(0,'#c9682a',1),(1,'#ffc766',1)]); [p.line([(150,320+k*90),(930,320+k*90)],5,a=.25,smooth_=False) for k in range(10)]
        c.save(); c.translate(540,770); c.scale(1,-1); p.coat(-30,150,1.15,'#3f5a5c',lapel=False,neck=FISH,hands=None,h=500,rim='#ffd08a'); thing(p,-30,-50,1.05,look=(6,14),grin=.6); c.restore()
        p.arm([(700,300),(850,430),(850,640),(770,720)],[150,110,90,70],'#3f5a5c',lw=8,rim='#ffd08a',hatch=10); p.line([(700,1010),(752,720),(702,340)],16,taper=False); p.line([(700,1010),(752,720),(702,340)],9,col='#b87b4a',taper=False); grip(p,745,745,1.5,FISH,.1); line_(p,[(700,340),(704,320),(702,300)])
    p.box(150,320,780,900,'#f7a23e',lw=16,shade=None,inner=inn); p.box(110,1210,860,54,'#7a5230',lw=11); line_(p,[(702,330),(706,0),(700,-250)],6); return Shot([A,M],(1.0,1.22,0,0,0,0),focus=(540,820),seed=14,word_y=1420)
def S_lines():
    A=under(42,640); M=Layer(1.0); p=Pen(M.c,43); c=M.c; vgrad(c,-B,-B,LW,B+410,[(0,'#071520',1),(1,'#1f4a55',1)]); [pine(p,x,380,h) for x,h in ((-40,320),(130,240),(980,330))]
    for a,b in ((-B,470),(610,W+B)): p.shape([(a,372),(b,372),(b,640),((a+b)/2,656),(a,640)],'#8fc0c2',smooth_=False,lw=11,shade=(16,-18),hatch=30); p.box(a,352,b-a,40,SNOW,lw=8)
    lantern(p,540,352,.95); p.line([(480,352),(604,352)],12,col='#6b3f20',smooth_=False,taper=False); line_(p,[(540,356),(546,900),(538,1560)],7); [hut(p,x,646,s,True) for x,s in ((130,.8),(900,.95))]; line_(p,[(130,646),(134,520),(130,372)]) ; line_(p,[(900,646),(896,520),(900,372)]); watch(p,130,300,.34); boot(p,880,356,.42)
    thing(p,540,1680,1.5,(0,-22),True,1.0); p.arm([(1050,2150),(930,1820),(570,1530)],[170,120,80],FISH,lw=10,hatch=16,rim='#d6eadd'); grip(p,540,1490,1.7,FISH); line_(p,[(540,1390),(542,1440)],7); return Shot([A,M],(1.0,1.10,0,0,-110,60),focus=(540,900),seed=15,punch=(1.55,540,420,1450),word_y=1290)
def S_bait():
    A=under(44,-B); M=Layer(1.0); p=Pen(M.c,45); line_(p,[(560,-B),(566,60),(560,250)],9); p.oval(560,280,40,46,'#8f9ea0',lw=11,shade=None); P=[(560,320),(562,620),(556,940),(470,1100),(320,1110),(230,980),(236,850)]
    p.arm(P,[46,48,52,54,50,40,14],'#aab8b6',lw=12,shade=(12,4),rim='#f0faf6',hatch=14); p.shape([(232,770),(176,910),(222,890),(262,900)],'#c9d6d2',smooth_=False,lw=10,shade=None); chain(p,[(560,300),(660,380),(700,520)],1.3); watch(p,700,790,1.15); return Shot([A,M],(1.0,1.18,0,0,-20,20),focus=(540,760),seed=16,sway=14,punch=(1.5,420,900,1400),word_y=1400)
def S_feet():
    A=icetop(46); M=Layer(1.0); p=Pen(M.c,47); hole(p,860,560,170,80,30); [p.arm([(x*1.0,-B),(x,200),(x,700)],[250,220,190],'#2b3a44',lw=11,hatch=24,rim='#5f7a88',shade=(30,0)) for x in (350,640)]; p.shape([(130,-B),(880,-B),(860,190),(500,230),(150,190)],RED,lw=11,hatch=30,rim='#d8776a')
    bootfront(p,350,1010,1.25); bootfront(p,640,1010,1.25); line_(p,[(742,860),(790,800),(850,640),(862,560)],7); p.line([(560,868),(650,884),(740,862)],9,col='#e9f2df',taper=False); glow(M.c,500,1000,700,ORG,.18); return Shot([A,M],(1.0,1.22,0,-20,0,0),focus=(640,880),seed=17)
def S_end():
    A=Layer(.95); p=Pen(A.c,48); c=A.c; vgrad(c,-B,-B,LW,LH,[(0,'#123a46',1),(1,'#071d27',1)]); glow(c,540,760,1000,'#4fa09c',.45); thing(p,540,680,3.1,(0,9),False,1.0); 
    [claw(p,x,1330,2.6,math.pi+a,m) for x,a,m in ((80,-.25,-1),(1000,.25,1))]
    I=Layer(1.0); q=Pen(I.c,49); c=I.c; rect(c,-B,-B,LW,LH,'#8fd0d2',.13)
    for k in range(5): c.move_to(-200+k*330,-B); c.line_to(-140+k*330+(k%2)*60,-B); c.line_to(-560+k*330,2180); c.line_to(-660+k*330,2180); fill(c,'#d9f4f0',.07)
    for a in np.linspace(.2,6.1,9):
        P=[(620,1500)]; 
        for _ in range(5): a+=q.r.uniform(-.35,.35); P.append((P[-1][0]+math.cos(a)*190,P[-1][1]+math.sin(a)*190))
        q.line(P,8,smooth_=False,col='#d3efec',a=.55)
    F=Layer(1.15); f=Pen(F.c,50)
    for x in (330,750): f.shape([(x-130,2150),(x-136,1760),(x-104,1610),(x,1560),(x+104,1610),(x+136,1760),(x+130,2150)],'#7a4a26',lw=13,hatch=24,rim='#e09a58',shade=(26,10)); [f.line([(x-60,1760+j*70),(x+60,1784+j*70)],12,col='#e2c068') for j in range(4)]
    line_(f,[(860,1720),(930,1600),(960,1470)],7); return Shot([A,I,F],(1.0,1.18,0,0,0,30),focus=(540,760),seed=18,sway=10,punch=(1.32,540,790,1420),word_y=1420)
def dim(f):
    def g(): s=f(); s.g*=.9; return s
    return g
SHOTS={k[2:]:dim(v) for k,v in list(globals().items()) if k.startswith('S_')}
if __name__=='__main__':
    if sys.argv[1]=='still':
        T=[]
        for i in sys.argv[3:]: s=SHOTS[i](); T.append(cv2.resize(grade(s.frame(.6,1.0)),(405,720),interpolation=cv2.INTER_AREA))
        T+=[np.zeros_like(T[0])]*(-len(T)%5); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[j:j+5]) for j in range(0,len(T),5)]))
    else: render(SHOTS,'v.mp4')
