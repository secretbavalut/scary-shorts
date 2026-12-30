import sys; from ink import *
SIGN='#1f6b48'; WHT='#e9e6d2'; ROSE='#b0566a'; DUST='#a3785a'; DENIM='#3f5f8a'; SKIN='#cf9f7c'; TAN='#a98a55'; LITE='#ffe9a8'; ROAD='#3c3644'
class Swap(Shot):
    """one picture until the punch word, another one after it"""
    def __init__(s,a,b,wy=None): s.a,s.b=a,b; s.wy=a.wy; s.g=a.g; s.sd=a.sd; s.live=None; s.pu=(1,0,0,wy or b.wy or 1240)
    def frame(s,p,t,close=False): return (s.b if close else s.a).frame(p,t)
def plain(c,s_,x,y,size,col=WHT,a=1):
    """upright block capitals (the italic face, straightened)"""
    c.save(); c.select_font_face('HorrorWord'); c.set_font_size(size); e=c.text_extents(s_); c.translate(x,y); c.transform(cairo.Matrix(1,0,.21,1,0,0)); c.move_to(-e[2]/2-e[0]+.10*size,0); c.text_path(s_); c.set_source_rgba(*rgb(col,a)); c.fill(); c.restore()
# ---------------- people ----------------
def stubble(p,x,y,z):
    for _ in range(46):
        a=p.r.uniform(-1,1); X=x+a*70*z; Y=y+(66+60*p.r.uniform(0,1)*(1.05-a*a))*z; p.line([(X,Y),(X+3*z,Y+9*z)],3*z,a=.6,smooth_=False)
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,grin_=0,**k):
    """the narrator: straw-blond, stubble, denim jacket with a sheepskin collar"""
    if body:
        p.coat(x,y+138*z,z,DENIM,shirt='#c9b08a',lapel=False,rim='#9ec0ea',hands=k.pop('hands',SKIN),**k); p.line([(x,y+200*z),(x+2*z,y+760*z)],7*z); [p.oval(x+16*z,y+(300+j*100)*z,8*z,8*z,'#c9962e',lw=4*z) for j in range(4)]; [p.line([(x+i*50*z,y+300*z),(x+i*118*z,y+300*z),(x+i*114*z,y+390*z),(x+i*54*z,y+390*z)],5*z,smooth_=False,closed=True) for i in (-1,1)]
        p.shape([(x-112*z,y+176*z),(x-88*z,y+112*z),(x-44*z,y+140*z),(x,y+196*z),(x+44*z,y+140*z),(x+88*z,y+112*z),(x+112*z,y+176*z),(x+60*z,y+230*z),(x,y+252*z),(x-60*z,y+230*z)],'#d8c9a4',lw=7*z,hatch=20)
    p.head(x,y,z,SKIN,'#b0843a','messy',look,mouth,brow); stubble(p,x,y,z)
    if grin_: grin(p,x,y+88*z,z,grin_)
def meback(p,x,y,z,h=1200,**k):
    p.coat(x,y+138*z,z,DENIM,lapel=False,rim='#9ec0ea',hands=SKIN,h=h,**k); p.shape([(x-112*z,y+190*z),(x-96*z,y+104*z),(x,y+88*z),(x+96*z,y+104*z),(x+112*z,y+190*z),(x,y+222*z)],'#d8c9a4',lw=7*z,hatch=20); p.shape([(x-52*z,y+40*z),(x+52*z,y+40*z),(x+56*z,y+140*z),(x-56*z,y+140*z)],SKIN,lw=6*z,smooth_=False); [p.oval(x+i*104*z,y+12*z,19*z,31*z,SKIN,lw=6*z) for i in (-1,1)]
    p.shape([(x-84*z,y+66*z),(x-102*z,y+10*z),(x-108*z,y-70*z),(x-96*z,y-150*z),(x-66*z,y-122*z),(x-46*z,y-184*z),(x-20*z,y-134*z),(x+8*z,y-192*z),(x+30*z,y-134*z),(x+58*z,y-178*z),(x+72*z,y-120*z),(x+100*z,y-142*z),(x+108*z,y-70*z),(x+102*z,y+10*z),(x+84*z,y+66*z),(x+56*z,y+96*z),(x+30*z,y+76*z),(x,y+102*z),(x-30*z,y+76*z),(x-56*z,y+96*z)],'#b0843a',lw=7*z,hatch=34,smooth_=False,rim='#f0c878')
def grin(p,x,y,z,g=1.0):
    """a polite smile pulled much too far; y = mouth line"""
    w=132*g*z; f=lambda t:y-40*g*z*(2*t-1)**2+8*z; h=lambda t:(5+22*g*(1-(2*t-1)**2))*z; X=lambda t:x-w/2+w*t; U=np.linspace(0,1,9)
    def inn(c):
        c.set_source_rgba(*rgb('#2a0a12')); c.paint(); n=11
        for i in range(n):
            t=(i+.5)/n; b=w/n*.48; [p.shape([(X(t)-b,f(t)+s*h(t)*1.15),(X(t)+b,f(t)+s*h(t)*1.15),(X(t)+b*.95,f(t)+s*1.2*z),(X(t)-b*.95,f(t)+s*1.2*z)],'#f4f0de',smooth_=False,lw=2.4*z,shade=(1.5*z,0),sa=.2) for s in (-1,1)]
    p.shape([(X(t),f(t)-h(t)) for t in U]+[(X(t),f(t)+h(t)) for t in U[::-1]],'#2a0a12',inner=inn,shade=None,lw=6*z)
    for i in (-1,1): p.line([(x+i*(w/2-6*z),y-62*g*z),(x+i*(w/2+14*z),y-40*z),(x+i*(w/2+10*z),y-6*z)],5*z); p.line([(x+i*(w/2+18*z),y-50*z),(x+i*(w/2+26*z),y-30*z),(x+i*(w/2+20*z),y)],3.5*z)
FOLK=[('#d9a986','#3a2620','long','#a8443a','stripe'),('#7a4e34','#17120f','short','#c9a14a','plaid'),('#e0b896','#c9c6bc','bald','#5a6a4a',None),('#c08a62','#5a2f1c','long','#4a7a86',None),('#8f6040','#1b1517','bald','#7a4a6a','knit'),('#e0b48e','#8a5a2a','short','#8a8a5a','plaid')]
def folk(p,x,y,z,k,look=(0,0),g=1.0,body=True,wave=False,**kw):
    sk,hr,st,ct,pt=FOLK[k%6]
    if body: p.coat(x,y+138*z,z,ct,lapel=False,pattern=pt,hands=sk if not wave else None,neck=sk,rim='#f0c0a0',arms=not wave,**kw)
    if wave:
        p.arm([(x-120*z,y+236*z),(x-168*z,y+460*z),(x-160*z,y+640*z)],[104*z,86*z,70*z],ct,lw=7*z); p.hand(x-160*z,y+640*z,z,sk,0,1); p.arm([(x+120*z,y+240*z),(x+240*z,y+230*z),(x+236*z,y+50*z)],[104*z,86*z,70*z],ct,lw=7*z,rim='#f0c0a0'); p.hand(x+236*z,y+60*z,1.15*z,sk,math.pi,1)
    p.head(x,y,z,sk,hr,st,look,None,-.1,age=1 if k%6==2 else 0,eye=28); grin(p,x,y+88*z,z,g)
def stetson(p,x,y,z,col='#6b4f32'):
    p.shape([(x-84*z,y-84*z),(x-96*z,y-170*z),(x-60*z,y-236*z),(x-20*z,y-222*z),(x,y-206*z),(x+20*z,y-222*z),(x+60*z,y-236*z),(x+96*z,y-170*z),(x+84*z,y-84*z)],col,lw=8*z,shade=(22*z,6*z),hatch=16,rim='#c9a070'); p.shape([(x-88*z,y-92*z),(x-91*z,y-122*z),(x,y-110*z),(x+91*z,y-122*z),(x+88*z,y-92*z),(x,y-80*z)],'#2a1c14',lw=5*z,shade=None)
    p.shape([(x-214*z,y-120*z),(x-170*z,y-84*z),(x-90*z,y-92*z),(x,y-84*z),(x+90*z,y-92*z),(x+170*z,y-84*z),(x+214*z,y-120*z),(x+176*z,y-58*z),(x+80*z,y-46*z),(x,y-42*z),(x-80*z,y-46*z),(x-176*z,y-58*z)],col,lw=8*z,shade=(0,-14*z),hatch=12,rim='#c9a070')
def sheriff(p,x,y,z,look=(4,2),smile=0,body=True,**k):
    if body: p.coat(x,y+138*z,z,TAN,shirt='#d8c9a4',tie='#3a2a20',rim='#f0d8a0',neck='#b98660',**k); star(p,x+100*z,y+300*z,40*z)
    p.head(x,y,z,'#c4906a','#8d8a84','bald',look,None,-.2 if smile else .4,age=1,eye=28 if smile else 25); stetson(p,x,y,z)
    p.shape([(x-66*z,y+84*z),(x-52*z,y+62*z),(x,y+54*z),(x+52*z,y+62*z),(x+66*z,y+84*z),(x+34*z,y+80*z),(x,y+72*z),(x-34*z,y+80*z)],'#8d8a84',lw=6*z,hatch=10)
    if smile: grin(p,x,y+100*z,z,smile)
    else: p.line([(x-24*z,y+98*z),(x,y+92*z),(x+24*z,y+98*z)],6*z)
def star(p,x,y,r): p.shape([(x+math.sin(k*math.pi/5)*(r if k%2==0 else r*.45),y-math.cos(k*math.pi/5)*(r if k%2==0 else r*.45)) for k in range(10)],'#e8bc3e',smooth_=False,lw=6,shade=(4,5))
# ---------------- things and places ----------------
def sign(p,x,y,z,num,rot=0,posts=900,wet=False):
    """the green board; x,y = middle"""
    c=p.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z)
    for i in (-1,1): p.box(i*230-24,180,48,posts,'#6b5a4a',lw=9,shade=(12,0),hatch=16)
    p.shape([(-390,-280),(390,-280),(410,-260),(410,260),(390,280),(-390,280),(-410,260),(-410,-260)],SIGN,smooth_=False,lw=14,shade=(24,22),hatch=26,rim='#6fc49a')
    p.line([(-376,-246),(376,-246),(376,246),(-376,246)],9,smooth_=False,closed=True,col=WHT); plain(c,'WELCOME TO',0,-176,50); plain(c,'MERCY WELLS',0,-98,84); p.line([(-300,-66),(300,-66)],6,col=WHT,smooth_=False); plain(c,'POPULATION',0,-14,50); plain(c,num,0,206,238 if len(num)>1 else 262)
    if wet: [p.shape([(X-7,196),(X+7,196),(X+5,196+l*.6),(X+8,196+l),(X,206+l),(X-8,196+l),(X-5,196+l*.6)],WHT,lw=3,shade=None,outline=False) for X,l in wet]
    for i in (-1,1):
        for j in (-1,1): p.oval(i*350,j*222,11,11,'#8d9a98',lw=4,shade=(2,3))
    c.restore()
def cactus(p,x,y,h,col='#3f6b4a'):
    w=h*.17; k=dict(lw=8,hatch=14,rim='#8fc48a')
    p.arm([(x,y-h*.40),(x+h*.24,y-h*.42),(x+h*.25,y-h*.66)],[w*.7,w*.7,w*.55],col,shade=(w*.2,0),**k); p.arm([(x,y-h*.30),(x-h*.22,y-h*.32),(x-h*.23,y-h*.54)],[w*.7,w*.7,w*.55],col,shade=(w*.2,0),**k); p.arm([(x,y+10),(x-4,y-h*.5),(x,y-h)],[w,w*1.1,w*.7],col,shade=(w*.3,0),**k)
    for i in (-1,0,1): p.line([(x+i*w*.25,y),(x+i*w*.27,y-h*.5),(x+i*w*.2,y-h*.95)],4,a=.6)
def desert(seed,hor=1080,moon=(230,300),road=True,vp=540,mesa=True,top='#1c1836',low='#a04f62'):
    L=Layer(.55); p=Pen(L.c,seed); c=L.c; p.sky(top,low,hor=hor,clouds=6,tint='#6a3a58',stars=44)
    if moon: glow(c,*moon,330,'#f6e0c8',.4); p.oval(*moon,70,70,'#f2dfc4',lw=7,shade=(18,8))
    if mesa:
        for x,w,h in ((-200,420,230),(330,260,150),(700,520,290)): p.shape([(x-60,hor+20),(x,hor-h*.55),(x+20,hor-h),(x+w-20,hor-h*1.03),(x+w,hor-h*.5),(x+w+70,hor+20)],'#5a3148',smooth_=False,lw=8,shade=(w*.2,0),hatch=24,rim='#c9707a'); p.line([(x+4,hor-h*.55),(x+w*.5,hor-h*.5),(x+w,hor-h*.55)],5,a=.7)
    vgrad(c,-B,hor,LW,LH,[(0,'#8a5f50',1),(.25,'#6f4c44',1),(1,'#3e2c30',1)]); p.line([(-B,hor),(W+B,hor+4)],8)
    if road:
        p.shape([(vp-16,hor+2),(vp+16,hor+2),(vp+620,2200),(vp-620,2200)],ROAD,smooth_=False,lw=9,shade=None,hatch=20)
        y=hor+20.
        while y<2100: q=(y-hor)/1100; l=30+190*q; p.shape([(vp-4-14*q,y),(vp+4+14*q,y),(vp+5+20*q,y+l),(vp-5-20*q,y+l)],'#e0b84a',smooth_=False,lw=5,shade=None); y+=l*1.9
    p.cracks(-B,W+B,hor+40,2150,22); [p.foliage(p.r.choice([-1,1])*p.r.uniform(420,740)+540,hor+p.r.uniform(60,500),p.r.uniform(30,70),p.r.uniform(20,40),'#6b6a48',lobes=7,leaves=5) for _ in range(9)]
    return L
def cone(c,x,y,x1,y1,w,a=.16,col=LITE):
    d=math.hypot(x1-x,y1-y); nx,ny=-(y1-y)/d,(x1-x)/d; c.move_to(x+nx*20,y+ny*20); c.line_to(x1+nx*w,y1+ny*w); c.line_to(x1-nx*w,y1-ny*w); c.line_to(x-nx*20,y-ny*20); fill(c,col,a)
def vulture(p,x,y,z,mir=1):
    f=lambda P:[(x+a*z*mir,y+b*z) for a,b in P]; p.line(f([(-12,-4),(-14,34)]),9*z); p.line(f([(14,-4),(14,34)]),9*z)
    p.shape(f([(-60,40),(-84,-40),(-60,-130),(0,-170),(54,-130),(60,-50),(30,6),(-20,10)]),'#2a222c',lw=8*z,hatch=24,rim='#8a6a86',shade=(10*z,6*z)); p.shape(f([(20,-120),(54,-160),(74,-140),(60,-100)]),'#d8cdb8',lw=6*z,hatch=8); p.arm(f([(48,-132),(84,-170),(78,-206)]),[24*z,20*z,24*z],'#b5605a',lw=6*z); p.oval(x+84*z*mir,y-212*z,26*z,22*z,'#b5605a',lw=6*z); p.shape(f([(102,-222),(134,-206),(126,-180),(112,-196)]),'#e0cfa0',lw=5*z); p.oval(x+90*z*mir,y-216*z,9*z,9*z,'#f6f3e6',lw=3*z,shade=None); p.oval(x+91*z*mir,y-216*z,2.6*z,2.6*z,'#050505',lw=1,shade=None)
def truckfront(p,x,y,z,driver=True):
    c=p.c; col='#a8443a'
    [p.box(x+i*250*z-60*z,y-90*z,120*z,170*z,'#1a181c',lw=9*z) for i in (-1,1)]
    p.shape([(x-230*z,y-430*z),(x-190*z,y-640*z),(x+190*z,y-640*z),(x+230*z,y-430*z)],col,smooth_=False,lw=10*z,rim='#f08a7a')
    def inn(c):
        rect(c,x-300*z,y-700*z,600*z,300*z,'#26304a')
        if driver: me(p,x+80*z,y-520*z,.52*z,(0,0),'shout',1); 
    p.shape([(x-200*z,y-440*z),(x-168*z,y-612*z),(x+168*z,y-612*z),(x+200*z,y-440*z)],'#26304a',smooth_=False,lw=9*z,shade=None,inner=inn)
    p.shape([(x-300*z,y-420*z),(x-250*z,y-450*z),(x+250*z,y-450*z),(x+300*z,y-420*z),(x+316*z,y-60*z),(x-316*z,y-60*z)],col,smooth_=False,lw=11*z,shade=(30*z,14*z),hatch=20,rim='#f08a7a'); p.box(x-150*z,y-330*z,300*z,180*z,'#2a2a30',lw=8*z); [p.line([(x-140*z,y+(-300+j*36)*z),(x+140*z,y+(-300+j*36)*z)],9*z,col='#aab0b0',smooth_=False,taper=False) for j in range(5)]
    p.box(x-340*z,y-120*z,680*z,60*z,'#9aa0a4',lw=9*z,rim='#ffffff')
    for i in (-1,1): p.oval(x+i*226*z,y-240*z,62*z,62*z,'#fff6d0',lw=10*z,shade=None); glow(c,x+i*226*z,y-240*z,420*z,LITE,.75); glow(c,x+i*226*z,y-240*z,90*z,'#ffffff',.9)
def porchhouse(p,x,y,w,k,folks=True):
    """small wooden house; x = middle, y = porch floor"""
    col=('#6a8a86','#a8785a','#7a6a8a','#8a8a5a')[k%4]; h=w*.62; p.shape([(x-w*.62,y-h),(x,y-h*1.62),(x+w*.62,y-h)],'#3a2834',smooth_=False,lw=8,hatch=12,shade=(w*.1,0),rim='#a86a7a'); p.box(x-w*.5,y-h,w,h,col,lw=8,shade=(w*.12,0)); [p.line([(x-w*.49,y-h+j*22),(x+w*.49,y-h+j*22)],3,a=.45,smooth_=False) for j in range(1,int(h/22))]
    glow(p.c,x,y-h*.85,w*.75,'#ffd070',.6); p.box(x-w*.13,y-h*.72,w*.26,h*.72,'#ffd070',lw=7,shade=None); [p.box(x+i*w*.33-w*.08,y-h*.66,w*.16,h*.3,'#ffd070',lw=6,shade=None) for i in (-1,1)]; p.box(x-w*.56,y,w*1.12,w*.07,'#5a4034',lw=7)
    if folks: folk(p,x-w*.02,y-h*.62,w*.00125,k,wave=True,h=560,legs=60)
def room(seed,col,dado,y=1180,stripe=None):
    L=Layer(.65); p=Pen(L.c,seed); c=L.c; rect(c,-B,-B,LW,LH,col)
    if stripe: [rect(c,-B+i*110,-B,40,LH,stripe) for i in range(16)]
    p.box(-B,y,LW,1100,dado,lw=10,hatch=22,shade=(0,16)); vgrad(c,-B,-B,LW,700,[(0,'#07050c',.7),(1,'#07050c',0)]); return L,p
def ceil(p,x,y,z=1): p.line([(x,-B),(x,y)],8,smooth_=False); glow(p.c,x,y+30*z,760*z,'#ffd98a',.5); p.oval(x,y+30*z,74*z,56*z,'#ffe9a8',lw=9*z,shade=(8,8)); p.box(x-26*z,y-34*z,52*z,30*z,'#4a4a50',lw=7*z)
def fly(p,x,y,z,rot=0):
    c=p.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z); [p.line([(0,0),(i*16,-10+j*10),(i*24,-4+j*14)],3) for i in (-1,1) for j in range(3)]; [p.shape([(0,-4),(i*20,8),(i*16,34),(i*4,20)],'#c9d2d8',lw=3,shade=None) for i in (-1,1)]; p.oval(0,4,11,17,'#1c1a24',lw=3,shade=None); p.oval(0,-15,10,8,'#7a2a2a',lw=3,shade=None); c.restore()
# ---------------- shots ----------------
def S_sign():
    A=desert(1,1120,(860,250),vp=250); M=Layer(1.0); p=Pen(M.c,2); cactus(p,960,1420,520); glow(M.c,520,760,760,LITE,.35); sign(p,520,760,1.08,'212',-.02); 
    F=Layer(1.35); f=Pen(F.c,3); [f.foliage(x,1930,170,110,'#5a5a3c',rim='#c9b070') for x in (-60,960)]; return Shot([A,M,F],(1.0,1.16,24,-20,0,0),focus=(540,800),seed=1,punch=(1.5,520,850,1400),word_y=1300)
def S_paint():
    A=Layer(.9); p=Pen(A.c,4); rect(A.c,-B,-B,LW,LH,SIGN); [p.line([(p.r.uniform(-B,W+B),y),(p.r.uniform(-B,W+B),y+4)],4,a=.35,smooth_=False) for y in range(-240,2100,46)]; glow(A.c,540,700,900,'#7fe0ac',.3); M=Layer(1.0); q=Pen(M.c,5); c=M.c; plain(c,'POPULATION',540,260,130); plain(c,'212',540,930,560,'#12261c',.55); plain(c,'212',528,918,560)
    [q.shape([(X-13,Y),(X+13,Y),(X+9,Y+l*.6),(X+15,Y+l),(X,Y+l+18),(X-15,Y+l),(X-9,Y+l*.6)],WHT,lw=.1,outline=False,shade=(5,3)) for X,Y,l in ((200,905,170),(330,905,90),(530,905,230),(720,905,120),(860,905,190))]
    # lizard
    c.save(); c.translate(800,1330); c.rotate(-.7); q.arm([(-190,30),(-110,-14),(0,0),(120,6)],[10,30,64,46],'#a88a4a',lw=8,hatch=20,rim='#f0d890'); q.oval(150,6,46,32,'#a88a4a',lw=8); q.oval(164,-12,11,11,'#f6f3e6',lw=4,shade=None); q.oval(166,-12,4,4,'#050505',lw=1,shade=None); [q.line([(X,s*20),(X+18,s*60),(X+44,s*66)],13) for X in (-40,80) for s in (-1,1)]; c.restore()
    q.oval(60,1420,26,26,'#8d9a98',lw=8); q.oval(1010,120,26,26,'#8d9a98',lw=8); return Shot([A,M],(1.0,1.14,-16,16,0,0),focus=(540,760),seed=2,word_y=1480)
def swaddle(p,x,y,z,rot):
    """newborn in a striped cotton blanket; x,y = face"""
    c=p.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z); p.shape([(-100,0),(-84,-84),(0,-122),(84,-84),(100,0),(122,130),(104,270),(56,360),(-56,360),(-104,270),(-122,130)],'#d9b0b8',lw=10,hatch=14,rim='#fff0f0',shade=(18,12),inner=lambda c:[p.line([(-150,120+j*46),(0,140+j*46),(150,120+j*46)],10,col='#7a5a8a',taper=False,a=.7) for j in range(6)])
    p.oval(0,-4,74,82,'#8f6040',lw=8,shade=(12,8)); [p.line([(i*30-15,2),(i*30,12),(i*30+15,2)],6) for i in (-1,1)]; p.line([(-3,20),(5,28),(-5,30)],4); p.line([(-14,46),(0,52),(14,46)],5); p.line([(-10,-78),(6,-92),(16,-76)],6); p.shape([(-108,100),(0,70),(108,100),(60,190),(-40,220)],'#c99aa6',lw=8,shade=(8,12)); c.restore()
def S_baby():
    A,p=room(6,'#8a5a5a','#4a3440',stripe='#94645f'); p.box(560,250,440,520,'#26304a',lw=15,shade=None,inner=lambda c:(vgrad(c,560,250,440,520,[(0,'#1c1836',1),(1,'#a04f62',1)]),rect(c,560,650,440,200,'#6f4c44'),sign(p,780,520,.44,'213',0,400))); p.line([(780,250),(780,330)],9,smooth_=False); p.box(530,770,500,40,'#6b4a3a',lw=10); p.oval(170,480,80,96,'#e0b84a',lw=9,shade=(16,14),rim='#fff0a8'); p.line([(170,576),(200,760),(180,960)],5)
    M=Layer(1.0); q=Pen(M.c,7); ceil(q,420,160,.9); x,y,z=400,800,1.3; q.coat(x,y+138*z,z,'#7a4e8a',lapel=False,arms=False,hands=None,neck='#5f3c28',rim='#d8a0e8'); q.head(x,y,z,'#7a4e34','#17120f','long',(6,12),None,.5); q.line([(x-32*z,y+82*z),(x,y+100*z),(x+32*z,y+82*z)],8*z)
    swaddle(q,330,1130,1.0,-1.15); q.arm([(250,1040),(170,1230),(280,1370),(520,1390)],[140,130,110,90],'#7a4e8a',lw=11,rim='#d8a0e8'); q.hand(530,1386,1.4,'#7a4e34',-1.5,1)
    return Shot([A,M],(1.0,1.12,14,-16,0,0),focus=(560,860),seed=3,word_y=1530)
def S_grave():
    A=desert(8,1000,(200,240),road=False); M=Layer(1.0); p=Pen(M.c,9); sign(p,850,820,.40,'212',.03,300)
    for x,y,z in ((90,1120,.8),(330,1060,.55),(620,1090,.6)): p.shape([(x-70*z,y+90*z),(x-70*z,y-70*z),(x-36*z,y-120*z),(x+36*z,y-120*z),(x+70*z,y-70*z),(x+70*z,y+90*z)],'#8f8890',lw=9,hatch=16,shade=(16*z,8*z),smooth_=False); p.line([(x,y-84*z),(x,y-10*z)],9*z); p.line([(x-26*z,y-60*z),(x+26*z,y-60*z)],9*z)
    p.shape([(250,1330),(830,1330),(960,1560),(150,1560)],'#1a1218',lw=13,smooth_=False,shade=None); p.shape([(340,1390),(430,1350),(660,1350),(740,1390),(700,1500),(400,1500)],'#7a5230',smooth_=False,lw=10,hatch=16,rim='#c99a62'); p.line([(545,1370),(545,1470)],12); p.line([(500,1400),(590,1400)],12); p.shape([(760,1340),(830,1220),(930,1160),(1040,1230),(1120,1350)],'#6f4c44',lw=11,hatch=26); p.box(930,850,18,380,'#8a6a42',lw=7); p.shape([(900,1190),(980,1190),(975,1290),(940,1330),(905,1290)],'#8d9a98',lw=9)
    F=Layer(1.35); f=Pen(F.c,10); meback(f,150,1330,1.15); return Shot([A,M,F],(1.02,1.14,20,-20,0,0),focus=(560,1100),seed=4,word_y=1680)
def big(seed,num,rot=0,wet=False,birds=0,hor=1300,moon=(820,230),z=1.18):
    A=desert(seed,hor,moon,vp=900,road=True,top='#151230',low='#7a3f5a'); M=Layer(1.0); p=Pen(M.c,seed+1); glow(M.c,540,720,800,LITE,.3); sign(p,540,740,z,num,rot,wet=wet); 
    for k in range(birds): vulture(p,(300,560,800)[k] if birds>1 else 740,740-280*z-26,(1.0,1.15,.95)[k],(1,-1,-1)[k])
    F=Layer(1.35); f=Pen(F.c,seed+2); [f.foliage(x,1930,150,100,'#5a5a3c',rim='#c9b070') for x in (40,1060)]; return A,M,F
def S_drop(): return Swap(Shot(big(11,'212'),(1.0,1.08,0,0,0,0),focus=(540,800),seed=5,word_y=1330),Shot(big(11,'211',wet=((-150,70),(140,110),(20,50))),(1.10,1.24,0,0,0,0),focus=(540,820),seed=5),1330)
def S_nobody():
    A,p=room(14,'#5a5260','#3a2c34',stripe='#625a68'); p.box(640,330,320,420,'#26304a',lw=13,shade=None); [p.line(P,9,smooth_=False) for P in ([(800,330),(800,750)],[(640,540),(960,540)])]
    M=Layer(1.0); q=Pen(M.c,15); ceil(q,520,140,.9); q.shape([(120,560),(330,560),(400,760),(350,1500),(100,1500),(50,760)],'#7a5230',smooth_=False,lw=13,hatch=24,shade=(20,14),rim='#d9a05f'); q.shape([(140,600),(310,600),(364,766),(322,1460),(128,1460),(86,766)],'#a8566a',smooth_=False,lw=9,shade=(26,20)); [q.line([(130+k*46,640),(120+k*50,1430)],5,a=.5) for k in range(4)]
    x,y,z=680,740,1.3; q.coat(x,y+138*z,z,'#2a2630',shirt=WHT,tie='#14121a',rim='#8a86a8',arms=False,neck='#c4a48c'); q.head(x,y,z,'#d2b49c','#4a4650','bald',(-9,5),'worry',1,age=2); q.shape([(x-84*z,y-84*z),(x-92*z,y-290*z),(x+92*z,y-290*z),(x+84*z,y-84*z)],'#2a2630',smooth_=False,lw=9,hatch=16,rim='#8a86a8'); q.shape([(x-140*z,y-96*z),(x+140*z,y-96*z),(x+146*z,y-72*z),(x-146*z,y-72*z)],'#2a2630',lw=9,smooth_=False); q.box(x-86*z,y-124*z,172*z,30*z,'#a8443a',lw=6)
    for i in (-1,1): q.arm([(x+i*150,1080),(x+i*250,1240),(x+i*300,1120)],[126,110,86],'#2a2630',lw=10,rim='#8a86a8'); q.hand(x+i*302,1130,1.35,'#d2b49c',math.pi+i*.5,-i)
    return Shot([A,M],(1.0,1.14,-14,14,0,0),focus=(560,840),seed=6,word_y=1430)
def S_sheriff():
    A=Layer(.7); p=Pen(A.c,16); rect(A.c,-B,-B,LW,LH,'#6a8a86'); [p.line([(-B,-B+j*66),(W+B,-B+j*66)],5,a=.6,smooth_=False) for j in range(34)]; p.box(560,240,420,1300,'#4a3440',lw=14); p.box(600,290,340,1250,'#a8443a',lw=11,shade=(18,0),hatch=14); [p.box(X,Y,120,h,'#93392f',lw=8,shade=(8,8)) for X in (635,785) for Y,h in ((340,380),(900,440))]; p.oval(900,820,26,26,'#e0b84a',lw=7); p.box(690,760,160,50,'#e0b84a',lw=7); plain(A.c,'27',770,802,46,'#2a1c14')
    M=Layer(1.0); q=Pen(M.c,17); glow(M.c,300,200,900,LITE,.45); q.box(262,120,76,120,'#ffe9a8',lw=9,shade=None); sheriff(q,350,800,1.35,(10,0),arms=False,hands=None); q.arm([(190,1110),(120,1320),(130,1560)],[150,126,100],TAN,lw=11,hatch=8,rim='#f0d8a0'); q.arm([(500,1110),(650,1170),(700,960)],[150,126,96],TAN,lw=11,hatch=8,rim='#f0d8a0'); [q.arm([(660+k*34,960),(664+k*34,890),(690+k*30,900)],[44,46,40],'#c4906a',lw=8,shade=(5,3)) for k in range(4)]; q.shape([(650,930),(790,930),(780,1010),(664,1010)],'#c4906a',lw=8,shade=(10,4))
    for k in range(3): q.line([(840+k*30,850-k*30),(880+k*30,880),(870+k*36,930+k*20)],8,col=WHT,a=.7)
    return Shot([A,M],(1.0,1.12,18,-18,0,0),focus=(560,860),seed=7,word_y=1440)
def S_count():
    A=Layer(.75); p=Pen(A.c,18); c=A.c; rect(c,-B,-B,LW,LH,'#5a4a5e'); [p.line([(-B,-B+j*66),(W+B,-B+j*66)],5,a=.6,smooth_=False) for j in range(34)]; p.box(120,180,840,2000,'#3a2834',lw=16); p.box(170,230,740,1950,'#ffcf7a',lw=12,shade=None,inner=lambda c:vgrad(c,170,230,740,1700,[(0,'#ffd98a',1),(1,'#a05a4a',1)]))
    M=Layer(1.0); q=Pen(M.c,19); folk(q,330,640,1.0,3); folk(q,750,620,1.05,1); folk(q,540,860,1.2,2,(0,1),1.05); F=Layer(1.3); f=Pen(F.c,20); sheriff_hat(f,120,1500,1.3); return Shot([A,M,F],(1.0,1.14,0,0,0,0),focus=(540,800),seed=8,punch=(1.55,540,810,1390),word_y=1390)
def sheriff_hat(p,x,y,z):
    p.coat(x,y+138*z,z,TAN,lapel=False,rim='#f0d8a0',neck='#b98660',hands='#c4906a'); [p.oval(x+i*96*z,y+36*z,18*z,30*z,'#c4906a',lw=6*z) for i in (-1,1)]; p.oval(x,y+20*z,92*z,116*z,'#c4906a',lw=8*z); p.shape([(x-92*z,y-10*z),(x-80*z,y+70*z),(x,y+92*z),(x+80*z,y+70*z),(x+92*z,y-10*z)],'#8d8a84',lw=6*z,hatch=16); stetson(p,x,y+40*z,z)
def S_nine(): return Shot(big(21,'202',.03,((-240,90),(150,60)),1,moon=(180,240)),(1.02,1.16,-14,14,0,0),focus=(540,800),seed=9,word_y=1330)
def S_forty(): return Shot(big(24,'162',-.06,((-130,120),(10,80),(200,140)),3,moon=(900,120),z=1.24),(1.10,1.24,0,0,0,0),focus=(540,760),seed=10,word_y=1360)
def S_diner():
    A=desert(27,1100,(180,200),road=False); M=Layer(1.0); p=Pen(M.c,28); c=M.c; p.box(-60,560,1240,820,'#8d9aa4',lw=14,shade=(0,24),hatch=16,rim='#f0f6fa'); [p.line([(-60,1180+j*36),(1180,1180+j*36)],6,smooth_=False) for j in range(5)]; p.box(-90,520,1300,60,'#a8443a',lw=11); glow(c,540,380,560,'#ff6a7a',.5)
    p.box(200,270,680,240,'#3a2030',lw=13); plain(c,'DINER',540,455,180,'#ff9aa0'); glow(c,540,850,800,'#ffd98a',.45)
    def inn(c):
        vgrad(c,30,650,1020,480,[(0,'#ffe09a',1),(1,'#c97a5a',1)]); [folk(p,x,y,.74,k,(0,1)) for x,y,k in ((150,830,0),(350,800,1),(545,830,2),(740,800,3),(935,830,4))]; p.box(0,1060,1080,90,'#a8443a',lw=9); [p.oval(x,1060,52,14,WHT,lw=6,shade=None) for x in (150,350,545,740,935)]
    p.box(30,650,1020,480,'#ffe09a',lw=15,shade=None,inner=inn); p.line([(380,650),(380,1130)],13,smooth_=False,taper=False) if False else None
    F=Layer(1.35); f=Pen(F.c,29); meback(f,540,1500,1.05); return Shot([A,M,F],(1.0,1.14,50,-50,0,0),focus=(540,860),seed=11,word_y=1240)
def S_plates():
    A=Layer(.9); p=Pen(A.c,30); c=A.c; rect(c,-B,-B,LW,LH,'#d8c9b4'); [rect(c,-B+i*200,-B,100,LH,'#b5605a',.75) for i in range(9)]; [rect(c,-B,-B+j*200,LW,100,'#b5605a',.55) for j in range(13)]; [p.line([(-B+i*100,-B),(-B+i*100,2200)],3,a=.35,smooth_=False) for i in range(17)]; vgrad(c,-B,-B,LW,LH,[(0,'#1a0f1c',.45),(.4,'#1a0f1c',.1),(1,'#1a0f1c',.6)])
    M=Layer(1.0); q=Pen(M.c,31); c=M.c; q.oval(520,800,350,340,WHT,lw=13,shade=(26,26)); q.oval(520,800,250,242,'#dcd8c4',lw=7,shade=(8,8)); q.shape([(380,960),(420,640),(700,800)],'#c98a3a',smooth_=False,lw=11,hatch=14,shade=(14,16),rim='#ffd890'); q.shape([(420,640),(396,870),(620,820)],'#8a2a3a',lw=8,hatch=8,smooth_=False,shade=None); [q.line([(400+k*44,900-k*40),(470+k*46,900-k*30)],9,col='#e8b060') for k in range(5)]; [q.oval(a,b,34,22,'#6f8a5a',lw=6,hatch=6) for a,b in ((560,790),(470,860),(440,720))]
    q.oval(930,470,128,124,WHT,lw=12,shade=(16,16)); q.oval(930,470,94,90,'#2a1a14',lw=8,shade=None); [q.line([(880+k*22,440),(900+k*22,480)],4,col='#8a7a6a',a=.6) for k in range(4)]
    for i,(X,a) in enumerate(((160,.55),(890,-.55))): q.arm([(X+(-1,1)[i]*160,1900),(X+(-1,1)[i]*80,1500),(X,1240)],[230,190,130],('#4a7a86'),lw=12,hatch=12,rim='#a8d8d8'); q.hand(X,1240,2.0,'#c08a62',math.pi-a*.4,(1,-1)[i]); q.box(X-16+(1-2*i)*30,760,32,360,'#aab0b0',lw=8,rim='#ffffff')
    [q.box(170+k*24,640,11,130,'#aab0b0',lw=5) for k in range(3)]; [q.line(P,3,col='#f4f4f0',a=.8) for P in ([(180,660),(300,760),(410,660)],[(200,700),(300,800),(390,780)],[(190,740),(310,860),(400,900)],[(300,760),(310,860)])]
    [fly(q,a,b,1.5,r_) for a,b,r_ in ((610,740,.6),(480,900,2.4),(720,960,-1),(930,460,.2),(330,1080,1.2),(560,600,-2.2))]; return Shot([A,M],(1.0,1.16,-10,10,0,0),focus=(540,800),seed=12,word_y=1400)
def S_blink():
    A,p=room(32,'#4a7a86','#a8443a',stripe='#528490'); M=Layer(1.0); q=Pen(M.c,33,lw=8); ceil(q,200,120,.8); x,y,z=540,780,1.9; q.coat(x,y+138*z,z,'#e0a0a8',shirt=WHT,lapel=True,rim='#ffe0e0',hands=None,arms=False,neck='#c99a78'); q.head(x,y,z,'#dcae8c','#8a2f2a','long',(0,0),None,-.1,eye=31); grin(q,x,y+90*z,z,1.08)
    q.shape([(x-70*z,y-150*z),(x-56*z,y-204*z),(x,y-190*z),(x+56*z,y-204*z),(x+70*z,y-150*z),(x,y-164*z)],WHT,lw=10,hatch=8); fly(q,x+42*z,y-14*z,1.7,.8); fly(q,x-70*z,y+80*z,1.4,-.6); q.box(x+60*z,y+240*z,110*z,54*z,WHT,lw=8); plain(M.c,'JO',x+116*z,y+282*z,64,'#2a1c24')
    return Shot([A,M],(1.0,1.14,0,0,0,0),focus=(540,780),seed=13,punch=(2.0,580,790,1330),word_y=1390)
def S_office():
    A,p=room(34,'#7a6a4a','#3f3028',stripe='#82724f'); p.box(300,330,520,1400,'#26304a',lw=15,shade=None); glow(A.c,560,500,400,'#a04f62',.6); M=Layer(1.0); q=Pen(M.c,35); me(q,560,740,1.1,(-2,8),'shout',1); F=Layer(1.3); f=Pen(F.c,36); f.box(-B,1560,LW,700,'#5a4030',lw=12,hatch=20); sheriff_hat(f,330,1330,1.45); f.box(760,1400,190,170,'#2a2a30',lw=10); f.oval(855,1400,60,18,'#1a1014',lw=7,shade=None)
    a=Shot([A,M,F],(1.0,1.12,16,-12,0,0),focus=(560,780),seed=14,word_y=1180)
    C,p=room(37,'#7a6a4a','#3f3028',stripe='#82724f'); [(p.box(X,300,230,300,WHT,lw=10),p.oval(X+115,430,54,64,'#a88a72',lw=6),plain(C.c,'WANTED',X+115,350,44,'#3a2a20')) for X in (60,790)]; D=Layer(1.0); q=Pen(D.c,38,lw=8); glow(D.c,540,300,900,'#ffd98a',.4); sheriff(q,540,860,1.95,(0,1),1.05,hands=None); return Swap(a,Shot([C,D],(1.05,1.25,0,0,0,0),focus=(540,880),seed=15,sway=10),1400)
def S_drive():
    A=desert(39,900,(850,240)); M=Layer(1.0); p=Pen(M.c,40); [p.foliage(x,y,rx,rx*.6,'#a07a68',leaves=6,lobes=9) for x,y,rx in ((120,1180,200),(960,1200,220),(230,1040,130),(860,1050,140))]; cactus(p,60,1100,420); truckfront(p,540,1420,1.25); F=Layer(1.4); f=Pen(F.c,41); [f.line([(X,1900),(X+(X-540)*.5,2200)],9,a=.6) for X in range(0,1100,120)]
    return Shot([A,M,F],(1.0,1.30,0,0,0,0),focus=(540,950),seed=16,sway=18,word_y=1540)
def S_porch():
    A=desert(42,1160,(860,170),road=False); M=Layer(.85); p=Pen(M.c,43); [porchhouse(p,x,y,w,k) for x,y,w,k in ((60,1130,420,0),(560,1150,470,1),(1060,1130,420,3))]; p.box(-B,1210,LW,1000,ROAD,lw=10,hatch=20)
    F=Layer(1.25); f=Pen(F.c,44); c=F.c; col='#6f2a28'
    f.shape([(-B,-B),(W+B,-B),(W+B,330),(260,330),(60,480),(20,1360),(-B,1360)],col,smooth_=False,lw=13,hatch=20,shade=(0,-18),rim='#f08a7a'); f.shape([(-B,1360),(W+B,1330),(W+B,2200),(-B,2200)],col,smooth_=False,lw=13,hatch=26,shade=(0,-20),rim='#f08a7a'); f.box(740,1560,240,50,'#9aa0a4',lw=10); f.box(1030,-B,400,LH,col,lw=13); c.move_to(420,330); c.line_to(520,330); c.line_to(300,1340); c.line_to(200,1340); fill(c,'#ffffff',.07)
    return Shot([A,M,F],(1.02,1.08,90,-110,0,0),focus=(540,900),seed=17,sway=15,word_y=1480)
def S_one():
    A=desert(45,1060,(230,230),vp=430); M=Layer(1.0); p=Pen(M.c,46); glow(M.c,800,900,420,LITE,.5); p.box(690,940,14,200,'#6b5a4a',lw=5); p.box(880,940,14,200,'#6b5a4a',lw=5); p.box(630,760,330,220,SIGN,lw=10,rim='#6fc49a'); p.line([(646,776),(944,776),(944,964),(646,964)],5,col=WHT,smooth_=False,closed=True); plain(M.c,'MERCY WELLS',795,826,36); glow(M.c,795,900,110,'#ffffff',.95); cactus(p,120,1230,360)
    F=Layer(1.3); f=Pen(F.c,47); f.shape([(-B,1420),(200,1340),(540,1320),(880,1340),(W+B,1420),(W+B,2200),(-B,2200)],'#a8443a',lw=14,hatch=26,shade=(0,-30),rim='#f08a7a'); glow(F.c,560,1330,700,LITE,.30); a=Shot([A,M,F],(1.0,1.2,0,0,0,0),focus=(760,900),seed=18,word_y=1240)
    A2,M2,F2=big(48,'1',0,((-10,60),(24,100)),moon=(170,220),z=1.24); return Swap(a,Shot([A2,M2,F2],(1.15,1.32,0,0,0,0),focus=(540,900),seed=19),1360)
def S_last():
    A=desert(51,1180,(540,330),vp=540,mesa=True); M=Layer(1.0); p=Pen(M.c,52); cc=M.c; cc.save(); p.shape([(500,1420),(590,1420),(760,2200),(420,2200)],'#1c1822',smooth_=False,lw=.1,outline=False,shade=None); cc.restore(); meback(p,540,930,.62,h=440,legs=230); sign(p,900,1090,.38,'1',.04,330); cactus(p,130,1330,300); glow(cc,540,1050,420,LITE,.28)
    return Shot([A,M],(1.16,1.0,0,0,0,0),focus=(540,980),seed=20,word_y=1560)
def S_zero():
    A,M,F=big(53,'1',.02,((-10,60),(24,100)),moon=(860,200)); f=Pen(F.c,56); meback(f,230,1420,1.15); a=Shot([A,M,F],(1.0,1.1,0,0,0,0),focus=(540,800),seed=21,word_y=1330)
    A2=Layer(.9); p=Pen(A2.c,57); rect(A2.c,-B,-B,LW,LH,SIGN); [p.line([(p.r.uniform(-B,W+B),y),(p.r.uniform(-B,W+B),y+4)],4,a=.35,smooth_=False) for y in range(-240,2100,46)]; glow(A2.c,540,760,900,'#7fe0ac',.3); M2=Layer(1.0); q=Pen(M2.c,58); plain(M2.c,'POPULATION',540,240,130); plain(M2.c,'0',554,1126,1040,'#12261c',.55); plain(M2.c,'0',540,1110,1040)
    [q.shape([(X-15,Y),(X+15,Y),(X+10,Y+l*.6),(X+17,Y+l),(X,Y+l+20),(X-17,Y+l),(X-10,Y+l*.6)],WHT,lw=.1,outline=False,shade=(5,3)) for X,Y,l in ((410,1070,220),(500,1100,330),(590,1105,180),(680,1070,280))]; fly(q,860,600,1.8,.7); return Swap(a,Shot([A2,M2],(1.0,1.16,0,0,0,0),focus=(540,740),seed=22),1500)
def S_end():
    def face(seed,g):
        A=desert(59,1250,(880,200),road=False,top='#1a0f28',low='#8a3f5a'); M=Layer(1.0); q=Pen(M.c,60,lw=9); glow(M.c,540,1500,1100,LITE,.4); me(q,540,800,2.1,(0,0) if g else (0,5),None if g else 'worry',-.1 if g else 1.2,grin_=g,hands=None,arms=False); return A,M
    A,M=face(0,0); F=Layer(1.15); f=Pen(F.c,61); [(f.arm([(540+i*620,2150),(540+i*520,1650),(540+i*330,1270)],[330,260,170],DENIM,lw=12,hatch=14,rim='#9ec0ea'),f.hand(540+i*300,1220,2.6,SKIN,math.pi-i*.5,i)) for i in (-1,1)]
    a=Shot([A,M,F],(1.0,1.1,0,0,0,0),focus=(540,820),seed=23,word_y=1370); return Swap(a,Shot(face(1,1.12),(1.18,1.62,0,0,0,0),focus=(540,840),seed=23,sway=9),1480)
DIM=dict(sign=.86,paint=.66,baby=.80,drop=.82,sheriff=.76,count=.80,nine=.88,forty=.86,diner=.74,plates=.64,blink=.68,office=.80,drive=.78,porch=.96,one=.84,zero=.72,end=.84)
def dim(k,f):
    def g():
        s=f(); m=DIM.get(k,1)
        s.g*=m; return s
    return g
SHOTS={k[2:]:dim(k[2:],v) for k,v in list(globals().items()) if k.startswith('S_')}
if __name__=='__main__':
    if sys.argv[1]=='still':
        T=[]
        for i in sys.argv[3:]:
            i,cl=(i[:-1],True) if i.endswith('+') else (i,False); s=SHOTS[i](); im=grade(s.frame(.6,1.0,cl),s.g); print(i,cl,'mean %.0f'%im.mean()); im=word(im,i,(s.pu[3] if cl and len(s.pu)>3 else s.wy) or 1240); T.append(cv2.resize(im,(405,720),interpolation=cv2.INTER_AREA))
        T+=[np.zeros_like(T[0])]*(-len(T)%5); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[j:j+5]) for j in range(0,len(T),5)]))
    else: render(SHOTS,'v.mp4')
