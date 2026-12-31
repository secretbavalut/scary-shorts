import sys; from ink import *
BONE='#b7b69c'; HILL='#1f352a'; RUST='#8e3322'; MOSS='#66733c'; MUD='#4a3424'; SKIN='#d2a584'; HAIR='#a04c20'; AMB='#ffc65a'; STONE2=('#9aa092','#8c8f86','#a8a48c','#7f8a80')
class Swap(Shot):
    """one picture until the punch word, another one after it"""
    def __init__(s,a,b): s.a,s.b=a,b; s.wy=a.wy; s.g=a.g; s.sd=a.sd; s.live=None; s.pu=(1,0,0,b.wy or 1240)
    def frame(s,p,t,close=False): return (cv2.multiply(s.b.frame(p,t),(s.b.g,)*4) if s.b.g!=1 else s.b.frame(p,t)) if close else s.a.frame(p,t)
def rain(n=70,col=(150,170,150),ang=.16):
    r=np.random.default_rng(5); q=[(r.uniform(-200,W+100),r.uniform(0,H),r.uniform(50,130),r.uniform(1500,2300)) for _ in range(n)]
    def f(img,t,p):
        o=img.copy()
        for x,y,l,v in q: Y=(y+v*t)%(H+200)-150; X=x-ang*(Y); X=X%(W+100); cv2.line(o,(int(X),int(Y)),(int(X-ang*l),int(Y+l)),col,3,cv2.LINE_AA)
        return cv2.addWeighted(o,.55,img,.45,0)
    return f
def words(c,s_,x,y,size,col='#2a2a22',a=1):
    c.save(); c.select_font_face('HorrorWord'); c.set_font_size(size); e=c.text_extents(s_); c.translate(x,y); c.transform(cairo.Matrix(1,0,.21,1,0,0)); c.move_to(-e[2]/2-e[0]+.10*size,0); c.text_path(s_); c.set_source_rgba(*rgb(col,a)); c.fill(); c.restore()
# ---------------- places ----------------
def chapel(p,x,y,z,rot=0,lit=True):
    c=p.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z)
    p.shape([(-150,-110),(-20,-200),(150,-200),(190,-110)],'#2c2a30',smooth_=False,lw=9,hatch=10,rim='#7f9a88'); p.box(-140,-112,320,130,'#6a7268',lw=9,shade=(20,0),hatch=14); p.box(-190,-250,96,270,'#737b70',lw=9,shade=(22,0),hatch=10); p.shape([(-204,-248),(-142,-430),(-80,-248)],'#2c2a30',smooth_=False,lw=9,rim='#7f9a88'); p.line([(-142,-430),(-142,-500)],9,smooth_=False,taper=False); p.line([(-166,-476),(-118,-476)],9,smooth_=False,taper=False)
    if lit: glow(c,-142,-180,130,AMB,.6)
    p.shape([(-162,-140),(-162,-190),(-142,-214),(-122,-190),(-122,-140)],AMB if lit else '#14181a',lw=6,shade=None); [p.shape([(X-16,-30),(X-16,-66),(X,-84),(X+16,-66),(X+16,-30)],AMB if lit else '#14181a',lw=6,shade=None) for X in (-40,40,120)]; c.restore()
def lid(p,x,y,w,m=1):
    """a sleeping eye that passes for a fold in the ground"""
    P=[(x-w,y-w*.10),(x-w*.5,y+w*.20),(x,y+w*.30),(x+w*.5,y+w*.20),(x+w,y-w*.10)]; p.line(P,w*.10); p.line([(a,b-w*.36+abs(a-x)*.16) for a,b in P],w*.035,a=.7); p.line([(a*.86+x*.14,b+w*.14) for a,b in P],w*.03,a=.6)
    for k in range(9): t=k/8; a=x-w+2*w*t; b=y-w*.10+w*.40*(1-(2*t-1)**2); p.line([(a,b),(a+(t-.5)*w*.12,b+w*.12),(a+(t-.5)*w*.3,b+w*.2)],w*.035)
def baretree(p,x,y,h,lean=0,col='#241d1a',rim='#8a7a52'):
    def br(x,y,a,l,w,d):
        X,Y=x+math.cos(a)*l,y+math.sin(a)*l; p.arm([(x,y),((x+X)/2+p.r.uniform(-1,1)*l*.10,(y+Y)/2),(X,Y)],[w,w*.8,w*.55],col,lw=max(3,w*.16),shade=(w*.2,0),rim=rim if d>2 else None)
        if d>0: [br(X,Y,a+s*p.r.uniform(.3,.62),l*p.r.uniform(.60,.78),w*.56,d-1) for s in ((-1,1) if p.r.uniform()<.8 else (-1,.2,1))]
    br(x,y,-math.pi/2+lean,h*.36,h*.085,4)
def land(seed,hor=1000,hx=540,hw=950,hh=560,ch=.8,crot=0,eyes=0,sleep=True,tomb=8,top='#0b171a',low='#4d6a52',moon=(860,170),field='#40502c'):
    """night sky, the hill with the chapel on it, a wet field in front"""
    L=Layer(.6); p=Pen(L.c,seed); c=L.c; p.sky(top,low,hor=hor,clouds=7,tint='#3a5648',stars=26)
    if moon: glow(c,*moon,320,'#dfe8c0',.35); p.oval(*moon,62,62,'#dfe2c4',lw=7,shade=(20,8))
    P=[(hx-hw*1.5,hor+90),(hx-hw,hor+10),(hx-hw*.62,hor-hh*.46),(hx-hw*.28,hor-hh*.92),(hx,hor-hh),(hx+hw*.3,hor-hh*.9),(hx+hw*.62,hor-hh*.42),(hx+hw,hor+10),(hx+hw*1.5,hor+90)]
    if ch: chapel(p,hx+hw*.02,hor-hh*.985,ch,crot)
    p.shape(P,HILL,lw=11,shade=(hw*.10,16),hatch=70,rim='#7fae86')
    for _ in range(26): X=hx+p.r.uniform(-.7,.7)*hw; Y=hor-hh*(.92-1.0*abs(X-hx)/hw)*p.r.uniform(.15,.9); p.grass(X-40,X+40,Y,5,26)
    if sleep: [lid(p,hx+i*hw*.24,hor-hh*.47,hw*.15) for i in (-1,1)]
    if tomb: [grave(p,hx+(k-(tomb-1)/2)*hw*.085+p.r.uniform(-10,10),hor-hh*(.90-.012*(k-(tomb-1)/2)**2)+26,.20*max(ch,.6),k,p.r.uniform(-.15,.15)) for k in range(tomb) if abs(k-(tomb-1)/2)>1.2]
    vgrad(c,-B,hor,LW,LH,[(0,field,1),(.3,'#2f3d24',1),(1,'#1a2418',1)]); p.line([(-B,hor+3),(540,hor-4),(W+B,hor+4)],9); 
    for k in range(6): p.grass(-B,W+B,hor+40+k*k*26,34,24+k*9)
    [glow(c,p.r.uniform(-100,1180),hor+p.r.uniform(-10,80),p.r.uniform(200,380),'#b8cfae',.13) for _ in range(6)]; return L
def furrow(p,pts,ws,col=MUD):
    p.arm(pts,ws,col,lw=9,shade=(8,0),hatch=26); Q=p.curve(pts,False,6); W_=np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(ws)),ws)
    for (x,y),w in list(zip(Q,W_))[::2]:
        for i in (-1,1): p.oval(x+i*w*.52,y+p.r.uniform(-6,6),w*p.r.uniform(.10,.18)+3,w*.09+3,'#5d432e',lw=max(3,w*.03),shade=(2,3),hatch=1)
    for i in (-.25,.05,.28): p.line([(x+i*w,y) for (x,y),w in zip(Q,W_)],5,a=.6)
def house(p,x,y,z,lit=True):
    """our farmhouse; x = middle, y = ground"""
    p.shape([(x-250*z,y-300*z),(x-180*z,y-480*z),(x+190*z,y-480*z),(x+260*z,y-300*z)],'#4a2f28',smooth_=False,lw=10*z,hatch=26,rim='#a0664a',shade=(20*z,12*z)); [p.line([(x-(240-j*16)*z,y-(320+j*40)*z),(x+(250-j*16)*z,y-(320+j*40)*z)],4*z,a=.6,smooth_=False) for j in range(4)]
    p.box(x+90*z,y-560*z,60*z,130*z,'#6b5a50',lw=9*z,hatch=6); p.box(x-220*z,y-304*z,450*z,304*z,'#b3a888',lw=10*z,shade=(40*z,10*z),hatch=24)
    if lit: glow(p.c,x,y-170*z,480*z,AMB,.45)
    p.box(x-44*z,y-196*z,96*z,196*z,RUST,lw=9*z,shade=(10*z,0)); p.oval(x+34*z,y-96*z,7*z,7*z,'#e0b84a',lw=3*z)
    for X in (-150,130): p.box(x+(X-42)*z,y-220*z,84*z,90*z,AMB if lit else '#1a2220',lw=8*z,shade=None); p.line([(x+X*z,y-220*z),(x+X*z,y-130*z)],6*z,smooth_=False); p.line([(x+(X-42)*z,y-176*z),(x+(X+42)*z,y-176*z)],6*z,smooth_=False)
# ---------------- things ----------------
def grave(p,x,y,z,k,rot=0,name=None,mud=False):
    """headstone; x,y = middle of the base. kind 0 is grandfather's"""
    c=p.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z); col=BONE if name else STONE2[k%4]; q=dict(lw=11 if z>.35 else 16,hatch=26 if z>.3 else 3,shade=(26,12),rim='#e6e6c8'); j=0 if name else 1+k%4
    if j==0: p.shape([(-130,10),(-136,-250),(-128,-330),(-80,-392),(0,-412),(62,-396),(84,-356),(122,-336),(138,-250),(132,10)],col,**q); p.line([(84,-356),(60,-300),(78,-250),(50,-200)],7); p.shape([(-134,-70),(-90,-58),(-40,-22),(-20,10),(-132,10)],MOSS,lw=6,hatch=10,shade=None); p.line([(-104,-240),(-98,-318),(-60,-362),(0,-378),(56,-362)],6,a=.7)
    if j==1: p.shape([(-46,10),(-44,-190),(-130,-190),(-130,-270),(-44,-270),(-40,-372),(40,-372),(44,-270),(130,-270),(130,-190),(44,-190),(46,10)],col,smooth_=False,**q)
    if j==2: p.shape([(-120,10),(-120,-260),(-70,-330),(0,-300),(70,-330),(120,-260),(120,10)],col,smooth_=False,**q); p.line([(-70,-200),(70,-200)],8,a=.8); p.line([(-60,-160),(60,-160)],8,a=.8); p.line([(-70,-120),(50,-120)],8,a=.8)
    if j==3: p.shape([(-70,10),(-50,-400),(0,-460),(50,-400),(70,10)],col,smooth_=False,**q); p.line([(-54,-60),(56,-60)],8)
    if j==4: p.shape([(-104,10),(-104,-180),(-70,-260),(0,-286),(70,-260),(104,-180),(104,10)],col,**q); p.oval(0,-170,40,44,'#6a6e64',lw=8,shade=(8,6)); p.line([(-60,-80),(60,-80)],8,a=.8)
    if name: words(c,name,0,-178,74,'#33332a'); words(c,'1941 - 2026',0,-118,38,'#33332a'); p.line([(-26,-322),(26,-322)],9,smooth_=False,taper=False); p.line([(0,-354),(0,-262)],9,smooth_=False,taper=False)
    c.restore()
    if mud:
        def clod(X,Y,r,cl): n=int(p.r.integers(5,8)); o=p.r.uniform(0,6); p.shape([(X+math.cos(o+a*6.283/n)*r*p.r.uniform(.8,1.25),Y+math.sin(o+a*6.283/n)*r*.72*p.r.uniform(.8,1.2)) for a in range(n)],cl,smooth_=False,lw=6*max(z,.6),hatch=2 if r>22 else 0,shade=(r*.22,r*.26),wob=.6)
        p.shape([(x-250*z,y+44*z),(x-190*z,y-14*z),(x-90*z,y+8*z),(x+20*z,y+16*z),(x+110*z,y+4*z),(x+200*z,y-18*z),(x+260*z,y+46*z),(x+120*z,y+76*z),(x-110*z,y+78*z)],MUD,lw=8*z,hatch=int(16*z),shade=(10*z,-12*z)); idx=p.r.permutation(17)
        for i in idx: a=(i-8)/8; clod(x+a*225*z+p.r.uniform(-14,14)*z,y+(p.r.uniform(-6,52)-26*a*a)*z,p.r.uniform(15,46)*z,('#5d432e','#4f3826','#6b5038')[i%3])
        for i in range(12): X=x+p.r.uniform(-240,240)*z; p.oval(X,y+p.r.uniform(50,90)*z,p.r.uniform(6,14)*z,p.r.uniform(5,10)*z,MUD,lw=4*z)
def lantern(p,x,y,z,on=True):
    """x,y = the hand on the ring"""
    c=p.c
    if on: glow(c,x,y+170*z,760*z,AMB,.55)
    p.line([(x-62*z,y+120*z),(x-50*z,y+30*z),(x,y),(x+50*z,y+30*z),(x+62*z,y+120*z)],8*z); p.shape([(x-50*z,y+100*z),(x-30*z,y+60*z),(x+30*z,y+60*z),(x+50*z,y+100*z)],'#5a6a62',smooth_=False,lw=7*z,rim='#c8d8c0')
    p.shape([(x-46*z,y+100*z),(x+46*z,y+100*z),(x+60*z,y+170*z),(x+46*z,y+240*z),(x-46*z,y+240*z),(x-60*z,y+170*z)],'#ffd873',lw=8*z,shade=None); glow(c,x,y+178*z,70*z,'#fffbe0',1); p.shape([(x,y+130*z),(x+16*z,y+180*z),(x,y+214*z),(x-16*z,y+180*z)],'#fff6c8',lw=4*z,shade=None); [p.line([(x+i*24*z,y+102*z),(x+i*32*z,y+170*z),(x+i*24*z,y+238*z)],4*z) for i in (-1,1)]
    p.box(x-58*z,y+238*z,116*z,46*z,'#5a6a62',lw=7*z,rim='#c8d8c0')
def cap(p,x,y,z):
    p.shape([(x-104*z,y-70*z),(x-118*z,y-128*z),(x-74*z,y-184*z),(x+10*z,y-196*z),(x+90*z,y-178*z),(x+124*z,y-120*z),(x+106*z,y-70*z),(x,y-92*z)],'#5a4a38',lw=8*z,hatch=22,rim='#c0a070',shade=(18*z,8*z)); p.shape([(x-106*z,y-66*z),(x-70*z,y-96*z),(x,y-104*z),(x+70*z,y-96*z),(x+108*z,y-66*z),(x+60*z,y-70*z),(x,y-76*z),(x-60*z,y-70*z)],'#3e3226',lw=7*z); [p.line([(x+i*34*z,y-104*z),(x+i*28*z,y-184*z)],4*z,a=.5) for i in (-2,-1,1,2)]
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,hat=True,eye=26,**k):
    """the narrator: red-haired young farmer, flat cap, moss jumper, braces"""
    if body: p.coat(x,y+138*z,z,MOSS,lapel=False,pattern='knit',rim='#c2cf86',neck='#b0805f',hands=k.pop('hands',SKIN),**k); [p.arm([(x+i*74*z,y+176*z),(x+i*66*z,y+430*z),(x+i*78*z,y+760*z)],[20*z,20*z,20*z],'#4a2a1c',lw=5*z,shade=None) for i in (-1,1)]; p.shape([(x-60*z,y+156*z),(x+60*z,y+156*z),(x+52*z,y+194*z),(x-52*z,y+194*z)],'#56622f',lw=6*z,hatch=8)
    p.head(x,y,z,SKIN,HAIR,'messy',look,mouth,brow,eye=eye); [p.oval(x+a*z,y+b*z,3*z,3*z,'#9a5a34',lw=.1,outline=False,shade=None) for a,b in ((-56,38),(-44,50),(-64,54),(50,42),(62,52),(42,56),(-36,40),(68,36))]
    if hat: cap(p,x,y,z)
def meback(p,x,y,z,h=1200,**k):
    p.coat(x,y+138*z,z,MOSS,lapel=False,pattern='knit',rim='#c2cf86',neck='#b0805f',h=h,hands=k.pop('hands',SKIN),**k); [p.arm([(x+i*70*z,y+168*z),(x+i*20*z,y+(138+h*.36)*z),(x+i*4*z,y+(138+h*.5)*z)],[20*z]*3,'#4a2a1c',lw=5*z,shade=None) for i in (-1,1)]
    [p.oval(x+i*96*z,y+20*z,18*z,30*z,SKIN,lw=6*z) for i in (-1,1)]; p.oval(x,y+6*z,92*z,122*z,HAIR,lw=8*z,hatch=26); cap(p,x,y+34*z,z)
def mother(p,x,y,z,look=(0,2),body=True,mouth=1):
    if body: p.coat(x,y+138*z,z,'#4a5560',lapel=False,neck='#b98f74',rim='#a8bcc8',hands=None,arms=False); p.shape([(x-170*z,y+330*z),(x-120*z,y+170*z),(x-40*z,y+140*z),(x+40*z,y+140*z),(x+120*z,y+170*z),(x+170*z,y+330*z),(x+60*z,y+400*z),(x,y+520*z),(x-60*z,y+400*z)],'#7a6a52',lw=8*z,hatch=40,rim='#c9b48a')
    p.head(x,y,z,'#d6b096','#a8a49a','bald',look,None,1.1,age=2,eye=29)
    if mouth: p.line([(x-26*z,y+96*z),(x-8*z,y+84*z),(x+10*z,y+86*z),(x+28*z,y+98*z)],7*z); [p.line([(x+k*13*z,y+(74+abs(k)*2)*z),(x+k*12*z,y+84*z)],3*z) for k in (-2,-1,0,1,2)]
    def dots(c): [p.oval(x+a*z,y+b*z,9*z,9*z,'#e8d8b0',lw=2.5*z,shade=None) for a in range(-130,140,52) for b in range(-220,190,48)]
    p.shape([(x-92*z,y-56*z),(x-40*z,y-104*z),(x+40*z,y-104*z),(x+92*z,y-56*z),(x+98*z,y+40*z),(x+70*z,y+124*z),(x+22*z,y+150*z),(x+66*z,y+190*z),(x+118*z,y+130*z),(x+134*z,y+10*z),(x+112*z,y-120*z),(x+50*z,y-186*z),(x-50*z,y-186*z),(x-112*z,y-120*z),(x-134*z,y+10*z),(x-118*z,y+130*z),(x-66*z,y+190*z),(x-22*z,y+150*z),(x-70*z,y+124*z),(x-98*z,y+40*z)],RUST,lw=8*z,hatch=20,rim='#e08a6a',shade=(12*z,8*z),inner=dots); p.shape([(x-26*z,y+146*z),(x+26*z,y+146*z),(x+60*z,y+240*z),(x+16*z,y+210*z),(x-16*z,y+210*z),(x-60*z,y+240*z)],RUST,lw=7*z,hatch=6)
def umbrella(p,x,y,z,col='#22262a',l=430):
    p.line([(x,y),(x,y+l*z)],12*z,smooth_=False,taper=False); p.shape([(x-290*z,y+90*z),(x-220*z,y-40*z),(x-100*z,y-120*z),(x,y-140*z),(x+100*z,y-120*z),(x+220*z,y-40*z),(x+290*z,y+90*z),(x+195*z,y+56*z),(x+100*z,y+84*z),(x,y+56*z),(x-100*z,y+84*z),(x-195*z,y+56*z)],col,lw=10*z,hatch=26,rim='#8fa89a',shade=(30*z,14*z)); [p.line([(x,y-138*z),(x+i*70*z,y-40*z),(x+i*100*z,y+82*z)],5*z,a=.8) for i in (-1,1)]
# ---------------- shots ----------------
def S_grave():
    A=land(1,880,300,700,430,.55,moon=(900,180)); q=Pen(A.c,90); house(q,930,1010,.42); M=Layer(1.0); p=Pen(M.c,2); furrow(p,[(330,900),(380,1000),(460,1130),(530,1270)],[40,90,170,290]); glow(M.c,560,900,620,AMB,.28); grave(p,540,1230,1.55,0,-.05,'ELIAS',True); lantern(p,170,1090,.75)
    F=Layer(1.35); f=Pen(F.c,3); f.grass(-200,1300,1960,70,190,'#101a10'); return Shot([A,M,F],(1.0,1.15,22,-18,0,0),focus=(540,900),seed=1,punch=(1.55,540,900,1440),word_y=1440)
def S_bury():
    A=land(4,1180,540,1000,600,1.0,moon=None,top='#1c2a2c',low='#6f8470'); M=Layer(1.0); p=Pen(M.c,5); baretree(p,60,1330,900,.08)
    p.shape([(330,1300),(760,1300),(860,1460),(230,1460)],'#120e0c',smooth_=False,lw=12,shade=None); p.shape([(410,1290),(470,1240),(640,1240),(700,1290),(660,1390),(440,1390)],'#7a5230',smooth_=False,lw=10,hatch=16,rim='#c99a62'); p.line([(555,1260),(555,1370)],12); p.line([(505,1292),(605,1292)],12); p.shape([(720,1300),(790,1200),(890,1170),(980,1220),(1080,1310)],MUD,lw=11,hatch=24)
    for x,y,z,col in ((210,1010,.62,'#2c3238'),(900,980,.62,'#33302c')): p.coat(x,y+138*z,z,col,lapel=False,hands=None,neck='#a07a60',rim='#8fa89a',h=560); p.oval(x,y+10*z,90*z,116*z,'#3a2c24',lw=8*z,hatch=12); umbrella(p,x+30,y-150,.72)
    F=Layer(1.3); f=Pen(F.c,6); meback(f,540,1560,1.05); s=Shot([A,M,F],(1.0,1.12,-20,20,0,0),focus=(540,1100),seed=2,word_y=880); s.live=rain(); return s
def drywall(p,x0,x1,y,h,seed=0):
    p.box(x0,y,x1-x0,h,'#3c4238',lw=9,shade=None); rows=int(h/62)
    for j in range(rows):
        x=x0-p.r.uniform(0,60)
        while x<x1: w=p.r.uniform(80,170); p.shape([(x+6,y+j*62+8),(x+w*.5,y+j*62+2),(x+w-6,y+j*62+8),(x+w-3,y+j*62+52),(x+w*.5,y+j*62+58),(x+6,y+j*62+52)],('#7c8474','#6a7266','#8b8f7c')[int(p.r.integers(3))],lw=7,shade=(8,9),hatch=4,rim='#b9c2a4'); x+=w
def S_wall():
    A=land(7,900,620,900,470,1.15,moon=(170,200)); M=Layer(1.0); p=Pen(M.c,8); [grave(p,x,960,z,k,r) for x,z,k,r in ((60,.7,2,.05),(300,.62,1,-.08),(880,.72,3,.04))]; drywall(p,-260,1340,930,310); furrow(p,[(480,1240),(490,1300),(520,1390)],[210,260,330]); grave(p,520,1390,1.25,0,.07,'ELIAS',True)
    F=Layer(1.35); f=Pen(F.c,9); f.trunk(1080,150,col='#2e2620',rim='#8a7a52'); f.grass(-200,1300,1960,60,170,'#101a10'); return Shot([A,M,F],(1.0,1.13,-26,22,0,0),focus=(520,1000),seed=3,word_y=1560)
def S_priest():
    A=land(10,1050,800,800,520,1.3,moon=None,top='#1c2a2c',low='#6f8470'); M=Layer(1.0); p=Pen(M.c,11); x,y,z=480,820,1.45; glow(M.c,x,y,620,AMB,.22)
    p.coat(x,y+138*z,z,'#2b2830',lapel=False,rim='#9aa8a0',hands=None,neck='#c4967c',arms=False,w=1.18); p.box(x-46*z,y+150*z,92*z,34*z,'#f0ecd8',lw=7*z); p.box(x-16*z,y+150*z,32*z,34*z,'#ffffff',lw=5*z,shade=None)
    p.head(x,y,z,'#dcae94','#b8b4a8','bald',(-8,-9),None,-.4,age=1,eye=22); p.oval(x-54*z,y+62*z,24*z,17*z,'#cf8f7c',lw=.1,outline=False,shade=None); p.oval(x+66*z,y+62*z,24*z,17*z,'#cf8f7c',lw=.1,outline=False,shade=None); p.line([(x-28*z,y+88*z),(x,y+98*z),(x+38*z,y+80*z)],8*z)
    for i in (-1,1): p.shape([(x+i*78*z,y-60*z),(x+i*108*z,y-50*z),(x+i*116*z,y+20*z),(x+i*88*z,y+40*z),(x+i*84*z,y-10*z)],'#c9c6ba',lw=6*z,hatch=6); p.line([(x+i*33*z+math.cos(a)*32*z,y+math.sin(a)*32*z) for a in np.linspace(0,6.28,14)],5*z,col='#c9a03a',taper=False)
    p.line([(x-4*z,y),(x+4*z,y)],5*z,col='#c9a03a'); p.arm([(x+150*z,y+270*z),(x+230*z,y+390*z),(x+205*z,y+250*z)],[110*z,96*z,76*z],'#2b2830',lw=10,rim='#9aa8a0'); umbrella(p,x+204*z,y-330*z,1.45,l=650); p.hand(x+204*z,y+262*z,1.35,'#dcae94',math.pi,1)
    p.arm([(x-150*z,y+270*z),(x-250*z,y+400*z),(x-240*z,y+270*z)],[110*z,96*z,76*z],'#2b2830',lw=10,rim='#9aa8a0'); p.hand(x-240*z,y+280*z,1.45,'#dcae94',math.pi-.5,1); s=Shot([A,M],(1.0,1.14,14,-14,0,0),focus=(500,840),seed=4,word_y=1440); s.live=rain(90); return s
def ropewrap(p,x,y,w,n=3): [p.arm([(x-w/2,y+j*24),(x,y+14+j*24),(x+w/2,y+j*24)],[22]*3,'#c9a56a',lw=6,shade=(0,5),hatch=8) for j in range(n)]
def cord(p,pts,w=26):
    p.arm(pts,[w]*len(pts),'#c9a56a',lw=7,shade=(0,6)); Q=p.curve(pts,False,8); d=np.gradient(Q,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6
    for (x,y),(a,b) in list(zip(Q,d)): p.line([(x-b*w*.45-a*9,y+a*w*.45-b*9),(x+b*w*.45+a*9,y-a*w*.45+b*9)],4,smooth_=False)
def spike(p,x,y,h,z=1): p.shape([(x-26*z,y-h),(x+26*z,y-h),(x+18*z,y+20),(x-18*z,y+20)],'#6e7a7c',smooth_=False,lw=11,hatch=18,shade=(16,0),rim='#d0dcd8'); p.oval(x,y-h,46*z,18*z,'#8a9698',lw=10,shade=(6,6)); [p.oval(x+a*z,y+16+b,44*z,24,MUD,lw=8,hatch=3) for a,b in ((-50,4),(0,14),(50,2))]
def S_stake():
    A=land(12,760,200,700,420,.6,moon=(880,160)); M=Layer(1.0); p=Pen(M.c,13); glow(M.c,420,900,800,AMB,.32); grave(p,270,1130,1.35,0,-.03,'ELIAS',True); ropewrap(p,268,970,372); cord(p,[(450,1000),(600,1090),(760,1060)],30); spike(p,800,1330,430,1.25); ropewrap(p,800,1010,82,4)
    q=Pen(M.c,14); q.arm([(1300,1420),(1120,1240),(930,1090)],[240,200,140],MOSS,lw=12,hatch=16,rim='#c2cf86'); q.hand(940,1096,2.0,SKIN,1.9,1); q.arm([(1000,1980),(900,1640),(800,1330)],[260,200,150],MOSS,lw=12,hatch=16,rim='#c2cf86'); q.hand(806,1330,2.1,SKIN,math.pi-.2,-1)
    return Shot([A,M],(1.0,1.15,20,-20,0,0),focus=(620,1020),seed=5,word_y=1560)
def S_rope():
    A=land(15,720,240,720,400,.6,moon=None,top='#20302e',low='#8a9a72'); M=Layer(1.0); p=Pen(M.c,16); spike(p,820,1280,430,1.2); ropewrap(p,820,960,80,4); cord(p,[(790,1000),(500,950),(200,900),(-240,850)],32); furrow(p,[(-200,1300),(80,1240),(300,1210)],[200,150,90]); a=Shot([A,M],(1.0,1.12,0,-30,0,0),focus=(700,1000),seed=6,word_y=1500)
    C=Layer(.8); p=Pen(C.c,17); vgrad(C.c,-B,-B,LW,LH,[(0,'#5a6a48',1),(.5,'#36452a',1),(1,'#1a2418',1)]); [p.grass(-B,W+B,200+k*230,60,120) for k in range(9)]; D=Layer(1.0); q=Pen(D.c,18); q.oval(560,900,330,250,MUD,lw=12,hatch=50,shade=(20,-20)); cord(q,[(1400,1240),(1040,1130),(840,960),(620,850)],92)
    for k in range(15): a_=math.pi+(-.95+k*.135); l=q.r.uniform(200,360); q.arm([(640,860),(640+math.cos(a_)*l*.6,860+math.sin(a_)*l*.6+20*math.sin(k)),(640+math.cos(a_+.12)*l,860+math.sin(a_+.12)*l)],[24,15,6],'#d9b87c',lw=6,shade=(3,3))
    return Swap(a,Shot([C,D],(1.0,1.22,0,0,0,0),focus=(560,880),seed=6,word_y=1420))
def S_scar():
    A=land(19,700,540,800,430,.7,moon=(180,150)); M=Layer(1.0); p=Pen(M.c,20); drywall(p,-260,330,690,62); drywall(p,640,1340,690,62); furrow(p,[(500,560),(560,690),(430,860),(620,1050),(470,1270)],[14,46,90,150,250]); glow(M.c,470,1240,520,AMB,.22); grave(p,470,1360,1.0,0,.09,'ELIAS',True); baretree(p,980,1160,720,-.12)
    F=Layer(1.4); f=Pen(F.c,21); f.grass(-200,1300,1980,70,210,'#101a10'); return Shot([A,M,F],(1.18,1.0,-14,14,0,0),focus=(500,1000),seed=7,word_y=1560)
def S_house():
    A=Layer(.6); p=Pen(A.c,22); p.sky('#0b171a','#4d6a52',hor=1050,clouds=7,tint='#3a5648'); glow(A.c,200,170,300,'#dfe8c0',.35); p.oval(200,170,58,58,'#dfe2c4',lw=7,shade=(18,8)); [p.foliage(x,1010,190,150,'#223828',rim='#5a7a5a') for x in (-80,200,900,1140)]; vgrad(A.c,-B,1050,LW,1400,[(0,'#40502c',1),(1,'#1a2418',1)]); [p.grass(-B,W+B,1100+k*70,40,34+k*10) for k in range(8)]; M=Layer(1.0); q=Pen(M.c,23); house(q,560,1130,1.15); baretree(q,1010,1150,760,-.1)
    F=Layer(1.4); f=Pen(F.c,24); c=F.c; c.save(); f.shape([(-60,2100),(-70,1250),(-20,1060),(120,960),(250,1000),(330,1110),(350,1300),(340,2100)],'#6c6d5c',lw=14,hatch=60,rim=AMB,shade=(-60,14)); f.line([(250,1000),(210,1120),(240,1230),(190,1330)],9); f.shape([(-70,1700),(60,1640),(200,1740),(343,1700),(342,1960),(-70,1960)],MOSS,lw=9,hatch=20,shade=None); c.restore(); [f.oval(x,1900+20*math.sin(x),90,70,MUD,lw=10,hatch=8) for x in range(-100,560,110)]
    return Shot([A,M,F],(1.0,1.17,-30,24,0,0),focus=(560,960),seed=8,word_y=1330)
def S_salt():
    A=Layer(.75); p=Pen(A.c,25); c=A.c; rect(c,-B,-B,LW,LH,'#8a8268'); [p.shape([(x,y),(x+190,y-4),(x+186,y+86),(x+4,y+90)],('#958c70','#857c62','#a0977a')[int(p.r.integers(3))],lw=6,hatch=4,smooth_=False,shade=(6,6)) for j,y in enumerate(range(-250,1500,96)) for x in range(-260-(j%2)*90,1400,196)]; p.box(230,-260,620,1420,'#4a3226',lw=14); p.box(280,-260,520,1400,RUST,lw=12,shade=(24,0),hatch=30); [p.line([(280+k*104,-260),(280+k*104,1130)],7) for k in range(1,5)]; p.oval(740,520,30,30,'#d9a83a',lw=9)
    M=Layer(1.0); q=Pen(M.c,26); q.box(130,1130,820,130,'#8f948a',lw=13,shade=(0,24),hatch=30,rim='#e0e6d0'); q.box(-260,1260,1600,1000,'#3a4232',lw=12,hatch=50); glow(M.c,520,1000,620,AMB,.35)
    q.shape([(190,1160),(330,1136),(520,1150),(690,1130),(760,1160),(700,1186),(500,1192),(300,1190)],'#f4f2e4',lw=8,shade=(4,8)); q.arm([(1330,300),(1080,480),(850,640)],[250,200,130],'#4a5560',lw=12,hatch=16,rim='#a8bcc8'); q.hand(860,640,2.1,'#d6b096',1.7,1)
    c=M.c; c.save(); c.translate(740,720); c.rotate(-2.15); q.box(-90,-150,180,270,'#3f6a78',lw=11,hatch=12,rim='#a8d0d8'); q.box(-90,-40,180,80,'#f0ead0',lw=8,shade=None); words(c,'SALT',0,22,64,RUST); c.restore(); q.arm([(640,830),(650,980),(660,1140)],[40,56,90],'#fbfaf0',lw=6,shade=None); [q.oval(660+q.r.uniform(-120,120),q.r.uniform(1010,1150),5,5,'#ffffff',lw=2,shade=None) for _ in range(40)]
    return Shot([A,M],(1.0,1.14,18,-18,0,0),focus=(620,960),seed=9,word_y=1440)
def S_mother():
    A=Layer(.75); p=Pen(A.c,27); rect(A.c,-B,-B,LW,LH,'#4a4a3c'); [p.line([(-B,y),(W+B,y+6)],5,a=.5) for y in range(-200,2100,120)]; p.box(720,-260,500,2500,RUST,lw=14,hatch=30); p.box(690,-260,34,2500,AMB,lw=9,shade=None); glow(A.c,700,800,700,AMB,.4); [p.line([(200+k*70,130),(200+k*70,250+k%2*50)],7) for k in range(4)]; [p.foliage(200+k*70,310+k%2*50,34,70,'#5a6a3a',lobes=6,leaves=4) for k in range(4)]
    M=Layer(1.0); q=Pen(M.c,28,lw=8); mother(q,500,800,2.0,(8,-2)); q.hand(860,1180,2.0,'#d6b096',math.pi-.6,1) if False else None; return Shot([A,M],(1.0,1.20,0,0,0,0),focus=(500,800),seed=10,word_y=1370)
def S_wait():
    A=Layer(.7); p=Pen(A.c,29); c=A.c; rect(c,-B,-B,LW,LH,'#5a5238'); [p.oval(-200+i*120+(j%2)*60,-200+j*120,16,22,'#6e6444',lw=3,shade=None) for i in range(14) for j in range(18)]; p.box(90,260,470,640,'#1a2a26',lw=20,shade=None,inner=lambda c:(vgrad(c,90,260,470,640,[(0,'#0b171a',1),(1,'#4d6a52',1)]),p.shape([(60,840),(180,640),(330,560),(480,640),(620,860)],HILL,lw=8,hatch=16,rim='#7fae86'),chapel(p,330,570,.24),rect(c,90,800,470,120,'#34442a'))); p.line([(325,260),(325,900)],14,smooth_=False,taper=False); p.line([(90,560),(560,560)],14,smooth_=False,taper=False); p.box(60,900,530,50,'#6a4a30',lw=11)
    for i in (0,1): p.shape([(30+i*480,200),(170+i*480-i*20,200),(140+i*500,600),(170+i*470,980),(20+i*480,980)],RUST,lw=11,hatch=18,rim='#e08a6a')
    p.box(800,240,190,420,'#5a3a24',lw=12,hatch=12); p.oval(895,350,74,74,'#ece4c4',lw=9); p.line([(895,350),(895,296)],9); p.line([(895,350),(860,330)],10); p.line([(895,440),(910,590)],7); p.oval(912,600,26,26,'#d9a83a',lw=7)
    M=Layer(1.0); q=Pen(M.c,30); me(q,640,860,1.35,(-10,1),'worry',.8,arms=False,hands=None); q.box(-260,1430,1600,900,'#6a4a30',lw=13,hatch=40,rim='#c99a62'); q.arm([(450,1200),(330,1400),(480,1470)],[150,130,100],MOSS,lw=11,rim='#c2cf86'); q.hand(480,1470,1.5,SKIN,-1.5,1); lantern(q,220,1130,1.1); return Shot([A,M],(1.0,1.13,-18,18,0,0),focus=(540,880),seed=11,word_y=1600)
def S_slide():
    A=Layer(.7); p=Pen(A.c,31); rect(A.c,-B,-B,LW,LH,'#33402c'); [p.grass(-B,W+B,100+k*220,40,110) for k in range(9)]; M=Layer(1.0); q=Pen(M.c,32); glow(M.c,520,820,800,AMB,.35); q.arm([(1000,2100),(860,1600),(700,1200)],[330,270,200],MOSS,lw=13,hatch=16,rim='#c2cf86'); q.hand(720,1290,3.6,SKIN,math.pi-.25,-1); [q.line([(520+math.sin(k*.5)*8+k*22,480-k*36),(530+k*22,462-k*36)],16,col='#d9a83a') for k in range(20)]
    q.oval(520,820,300,300,'#d9a83a',lw=16,shade=(24,24),hatch=20,rim='#fff0a8'); q.oval(520,820,240,240,'#efe8cc',lw=10,shade=(12,12)); q.box(490,480,60,60,'#d9a83a',lw=10)
    for k in range(12): a=k*math.pi/6; q.line([(520+math.sin(a)*(180 if k%3==0 else 200),820-math.cos(a)*(180 if k%3==0 else 200)),(520+math.sin(a)*224,820-math.cos(a)*224)],14 if k%3==0 else 8,smooth_=False,taper=False)
    q.line([(520,820),(520+math.sin(math.pi/3)*120,820-math.cos(math.pi/3)*120)],22,smooth_=False,taper=False); q.line([(520,840),(520,640)],13,smooth_=False,taper=False); q.oval(520,820,18,18,'#8e3322',lw=6); q.arm([(800,1110),(760,1040),(690,990)],[84,74,54],SKIN,lw=10,shade=(6,8)); a=Shot([A,M],(1.0,1.10,0,0,0,0),focus=(520,820),seed=12,word_y=1400)
    C=land(33,860,760,800,460,.7,moon=(170,180)); D=Layer(1.0); q=Pen(D.c,34); furrow(q,[(900,870),(820,980),(640,1120),(470,1300)],[30,100,200,330]); grave(q,430,1330,1.6,0,-.16,'ELIAS',True); [q.oval(X,q.r.uniform(1060,1330),q.r.uniform(10,26),q.r.uniform(8,20),MUD,lw=6) for X in list(q.r.uniform(30,190,9))+list(q.r.uniform(690,880,9))]; [q.line([(700+k*46,820+k*90),(860+k*50,700+k*84),(1000+k*40,610+k*80)],8,col='#dfe2c4',a=.55) for k in range(5)]
    E=Layer(1.4); f=Pen(E.c,35); f.grass(-200,1300,1980,70,210,'#101a10'); return Swap(a,Shot([C,D,E],(1.0,1.26,40,-40,-20,20),focus=(430,1000),seed=12,sway=15,word_y=1560))
def S_others():
    A=land(36,860,540,900,420,.7,moon=(860,150),tomb=0); M=Layer(1.0); p=Pen(M.c,37); glow(M.c,300,1300,600,AMB,.3); furrow(p,[(520,870),(480,1000),(400,1180),(330,1400)],[24,90,190,310]); grave(p,320,1430,1.3,0,-.1,'ELIAS',True); a=Shot([A,M],(1.0,1.08,0,0,0,0),focus=(540,1000),seed=13,word_y=1620)
    C=land(38,760,540,900,400,.7,moon=(860,130),tomb=0); D=Layer(1.0); q=Pen(D.c,39); glow(D.c,540,1100,900,AMB,.25); k=0
    for y,z,n in ((850,.40,9),(960,.58,7),(1110,.82,5),(1330,1.12,4)):
        for i in range(n): X=540+(i-(n-1)/2)*1240/n+q.r.uniform(-26,26); k+=1; furrow(q,[(540+(X-540)*.8,y-120*z),(X,y+6)],[60*z,220*z]); grave(q,X,y+q.r.uniform(-16,16),z,k*7%11,q.r.uniform(-.16,.16),mud=True)
    return Swap(a,Shot([C,D],(1.06,1.28,0,0,20,-20),focus=(540,1000),seed=13,sway=12,word_y=1480))
def S_forty():
    A=land(40,620,900,800,400,.6,moon=(200,150),tomb=0); M=Layer(1.0); p=Pen(M.c,41); k=0
    for j,y in enumerate((740,860,1000,1170,1370)):
        z=.36+.17*j
        for i in range(8-j): X=-160+i*(1400/(7.6-j))+j*46+p.r.uniform(-20,20); k+=1; furrow(p,[(X+420*z,y-70*z),(X+200*z,y-20*z),(X,y+4)],[70*z,150*z,210*z]); grave(p,X,y,z,k*5%13,-.12+p.r.uniform(-.06,.06),mud=True)
    F=Layer(1.35); f=Pen(F.c,42); f.grass(-200,1300,1980,80,220,'#101a10'); return Shot([A,M,F],(1.06,1.12,90,-90,0,0),focus=(540,1000),seed=14,sway=10,word_y=1600)
def S_door():
    A=Layer(.75); p=Pen(A.c,43); c=A.c; p.sky('#0b171a','#4d6a52',hor=700,clouds=3,tint='#3a5648'); p.box(-B,60,LW,2200,'#8f866a',lw=12,shade=None); [p.shape([(x,y),(x+190,y-4),(x+186,y+86),(x+4,y+90)],('#958c70','#857c62','#a0977a')[int(p.r.integers(3))],lw=6,hatch=4,smooth_=False,shade=(6,6)) for j,y in enumerate(range(80,1500,96)) for x in range(-260-(j%2)*90,1400,196)]; p.box(270,250,540,1200,'#4a3226',lw=14); p.box(320,300,440,1150,RUST,lw=12,shade=(24,0),hatch=30); [p.line([(320+k*88,300),(320+k*88,1430)],7) for k in range(1,5)]; p.oval(700,800,26,26,'#d9a83a',lw=9); glow(c,540,190,560,AMB,.6); p.shape([(500,170),(580,170),(566,250),(514,250)],AMB,lw=9,smooth_=False,shade=None); p.box(-B,-B,LW,330,'#4a2f28',lw=12,hatch=20)
    M=Layer(1.0); q=Pen(M.c,44); vgrad(M.c,-B,1340,LW,1000,[(0,'#3a4a2c',1),(1,'#1a2418',1)]); [grave(q,x,y,z,k,r) for x,y,z,k,r in ((60,1330,.95,1,.08),(330,1320,.9,2,-.05),(800,1320,.95,3,.06),(1040,1340,.9,0,-.1))]; grave(q,560,1420,1.3,0,.04,'ELIAS',True); [grave(q,x,y,z,k,r,mud=True) for x,y,z,k,r in ((180,1600,1.15,3,.1),(930,1590,1.15,1,-.08))]
    F=Layer(1.3); f=Pen(F.c,45); grave(f,540,2060,1.5,5,.05); return Shot([A,M,F],(1.0,1.16,0,0,20,-16),focus=(540,1000),seed=15,word_y=640)
def S_ear():
    A=Layer(.75); p=Pen(A.c,46); vgrad(A.c,-B,-B,LW,LH,[(0,'#0b171a',1),(.35,'#2f4434',1),(1,'#22301e',1)]); [grave(p,x,760,z,k,r) for x,z,k,r in ((60,1.1,1,.06),(360,1.0,2,-.05),(700,1.15,3,.05),(1010,1.0,0,-.08))]; [p.grass(-B,W+B,820+k*50,50,60) for k in range(5)]; M=Layer(1.0); q=Pen(M.c,47); c=M.c; glow(c,860,820,700,AMB,.4); lantern(q,930,660,1.0)
    c.save(); c.translate(560,1030); c.rotate(-1.5); q.lw=8; q.coat(0,190,1.7,MOSS,lapel=False,pattern='knit',rim='#c2cf86',neck='#b0805f',hands=None,arms=False); me(q,0,0,1.7,(-3,-3),'worry',1.2,body=False,eye=28); c.restore()
    q.shape([(-260,1190),(100,1176),(500,1196),(900,1180),(1340,1190),(1340,2200),(-260,2200)],MUD,lw=12,hatch=80,smooth_=False,shade=None); q.grass(-B,W+B,1200,90,60); q.arm([(-60,1330),(60,1230),(200,1196)],[170,140,100],MOSS,lw=11,hatch=8,rim='#c2cf86'); q.hand(206,1192,1.9,SKIN,-1.5,1)
    F=Layer(1.3); f=Pen(F.c,48); f.grass(-200,1300,1980,70,210,'#101a10'); return Shot([A,M,F],(1.0,1.12,-12,12,0,0),focus=(540,1010),seed=16,punch=(1.6,600,1030,1500),word_y=1500)
def S_hide():
    A=Layer(.8); p=Pen(A.c,49); rect(A.c,-B,-B,LW,LH,'#33241a'); [p.oval(p.r.uniform(-B,W+B),p.r.uniform(-B,2100),p.r.uniform(16,60),p.r.uniform(12,40),('#4a3424','#5d432e','#6e6a5c')[int(p.r.integers(3))],lw=6,hatch=3) for _ in range(90)]; [p.arm([(x,-260),(x+p.r.uniform(-90,90),60),(x+p.r.uniform(-160,160),340+p.r.uniform(-60,120))],[34,22,5],'#7a5c3c',lw=6,shade=(5,0)) for x in range(-100,1200,130)]
    M=Layer(1.0); q=Pen(M.c,50,lw=9); glow(M.c,540,700,900,'#9ab08a',.25); q.shape([(200,250),(880,250),(1080,620),(980,2100),(100,2100),(0,620)],'#1a120c',smooth_=False,lw=16,shade=None); [q.line([(120+k*160,2100),(150+k*145,300)],7,col='#4a3424') for k in range(6)]
    x,y,z=540,800,2.05; q.coat(x,y+138*z,z,'#3a3c40',shirt='#c9c6b0',tie='#4a2a1c',neck='#8f9a82',hands=None,arms=False,rim='#8fa89a'); q.head(x,y,z,'#a8b096','#d8d8c4','bald',(0,-8),None,1.4,age=2,eye=33)
    q.shape([(x-92*z,y+20*z),(x-60*z,y+66*z),(x-30*z,y+58*z),(x,y+64*z),(x+30*z,y+58*z),(x+60*z,y+66*z),(x+92*z,y+20*z),(x+88*z,y+110*z),(x+50*z,y+176*z),(x+20*z,y+240*z),(x,y+210*z),(x-24*z,y+246*z),(x-52*z,y+176*z),(x-88*z,y+110*z)],'#d8d8c4',lw=8*z,hatch=50,shade=(14*z,8*z)); q.oval(x,y+96*z,26*z,14*z,'#1a0c0a',lw=6*z,shade=None)
    [q.shape([(x+i*70*z,y-110*z),(x+i*104*z,y-90*z),(x+i*118*z,y-10*z),(x+i*92*z,y+20*z),(x+i*86*z,y-50*z)],'#d8d8c4',lw=6*z,hatch=8) for i in (-1,1)]
    q.arm([(900,1960),(860,1600),(690,1260)],[250,200,130],'#3a3c40',lw=12,hatch=14,rim='#8fa89a'); q.shape([(610,1190),(700,1150),(790,1180),(800,1290),(720,1350),(620,1330)],'#a8b096',lw=9,shade=(16,8)); [q.arm([(640+k*36,1230-k*8),(690+k*40,1180),(660+k*30,1290)],[52,50,40],'#a8b096',lw=8) for k in (3,2,1)]; q.arm([(640,1270),(590,1130),(552,960)],[62,52,36],'#a8b096',lw=9,shade=(8,0)); q.shape([(538,980),(546,946),(562,944),(570,976)],'#d9d6b4',lw=5,shade=None); [q.line([(560+k*14,1080+k*50),(600+k*14,1070+k*50)],5) for k in range(2)]
    return Shot([A,M],(1.0,1.30,0,0,0,0),focus=(540,840),seed=17,sway=9,word_y=1440)
def S_run():
    A=land(51,560,540,700,330,.5,moon=None,tomb=0); M=Layer(1.0); p=Pen(M.c,52); k=0; meback(p,540,760,.5,h=440,legs=240) if False else None; glow(M.c,540,1500,900,AMB,.3)
    for y,z,n in ((980,.62,6),(1130,.80,5),(1320,1.05,4)):
        for i in range(n): X=540+(i-(n-1)/2)*1220/n+p.r.uniform(-30,30); k+=1; grave(p,X,y+p.r.uniform(-20,20),z,k*5%7,p.r.uniform(-.24,.24),mud=True)
    F=Layer(1.3); f=Pen(F.c,53); f.box(-B,1600,LW,700,'#5a5e54',lw=14,hatch=40,rim=AMB); a=Shot([A,M,F],(1.0,1.10,0,0,0,0),focus=(540,1100),seed=18,word_y=1500)
    C=Layer(.8); p=Pen(C.c,54); rect(C.c,-B,-B,LW,LH,'#3c4c2a'); [p.grass(-B,W+B,-200+k*120,46,60) for k in range(20)]; D=Layer(1.0); q=Pen(D.c,55); hx,hy=540,70
    for i in range(13): an=math.pi/2+(i-6)*.155; R=1230+90*math.sin(i*2.1); e=(hx+math.cos(an)*R,hy+math.sin(an)*R); furrow(q,[(hx+math.cos(an)*300,hy+math.sin(an)*300),(hx+math.cos(an+.03)*760,hy+math.sin(an+.03)*760),e],[26,46,78])
    for i in range(13): an=math.pi/2+(i-6)*.155; R=1230+90*math.sin(i*2.1); X,Y=hx+math.cos(an)*R,hy+math.sin(an)*R; q.c.save(); q.c.translate(X,Y); q.c.rotate(an-math.pi/2); q.box(-52,-14,104,40,STONE2[i%4] if i!=6 else BONE,lw=9,hatch=6,rim='#e6e6c8',shade=(8,10)); [q.oval(u*22,46,20,14,MUD,lw=6) for u in (-2,-1,0,1,2)]; q.c.restore()
    q.oval(hx,hy-40,520,400,'#14211a',lw=16,hatch=140,rim='#7fae86',shade=(-30,-40)); [q.oval(hx,hy-40,520-j*110,400-j*86,('#14211a','#101a15','#0c1410','#080e0b')[j-1],lw=6,hatch=20,shade=None) for j in (1,2,3)]; [lid(q,hx+i*190,190,135) for i in (-1,1)]; return Swap(a,Shot([C,D],(1.22,1.0,0,0,0,0),focus=(540,700),seed=18,sway=9,word_y=1000,grade=1.45))
def S_look():
    A=Layer(.7); p=Pen(A.c,56); p.sky('#0b171a','#3a5444',hor=2000,clouds=10,tint='#3a5648',stars=40); M=Layer(1.0); q=Pen(M.c,57); baretree(q,960,1500,1300,-.12); glow(M.c,270,620,900,AMB,.35); me(q,590,900,1.6,(0,-15),'worry',1.4,arms=False,hands=None,eye=30); q.arm([(400,1230),(230,1130),(270,700)],[180,150,110],MOSS,lw=12,hatch=14,rim='#f0dc8a'); lantern(q,270,560,1.15); q.hand(270,690,1.75,SKIN,math.pi,1); return Shot([A,M],(1.0,1.17,0,0,-22,26),focus=(560,860),seed=19,word_y=1460)
def bigeye(p,x,y,r,look=(0,0)):
    c=p.c; glow(c,x,y,r*2.0,'#ffb43a',.45)
    def inn(c):
        c.set_source_rgba(*rgb('#efe6bc')); c.paint(); [p.line([(x+math.cos(a)*r*1.5,y+math.sin(a)*r*.95),(x+math.cos(a+.1)*r*1.0,y+math.sin(a+.1)*r*.7),(x+math.cos(a-.05)*r*.62,y+math.sin(a-.05)*r*.6)],7,col='#a8382a') for a in np.linspace(0,6.1,17)]
        X,Y=x+look[0],y+look[1]; p.oval(X,Y,r*.56,r*.56,'#e09a24',lw=11,shade=(12,14)); [p.line([(X+math.cos(a)*r*.2,Y+math.sin(a)*r*.2),(X+math.cos(a)*r*.5,Y+math.sin(a)*r*.5)],6,col='#7a3a10',smooth_=False) for a in np.linspace(0,6.1,26)]; p.oval(X,Y,r*.15,r*.17,'#050505',lw=4,shade=None); c.arc(X-r*.2,Y-r*.24,r*.07,0,7); fill(c,'#ffffff',.9)
    p.shape([(x-r*1.45,y+r*.08),(x-r*.9,y-r*.55),(x,y-r*.86),(x+r*.9,y-r*.55),(x+r*1.45,y+r*.08),(x+r*.85,y+r*.6),(x,y+r*.78),(x-r*.85,y+r*.6)],'#efe6bc',lw=17,shade=(20,24),inner=inn)
    for k in range(13): t=k/12; X=x-r*1.4+2.8*r*t; Y=y+r*.06-r*.9*(1-(2*t-1)**2); p.line([(X,Y),(X+(t-.5)*r*.3,Y-r*.16),(X+(t-.5)*r*.8,Y-r*.34)],15,col='#0c140f'); 
    for j in (1,2): p.line([(x-r*(1.4+.1*j),y+r*(.1+.2*j)),(x,y+r*(.86+.18*j)),(x+r*(1.4+.1*j),y+r*(.1+.2*j))],12-2*j,a=.85)
def S_end():
    def base(open_):
        A=Layer(.85); p=Pen(A.c,58); c=A.c; p.sky('#0b171a','#4d6a52',hor=900,clouds=6,tint='#3a5648',stars=30); chapel(p,560,262,.75,.20 if open_ else 0,not open_)
        p.shape([(-420,1500),(-260,960),(-60,560),(200,320),(540,240),(880,320),(1140,560),(1340,960),(1500,1500)],HILL,lw=15,shade=(70,24),hatch=260,rim='#8fbf94'); [p.grass(X-60,X+60,Y,7,46) for X,Y in ((p.r.uniform(-200,1280),p.r.uniform(420,1500)) for _ in range(90)) if Y>320+abs(X-540)*.55]
        if open_: [bigeye(p,540+i*226,800,142,(-i*6,36)) for i in (-1,1)]; p.line([(540+u*330,1190+60*(1-u*u)) for u in np.linspace(-1,1,9)],26); [p.line([(540+u*330,1190+60*(1-u*u)),(540+u*340,1240+66*(1-u*u))],10) for u in np.linspace(-.9,.9,14)]
        else: [lid(p,540+i*226,800,176) for i in (-1,1)]; p.line([(540+u*330,1190+60*(1-u*u)) for u in np.linspace(-1,1,9)],12,a=.8)
        vgrad(c,-B,1480,LW,900,[(0,'#2f3d24',1),(1,'#141c12',1)]); p.line([(-B,1484),(540,1474),(W+B,1484)],10); [p.grass(-B,W+B,1520+k*70,60,60+k*16) for k in range(6)]
        M=Layer(1.0); q=Pen(M.c,59); glow(M.c,470,1600,420,AMB,.45); meback(q,560,1470,.42,h=460,legs=230); lantern(q,484,1590,.42); return A,M
    return Swap(Shot(base(0),(1.0,1.06,0,0,0,0),focus=(540,820),seed=20,word_y=1370),Shot(base(1),(1.04,1.28,0,0,0,0),focus=(540,840),seed=20,sway=12,word_y=1370))
DIM=dict(bury=1.18,priest=1.08,door=.82,mother=.86,salt=.88,wait=.88,slide=.95,scar=1.12,rope=1.12,end=1.18,hide=1.12)
def dim(k,f):
    def g():
        s=f(); m=DIM.get(k,1); s.g*=m
        return s
    return g
SHOTS={k[2:]:dim(k[2:],v) for k,v in list(globals().items()) if k.startswith('S_')}
if __name__=='__main__':
    if sys.argv[1]=='still':
        T=[]
        for i in sys.argv[3:]:
            i,cl=(i[:-1],True) if i.endswith('+') else (i,False); s=SHOTS[i](); im=grade(s.frame(.6,1.0,cl),s.g); print(i,cl,'mean %.0f'%im.mean()); im=word(im,i,(s.pu[3] if cl and len(s.pu)>3 else s.wy) or 1240); T.append(cv2.resize(im,(486,864),interpolation=cv2.INTER_AREA))
        T+=[np.zeros_like(T[0])]*(-len(T)%4); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[j:j+4]) for j in range(0,len(T),4)]))
    else: render(SHOTS,'v.mp4')
