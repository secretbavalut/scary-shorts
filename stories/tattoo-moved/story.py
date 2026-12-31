from inkx import *
INK_='#1d2b62'; INK2='#3a4d96'; SK='#dba07c'; SKD='#b87a58'; NEO='#e0488a'; NAV='#1a1836'; VIO='#4a3a78'; TANK='#c8b83a'; HAIR='#2a1a1e'; LIT='#ffd98a'; FIRE='#ff9a40'
def flat(p,P,col=INK_,smooth_=True): p.shape(P,col,lw=.1,outline=False,shade=None,smooth_=smooth_)
def wolf(p,x,y,z,mir=1,real=False,eat=False,look=0,extra=None):
    """the ink wolf from the side; about 620 wide, x,y = middle of the body"""
    def f():
        T=lambda P:[(a,b) for a,b in P]; col=INK_; o=dict(lw=13,rim=INK2,shade=(8,26),sa=.5) if real else None
        def s(P,c=col,sm=True): p.shape(P,c,smooth_=sm,**(o or dict(lw=.1,outline=False,shade=None)))
        for a,b in ((-190,60),(120,50)): s([(a-30,b-30),(a+40,b-30),(a+34,b+90),(a+14,b+200),(a+50,b+222),(a-20,b+224),(a-14,b+110)],'#141d44')
        s([(-240,-40),(-330,-20),(-420,60),(-470,170),(-400,130),(-330,90),(-230,60)]); s([(-260,-50),(-160,-90),(0,-84),(110,-110),(180,-90),(190,10),(130,80),(0,70),(-120,84),(-230,90),(-280,30)])
        for a,b in ((-240,50),(150,30)): s([(a-40,b-40),(a+46,b-30),(a+36,b+90),(a+10,b+210),(a+52,b+236),(a-26,b+240),(a-18,b+110)])
        s([(100,-100),(150,-190),(180,-230),(196,-310),(236,-236),(262,-300),(282,-216),(330,-180),(420,-140),(430,-112),(400,-92),(330,-86),(250,-40),(170,10)],sm=False)
        [p.line([(a,b),(a+18,b+26),(a+6,b+54)],7,col=INK2) for a,b in ((-200,-50),(-150,-60),(-90,-50),(-30,-54),(30,-60),(80,-70),(140,-120),(170,-60),(-120,10),(-60,20),(40,10),(110,-10),(-210,10))]
        p.oval(290,-176,17,15,'#ffe27a',lw=5,shade=None); p.oval(294+look,-175,5,8,'#050505',lw=1,shade=None); p.oval(424,-128,14,11,'#07070f',lw=3,shade=None)
        if eat: s([(330,-92),(424,-96),(400,-50),(330,-52)],'#3a0c1c',False)
        [p.shape([(340+k*22,-92),(354+k*22,-92),(347+k*22,-68)],'#f0ecd8',smooth_=False,lw=3,shade=None) for k in range(4)]
        if extra: extra()
    c=p.c; c.save(); c.translate(x,y); c.scale(z*mir,z); f(); c.restore()
def rose(p,x,y,z,dead=False):
    if not dead: p.line([(x,y+20*z),(x+10*z,y+150*z),(x-10*z,y+240*z)],13*z,col=INK_); flat(p,[(x+6*z,y+150*z),(x+80*z,y+100*z),(x+90*z,y+160*z)],'#2a6a4a'); [flat(p,[(x+math.cos(a)*r*z+math.cos(a+t)*w*z,y+math.sin(a)*r*z+math.sin(a+t)*w*z) for t in np.linspace(0,5.6,7)],c_) for r,w,c_,n,o in ((46,46,'#8a1f4a',6,0),(26,34,NEO,5,.5),(0,26,'#8a1f4a',1,0)) for a in [o+6.283*k/n for k in range(n)]]; p.line([(x+math.cos(t)*t*5*z,y+math.sin(t)*t*5*z) for t in np.linspace(.5,8,20)],5*z,col='#4a0c28')
    else: p.line([(x+10*z,y+150*z),(x-10*z,y+240*z)],13*z,col=INK_); [flat(p,[(x+a*z,y+b*z),(x+(a+34)*z,y+(b-20)*z),(x+(a+60)*z,y+(b+8)*z),(x+(a+24)*z,y+(b+26)*z)],NEO) for a,b in ((-120,170),(-60,250),(60,230),(110,150),(20,310),(-30,90))]
def ship(p,x,y,z):
    flat(p,[(x-150*z,y+40*z),(x+160*z,y+30*z),(x+110*z,y+120*z),(x-110*z,y+120*z)],INK_,False); p.line([(x,y+40*z),(x,y-190*z)],11*z,col=INK_); [flat(p,[(x+a*z,y-170*z),(x+(a+s*110)*z,y-60*z),(x+a*z,y+10*z)],c_) for a,s,c_ in ((8,1,'#c8d0e8'),(-8,-1,'#a8b4d8'))]; p.line([(x-200*z,y+130*z),(x-100*z,y+110*z),(x,y+134*z),(x+100*z,y+110*z),(x+200*z,y+130*z)],9*z,col=INK2)
def tatoos(p,x,y,z): rose(p,x-40*z,y,.5*z); ship(p,x+30*z,y+190*z,.34*z)
def head(p,x,y,z,look=(3,2),mouth='worry',brow=1,eye=26,skin=SK):
    """narrator: hair in a top knot, stubble, broken eyebrow, ring in the ear"""
    p.oval(x+6*z,y-196*z,48*z,44*z,HAIR,lw=8*z,hatch=8,rim='#9a7a9a'); p.head(x,y,z,skin,HAIR,'bald',look,mouth if mouth in('grit','shout','worry','smirk') else None,brow,eye=eye); p.shape([(x-95*z,y-10*z),(x-104*z,y-90*z),(x-60*z,y-150*z),(x+6*z,y-166*z),(x+66*z,y-150*z),(x+104*z,y-90*z),(x+95*z,y-10*z),(x+80*z,y-84*z),(x+30*z,y-116*z),(x-30*z,y-116*z),(x-80*z,y-84*z)],HAIR,lw=8*z,hatch=20,rim='#9a7a9a'); [p.line([(x+a*z,y+b*z),(x+(a+3)*z,y+(b+8)*z)],3*z,a=.6,smooth_=False) for a in range(-56,60,10) for b in (62,116,128) if abs(a)<70-(b-60)*.4]; p.line([(x+94*z+math.cos(t)*9*z,y+54*z+math.sin(t)*10*z) for t in np.linspace(0,6.2,10)],5*z,col='#e8c050')
    if mouth=='o': p.oval(x,y+94*z,19*z,22*z,'#1c0a0a',lw=6*z,shade=None)
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,arms=True,tat=None,eye=26,h=1200):
    if arms:
        for s in (-1,1): p.hand(x+s*216*z,y+760*z,1.05*z,SK,0,-s); p.arm([(x+s*146*z,y+230*z),(x+s*206*z,y+500*z),(x+s*214*z,y+770*z)],[120*z,100*z,68*z],SK,lw=9*z,shade=(22*z,6*z),hatch=6)
    p.shape([(x-46*z,y+110*z),(x+46*z,y+110*z),(x+70*z,y+186*z),(x+190*z,y+230*z),(x+170*z,y+420*z),(x-170*z,y+420*z),(x-190*z,y+230*z),(x-70*z,y+186*z)],SK,lw=9*z,shade=(24*z,8*z)); p.shape([(x-116*z,y+196*z),(x-70*z,y+190*z),(x-54*z,y+290*z),(x,y+320*z),(x+54*z,y+290*z),(x+70*z,y+190*z),(x+116*z,y+196*z),(x+140*z,y+340*z),(x+150*z,y+h*z),(x-150*z,y+h*z),(x-140*z,y+340*z)],TANK,lw=9*z,shade=(40*z,8*z),hatch=26,rim='#fff6a0')
    if tat: tat()
    head(p,x,y,z,look,mouth,brow,eye)
def skin(seed,draw,mv=(1,1.12,0,0,0,0),punch=None,wy=1480,limb='arm',col=SK,grade=1):
    A,p=bg(seed,VIO,.7); [p.line([(x,-260),(x,2200)],24,a=.18,smooth_=False,taper=False) for x in range(-240,1340,120)]; shadow(A.c,.5); M=Layer(1); q=Pen(M.c,seed+1)
    if limb=='arm': q.shape([(130,-260),(950,-260),(980,500),(930,1200),(820,2200),(280,2200),(170,1200),(100,500)],col,lw=17,shade=(80,10),hatch=26)
    if limb=='back': q.shape([(330,-260),(750,-260),(780,40),(1340,260),(1340,2200),(-260,2200),(-260,260),(300,40)],col,lw=17,shade=(60,10),hatch=30); q.line([(540,80),(544,700),(538,1500)],9,a=.5); [q.line([(540+s*180,420),(540+s*330,520),(540+s*280,760)],9,a=.45) for s in (-1,1)]
    draw(q); return Shot([A,M],mv,focus=(540,800),seed=seed,punch=punch,word_y=wy,grade=grade)
def S_arm(): return Swap(skin(1,lambda q:wolf(q,530,800,.78,1),(1,1.08,0,0,0,0)),skin(1,lambda q:wolf(q,540,770,.86,-1,look=4),(1.08,1.26,0,0,0,0)))
def shop(seed):
    A,p=bg(seed,VIO); [p.box(x,y,150,190,'#ece2c8',lw=9,hatch=3) for x,y in ((40,250),(230,220),(40,490),(230,460),(840,560))]; rose(p,115,300,.4); ship(p,305,330,.36); wolf(p,110,590,.16); [p.line([(280,520),(340,600)],8,col=INK_),p.line([(340,520),(280,600)],8,col=INK_)]; glow(A.c,760,300,460,NEO,.55); [p.line(P,17,col=c_,taper=False) for P,c_ in (([(560,200),(960,200),(960,420),(560,420),(560,200)],NEO),([(560,200),(960,200),(960,420),(560,420),(560,200)],'#ffd0e4'))][:1]; plain(A.c,'TATTOO',760,345,100,'#ffd8ea'); p.box(-260,1230,1700,1000,'#2a2248',lw=12,hatch=24); shadow(A.c,.35); return A
def S_old():
    A=shop(4); M=Layer(1); q=Pen(M.c,5); x,y,z=560,730,1.45; me(q,x,y,z,(-6,8),'smirk',0,arms=False); q.arm([(760,1090),(860,1290),(640,1400)],[170,150,110],SK,lw=12); q.arm([(350,1090),(250,1330),(560,1400)],[190,170,120],SK,lw=13,shade=(20,16)); wolf(q,350,1330,.32); q.hand(600,1410,1.6,SK,-1.4,1); return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,860),seed=6,word_y=1580)
def S_shoulder():
    A,p=bg(7,'#3f6a78'); [p.line([(-260,y),(1340,y)],5,a=.4,smooth_=False) for y in range(-240,2100,110)]; [p.line([(x,-260),(x,2100)],5,a=.4,smooth_=False) for x in range(-240,1340,110)]; shadow(A.c,.45); M=Layer(1); q=Pen(M.c,8); q.shape([(-260,2200),(-260,1000),(60,820),(330,900),(420,1300),(400,2200)],TANK,lw=14,hatch=20) if False else None; q.shape([(300,560),(560,600),(800,700),(980,900),(1060,1200),(1080,2200),(160,2200),(140,900)],SK,lw=16,shade=(50,20),hatch=20); q.shape([(-260,1000),(200,640),(330,620),(420,1000),(420,2200),(-260,2200)],TANK,lw=14,hatch=30,rim='#fff6a0'); wolf(q,740,1050,.62,1); head(q,330,420,1.5,(14,12),'worry',1.4,28); return Shot([A,M],(1,1.14,0,0,0,0),focus=(600,820),seed=9,word_y=1500)
def S_rose(): return Swap(skin(10,lambda q:(rose(q,540,640,1.5),wolf(q,330,1330,.42,1)),(1,1.07,0,0,0,0),wy=1630),skin(10,lambda q:(rose(q,540,700,1.5,True),wolf(q,520,540,.78,1,eat=True)),(1.04,1.2,0,0,0,0),wy=1440))
def S_ship(): return skin(12,lambda q:(ship(q,690,760,1.15),wolf(q,360,900,.74,1,eat=True),[flat(q,[(620+a,760+b),(660+a,750+b),(650+a,790+b)],INK2,False) for a,b in ((60,190),(120,220),(-20,230),(180,170))]),(1.02,1.22,-20,20,0,0))
def S_doctor():
    A,p=bg(13,'#5a8a8a'); p.box(90,170,330,440,'#ece6d2',lw=12); [p.line([(130,250+k*50),(130+(k*67)%200+60,250+k*50)],9,a=.7) for k in range(6)]; p.box(-260,1150,1700,1000,'#3a5a62',lw=12,hatch=20); shadow(A.c,.4); M=Layer(1); q=Pen(M.c,14); x,y,z=560,760,1.45; q.coat(x,y+138*z,z,'#eef2ee',shirt='#8ab0c8',tie=NEO,arms=False,hands=None,neck='#6a4432',rim='#ffffff'); q.head(x,y,z,'#8a5c44','#d8d8d8','long',(-6,3),None,-.3,age=1,eye=22); q.shape([(x-96*z,y-30*z),(x-90*z,y-130*z),(x,y-170*z),(x+90*z,y-130*z),(x+96*z,y-30*z),(x+40*z,y-100*z),(x-50*z,y-90*z)],'#d8d8d8',lw=8*z,hatch=14); q.line([(x-26*z,y+90*z),(x,y+96*z),(x+28*z,y+88*z)],7*z); [q.line([(x+i*33*z+math.cos(t)*31*z,y+math.sin(t)*30*z) for t in np.linspace(0,6.2,14)],6*z,col='#1a1a24',taper=False) for i in (-1,1)]
    q.arm([(780,1100),(930,1260),(860,980)],[140,120,90],'#eef2ee',lw=11); q.hand(860,990,1.5,'#8a5c44',math.pi+.3,1); q.line([(500,960),(470,1150),(560,1300),(660,1150),(620,960)],14,col='#22242c',taper=False); q.oval(560,1310,38,38,'#aab0c0',lw=10); return Shot([A,M],(1,1.12,0,0,0,0),focus=(560,800),seed=15,word_y=1450)
def artist(q,x,y,z,look,brow,mouth,pale=False):
    sk='#e8dcd4' if pale else '#d09a7c'; q.coat(x,y+138*z,z,'#22202e',lapel=False,arms=False,hands=None,neck=sk,w=1.15,rim=NEO); q.shape([(x-60*z,y+300*z),(x+60*z,y+300*z),(x+50*z,y+380*z),(x,y+430*z),(x-50*z,y+380*z)],'#ece6d2',lw=7*z); [q.oval(x+s*22*z,y+340*z,12*z,14*z,'#050505',lw=2,shade=None) for s in (-1,1)]
    q.head(x,y,z,sk,'#7a7a84','bald',look,mouth if mouth in('worry','grit','shout') else None,brow,age=2,eye=30 if pale else 23); q.shape([(x-70*z,y+76*z),(x,y+60*z),(x+70*z,y+76*z),(x+50*z,y+170*z),(x+20*z,y+330*z),(x-20*z,y+330*z),(x-50*z,y+170*z)],'#a8a8b4',lw=8*z,hatch=26,rim='#ffffff'); q.oval(x,y+100*z,22*z,(20 if pale else 9)*z,'#1c0a0a',lw=6*z,shade=None); q.shape([(x-108*z,y-66*z),(x-90*z,y-140*z),(x,y-176*z),(x+90*z,y-140*z),(x+108*z,y-66*z),(x,y-90*z)],NEO,lw=9*z,hatch=14); [q.line([(x+s*70*z,y-20*z),(x+s*78*z,y+10*z)],5*z,col=INK_) for s in (-1,1)]
def S_shop():
    A=shop(16); M=Layer(1); q=Pen(M.c,17); artist(q,480,760,1.4,(6,2),-.2,'x'); q.arm([(680,1120),(850,1240),(880,1010)],[140,120,90],'#22202e',lw=11,rim=NEO); at(q,890,900,.3,1,lambda:(q.box(-26,-120,52,200,'#aab0c0',lw=11,rim='#ffffff'),q.oval(0,-140,50,34,'#aab0c0',lw=11),q.line([(0,80),(0,160)],9,col='#d4dce4'))); q.hand(880,1020,1.5,'#d09a7c',math.pi,1); return Shot([A,M],(1,1.12,14,-14,0,0),focus=(500,820),seed=18,word_y=1500)
def S_pale():
    A=shop(19); M=Layer(1); q=Pen(M.c,20,lw=8); glow(M.c,900,300,900,NEO,.25); artist(q,540,780,1.8,(0,0),1.5,'x',True); return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,780),seed=21,punch=(1.6,540,800,1500),word_y=1560)
def cagebars(q,x,y,w,h,n=7,lw=20,col=INK_): [q.line([(x-w/2+w*k/(n-1),y+h/2),(x-w/2+w*k/(n-1),y-h*.25),(x+(-w/2+w*k/(n-1))*.25,y-h*.62)],lw,col=col,taper=False) for k in range(n)]; [q.box(x-w/2-14,yy,w+28,lw*1.6,col,lw=6) for yy in (y+h/2-10,y-h*.25)]; q.line([(x+math.cos(t)*28,y-h*.68+math.sin(t)*30) for t in np.linspace(0,6.2,14)],lw*.8,col=col,taper=False)
def S_cage():
    A,p=bg(22,'#5a4028',.8); [p.line([(-260,y),(1340,y+10)],8) for y in range(-200,2200,190)]; shadow(A.c,.5); M=Layer(1); q=Pen(M.c,23); glow(M.c,300,300,900,LIT,.4); at(q,540,790,-.05,1,lambda:(q.box(-420,-600,840,1190,'#ecdfc0',lw=15,shade=(20,20),hatch=10),wolf(q,-10,130,.74),cagebars(q,0,60,700,640),plain(M.c,'NO. 13',0,500,96,INK_),plain(M.c,'KEEP CLOSED',0,-500,72,'#a02a4a'))); return Shot([A,M],(1,1.2,0,0,0,0),focus=(540,820),seed=24,word_y=1560,grade=.8)
def bath(seed): A,p=bg(seed,'#3f6a78'); [p.line([(-260,y),(1340,y)],5,a=.4,smooth_=False) for y in range(-240,2100,110)]; [p.line([(x,-260),(x,2100)],5,a=.4,smooth_=False) for x in range(-240,1340,110)]; shadow(A.c,.45); return A
def mirr(seed,z,y,look,mouth,mv,punch=None):
    A=bath(seed); M=Layer(1); q=Pen(M.c,seed+1); q.box(120,110,840,1230,'#aab6c4',lw=17,rim='#ffffff',shade=(20,20)); q.box(170,160,740,1130,'#7aa8b8',lw=12,shade=None,inner=lambda c:(glow(c,540,300,700,LIT,.35),me(q,540,y,z,look,mouth,1.4,eye=28,arms=False),[q.arm([(540+s*190*z,y+260*z),(540+s*250*z,y+480*z),(540+s*236*z,y+760*z)],[130*z,110*z,80*z],SK,lw=10) for s in (-1,1)])); q.line([(210,560),(280,300)],24,col='#ffffff',a=.5); return Shot([A,M],mv,focus=(540,760),seed=seed,punch=punch,word_y=1480)
def S_mirror(): return mirr(25,1.15,640,(0,0),'worry',(1,1.12,0,0,0,0))
def S_clean():
    a=mirr(27,1.4,600,(0,12),'worry',(1.02,1.08,0,0,0,0)); return Swap(a,skin(29,lambda q:[q.line([(480+k*40,700+k*30),(560+k*36,740+k*22)],5,col='#8a4a3a',a=.6) for k in range(0)] or q.shape([(230,780),(330,640),(470,610),(640,660),(820,620),(850,760),(720,900),(560,960),(380,930)],'#e8b494',lw=.1,outline=False,shade=None),(1.0,1.18,0,0,0,0),grade=.82))
def hall(seed): A,p=bg(seed,'#40386a'); [p.line([(x,-260),(x,1250)],26,a=.2,smooth_=False,taper=False) for x in range(-240,1340,120)]; p.box(-260,1250,1700,1000,'#5a3a34',lw=12,hatch=30); shadow(A.c,.45); return A
def S_door():
    A=hall(31); M=Layer(1); q=Pen(M.c,32); q.box(210,160,660,1120,'#6a4634',lw=17); q.box(260,210,560,1070,'#8a5a3e',lw=13,shade=(28,0),hatch=24,rim='#e0a878'); [q.box(x,y,200,h,'#7a4e36',lw=10,shade=(10,10)) for x in (310,560) for y,h in ((280,330),(840,360))]; q.oval(760,740,34,34,'#e0b84a',lw=11); glow(M.c,540,1280,300,LIT,.3); [q.line([(400+k*56,560+k*8),(380+k*60,760),(410+k*56,980-k*14)],22,col=INK_) for k in range(4)]; return Shot([A,M],(1,1.24,0,0,0,0),focus=(500,760),seed=33,word_y=1500,sway=11)
def bigwolf(q,x,y,z): glow(q.c,x,y,700*z,INK2,.5); wolf(q,x,y,z,1,True); [q.shape([(X-12,Y),(X+12,Y),(X+7,Y+60),(X+12,Y+100),(X,Y+116),(X-12,Y+100),(X-7,Y+60)],INK_,lw=6,shade=None) for X,Y in ((x-200*z,y+90*z),(x-40*z,y+76*z),(x+100*z,y+80*z),(x+300*z,y-70*z))]
def S_wolf():
    A=hall(34); M=Layer(1); q=Pen(M.c,35); q.box(560,120,480,1140,'#0a0912',lw=17,shade=None); glow(M.c,540,1280,500,INK2,.4); bigwolf(q,470,1000,1.35); F=Layer(1.25); f=Pen(F.c,36); f.shape([(-260,2200),(-200,1560),(60,1470),(280,1560),(330,2200)],TANK,lw=13,hatch=20); f.shape([(-10,1500),(-30,1400),(40,1340),(130,1400),(120,1500)],SK,lw=11); f.oval(48,1310,84,108,HAIR,lw=12,hatch=20); return Shot([A,M,F],(1,1.12,40,-40,0,0),focus=(540,900),seed=37,word_y=1640,sway=9)
def fireplace(q): q.box(560,560,560,760,'#8a4a42',lw=15,hatch=20); [q.line([(560,y),(1120,y)],7) for y in range(640,1300,80)]; q.box(640,800,400,520,'#140a10',lw=13,shade=None); [q.shape([(840+a-w,1300),(840+a-w*.7,1160),(840+a,h),(840+a+w*.8,1170),(840+a+w,1300)],c_,lw=9,shade=None) for a,w,h,c_ in ((-90,70,1040,'#e0602a'),(80,76,1000,'#e0602a'),(0,90,930,FIRE),(0,46,1090,'#ffe08a'))]; glow(q.c,840,1140,700,FIRE,.5); q.box(520,500,640,70,'#6a4634',lw=13)
def lying(q,x,y,z,mark=None):
    glow(q.c,x,y,560*z,INK2,.4); o=dict(lw=14*z,rim=INK2,shade=(8*z,26*z),sa=.5); q.shape([(x-330*z,y+40*z),(x-440*z,y+120*z),(x-420*z,y+190*z),(x-300*z,y+170*z),(x-160*z,y+150*z)],INK_,**o); q.shape([(x-340*z,y+130*z),(x-320*z,y-20*z),(x-200*z,y-110*z),(x,y-120*z),(x+160*z,y-150*z),(x+230*z,y-40*z),(x+240*z,y+160*z),(x-60*z,y+190*z)],INK_,hatch=20,**o); q.shape([(x+60*z,y+110*z),(x+340*z,y+130*z),(x+400*z,y+180*z),(x+60*z,y+196*z)],INK_,**o)
    q.shape([(x+110*z,y-120*z),(x+150*z,y-250*z),(x+176*z,y-340*z),(x+224*z,y-256*z),(x+260*z,y-320*z),(x+276*z,y-226*z),(x+330*z,y-180*z),(x+430*z,y-130*z),(x+430*z,y-96*z),(x+330*z,y-70*z),(x+230*z,y-10*z),(x+150*z,y-20*z)],INK_,smooth_=False,**o); q.oval(x+290*z,y-176*z,18*z,15*z,'#ffe27a',lw=6*z,shade=None); q.oval(x+286*z,y-175*z,5*z,8*z,'#050505',lw=1,shade=None); q.oval(x+426*z,y-116*z,15*z,12*z,'#07070f',lw=3,shade=None); [q.line([(x+a*z,y+b*z),(x+(a+20)*z,y+(b+30)*z),(x+(a+4)*z,y+(b+60)*z)],8*z,col=INK2) for a,b in ((-260,-20),(-200,-60),(-120,-70),(-160,30),(-40,60),(60,40),(140,-100),(190,-40))]
    if mark: mark()
def mini(q,x,y,z,col='#aab8f0',cage=True):
    [q.line(P,7*z,col=col,taper=False) for P in ([(x-20*z,y+90*z),(x-6*z,y+30*z),(x-6*z,y-30*z)],[(x+20*z,y+90*z),(x+6*z,y+30*z)],[(x-34*z,y+20*z),(x,y-20*z),(x+34*z,y+20*z)])]; q.oval(x,y-54*z,20*z,24*z,col,lw=.1,outline=False,shade=None); q.oval(x,y-82*z,9*z,8*z,col,lw=.1,outline=False,shade=None)
    if cage: [q.line([(x+a*z,y+104*z),(x+a*z,y-70*z),(x+a*.3*z,y-126*z)],6*z,col=col,taper=False) for a in (-66,-40,-14,14,40,66)]; [q.line([(x-70*z,y+b*z),(x+70*z,y+b*z)],8*z,col=col,taper=False) for b in (104,-70)]
def S_walk():
    A=hall(38); M=Layer(1); q=Pen(M.c,39); fireplace(q); lying(q,480,1420,1.05); return Shot([A,M],(1,1.12,20,-20,0,0),focus=(560,1160),seed=40,word_y=1040)
def S_see():
    A=hall(41); M=Layer(1); q=Pen(M.c,42); fireplace(q); lying(q,440,1240,1.5,lambda:mini(q,480,1180,.9)); return Shot([A,M],(1,1.1,0,0,0,0),focus=(500,1160),seed=43,punch=(2.0,480,1190,1500),word_y=1640)
def S_end():
    def fur(seed,big):
        A,p=bg(seed,INK_,.9); [p.line([(X,Y),(X+30,Y+50),(X+10,Y+110)],12,col=INK2,a=.8) for X in range(-240,1340,84) for Y in range(-240+(X//84%2)*60,2100,130)]; shadow(A.c,.55); M=Layer(1); q=Pen(M.c,seed+1)
        if big:
            glow(M.c,540,800,700,'#8a9af0',.35); q.shape([(330,1250),(750,1250),(790,1420),(290,1420)],'#26357a',lw=10,shade=None); me(q,540,760,1.35,(0,0),'shout',1.6,arms=False,eye=30,h=420); [(q.arm([(540+s*250,1080),(540+s*330,1200),(540+s*240,960)],[120,100,76],SK,lw=11)) for s in (-1,1)]; cagebars(q,540,860,820,1080,7,30,'#c8d2ff'); [[q.arm([(540+s*230+k*4,900+k*34),(540+s*276,896+k*34),(540+s*290,920+k*34)],[34,36,30],SK,lw=8) for k in range(4)] for s in (-1,1)]
        else: mini(q,540,800,3.4)
        return A,M
    return Swap(Shot(fur(44,0),(1,1.08,0,0,0,0),focus=(540,800),seed=44,word_y=1430),Shot(fur(46,1),(1.0,1.24,0,0,0,0),focus=(540,800),seed=45,sway=10,word_y=1560))
if __name__=='__main__': main(globals(),dict(arm=.88,old=.95,shoulder=.82,rose=.82,ship=.82,doctor=.76,pale=.86,mirror=.86,clean=.88,wolf=1.25,walk=1.12,see=1.15,end=.95))
