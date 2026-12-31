from inkx import *
YEL='#e8b828'; SEA='#1f5a66'; DEEP='#0c2230'; COR='#d8583f'; COR2='#f08a6a'; WD='#7a5238'; SK='#cf9a78'; GRY='#8d9aa4'; LIT='#ffe2a0'; GLOWP='#9ae0ff'; MEAT='#a83a4a'
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,eye=26,wet=False,skin=SK,**k):
    """fisherman: yellow raincoat and sou'wester, short white beard, broken nose"""
    if body: p.coat(x,y+138*z,z,YEL,lapel=False,hands=k.pop('hands',skin),neck=skin,rim='#fff6b0',**k); p.line([(x,y+190*z),(x+3*z,y+900*z)],9*z); [(p.box(x-34*z,y+(300+j*130)*z,68*z,22*z,'#c08a1e',lw=5*z)) for j in range(4)]; p.shape([(x-92*z,y+146*z),(x,y+180*z),(x+92*z,y+146*z),(x+100*z,y+206*z),(x,y+240*z),(x-100*z,y+206*z)],'#c08a1e',lw=8*z,hatch=8)
    p.head(x,y,z,skin,'#d8d4c4','bald',look,None,brow,age=1,eye=eye); p.shape([(x-90*z,y+10*z),(x-66*z,y+62*z),(x-30*z,y+66*z),(x,y+58*z),(x+30*z,y+66*z),(x+66*z,y+62*z),(x+90*z,y+10*z),(x+86*z,y+84*z),(x+46*z,y+150*z),(x,y+168*z),(x-46*z,y+150*z),(x-86*z,y+84*z)],'#d8d4c4',lw=8*z,hatch=26,shade=(12*z,8*z)); p.line([(x-6*z,y+16*z),(x+14*z,y+22*z)],5*z)
    if mouth=='worry': p.line([(x-24*z,y+104*z),(x,y+95*z),(x+24*z,y+104*z)],7*z)
    elif mouth=='o': p.oval(x,y+100*z,20*z,22*z,'#1c0a0a',lw=6*z,shade=None)
    elif mouth=='grin': p.teeth(x,y+92*z,130*z,30*z,z,n=11,curve=26*z)
    elif mouth=='shout': p.teeth(x,y+100*z,80*z,60*z,z,open_=1)
    p.shape([(x-180*z,y-30*z),(x-120*z,y-84*z),(x-96*z,y-160*z),(x-40*z,y-206*z),(x+40*z,y-206*z),(x+96*z,y-160*z),(x+120*z,y-84*z),(x+180*z,y-30*z),(x+90*z,y-62*z),(x,y-70*z),(x-90*z,y-62*z)],YEL if not wet else '#b8982a',lw=9*z,hatch=20,rim='#fff6b0',shade=(24*z,10*z)); p.line([(x-104*z,y-96*z),(x,y-112*z),(x+104*z,y-96*z)],7*z)
    if wet: [p.shape([(x+a*z,y+b*z),(x+(a+9)*z,y+(b+30)*z),(x+a*z,y+(b+44)*z),(x+(a-9)*z,y+(b+30)*z)],GLOWP,lw=4*z,shade=None) for a,b in ((-150,-10),(-70,130),(20,160),(150,0),(74,40))]
def sea(seed,hor=760,moon=(820,210),storm=True):
    L=Layer(.6); p=Pen(L.c,seed); c=L.c; p.sky('#121c34','#5a7a8a',hor=hor,clouds=9,tint='#34485e',stars=18); moon and (glow(c,*moon,300,'#f0f0d8',.4),p.oval(*moon,66,66,'#e8e8cc',lw=8,shade=(18,8)))
    for j in range(9):
        y=hor+j*j*15+j*36; h=16+j*9; P=[(-260,y+h)]+[(x,y+(0 if i%2 else h)) for i,x in enumerate(np.arange(-230+(j%2)*60,1360,90+j*16))]+[(1340,2200),(-260,2200)]; p.shape(P,('#2f7480','#286a78','#1f5a66','#1a4c5a')[min(3,j//2)],lw=8+j*.6,shade=None); [p.line([(x,y+h*.4),(x+40,y+h*.1),(x+80,y+h*.5)],5,col='#cfe8ea',a=.5) for x in p.r.uniform(-200,1200,4)]
    return L
def deck(q,y=1240): q.box(-260,y,1700,2700,WD,lw=14,shade=(0,24)); [q.line([(-260,yy),(1340,yy+6)],8) for yy in range(y+110,2200,120)]; [q.line([(x,y+110*k),(x,y+110*(k+1))],7) for k,x in ((1,300),(2,760),(0,900),(3,420))]
def rail(q,y,ropes=True): q.box(-260,y,1700,70,'#9a6a48',lw=13,hatch=20,rim='#e0b088'); [q.box(x,y+70,44,260,'#7a5238',lw=11,hatch=6) for x in (60,500,960)]
def fish(q,x,y,z,cut=0,ang=0,ringing=False,glowb=False):
    def f():
        q.shape([(330,-10),(470,-150),(500,-130),(440,0),(500,140),(470,160),(330,30)],COR,lw=13,hatch=16,rim=COR2); q.shape([(-80,-150),(40,-250),(190,-230),(210,-130)],COR,lw=12,hatch=16); q.shape([(-440,10),(-330,-120),(-120,-180),(120,-160),(300,-60),(360,0),(300,70),(120,170),(-120,190),(-330,130)],COR,lw=15,shade=(10,34),hatch=20,rim='#ffd0b8',inner=lambda c:[q.line([(X+math.sin(j)*4,Y-24),(X+22,Y),(X,Y+24)],6,col='#8a2a20') for j,X in enumerate(range(-160,300,54)) for Y in (range(-130,150,56) if j%2 else range(-102,130,56))])
        q.shape([(-300,100),(-120,130),(120,120),(280,50),(120,170),(-120,190),(-300,140)],'#f4d8b8',lw=8,shade=None) if not cut else None; q.oval(-300,-34,44,44,'#f6f3e6',lw=11,shade=(6,6)); q.oval(-300,-34,16,16,'#050505',lw=2,shade=None); q.line([(-210,-120),(-180,0),(-210,120)],12); q.shape([(-446,0),(-400,20),(-340,30),(-400,56),(-440,36)],'#3a0c14',lw=9,shade=None); q.shape([(-120,20),(-30,-10),(0,60),(-60,100)],COR2,lw=9,hatch=8)
        if cut: q.shape([(-160,70),(0,10),(180,20),(270,60),(180,130),(0,170),(-140,150)],MEAT,lw=13,shade=(-10,-14),hatch=16); [q.line([(X,30),(X+12,130)],9,col='#f4d8c8') for X in (-90,210)]; at(q,50,86,-.12,1,lambda:phone(q,0,0,.36,True))
        if glowb: glow(q.c,40,30,230,GLOWP,.75)
    at(q,x,y,ang,z,f)
    if ringing: [q.line([(x+s*(360+k*46)*z+20*math.cos(t)*1,y-(250+k*26)*z+t*44*z) for t in np.linspace(-1,1,5)],11,col='#fff6c8') for s in (-1,1) for k in range(3)]
def phone(q,x,y,z,lit=True,name=None,crack=True):
    if lit: glow(q.c,x,y,560*z,GLOWP,.5)
    q.box(x-200*z,y-380*z,400*z,760*z,'#23242c',lw=15*z,rim='#8a90a8'); q.box(x-168*z,y-320*z,336*z,630*z,'#2a6a9a' if lit else '#14161e',lw=8*z,shade=None)
    if lit: q.oval(x,y-150*z,76*z,76*z,YEL,lw=8*z); q.oval(x-84*z,y+210*z,48*z,48*z,'#d84a4a',lw=8*z); q.oval(x+84*z,y+210*z,48*z,48*z,'#4ab86a',lw=8*z)
    if name: plain(q.c,name,x,y+10*z,104*z); plain(q.c,'IS CALLING',x,y+80*z,46*z,GLOWP)
    if crack: [q.line(P,7*z,col='#e8f4fa') for P in ([(x+170*z,y-300*z),(x+60*z,y-180*z),(x+30*z,y-60*z),(x-60*z,y+20*z)],[(x+60*z,y-180*z),(x-40*z,y-220*z)],[(x+30*z,y-60*z),(x+130*z,y+20*z)])]
def arm(q,P,w=(240,200,140)): q.arm(P,list(w),YEL,lw=13,hatch=12,rim='#fff6b0')
def S_ring(): A=sea(1); M=Layer(1); q=Pen(M.c,2); q.line([(560,-260),(540,300),(530,560)],7,col='#e8e8dc',taper=False); at(q,0,0,0,1,lambda:fish(q,540,880,1.0,ang=-.35,ringing=True,glowb=True)); F=Layer(1.3); f=Pen(F.c,3); rail(f,1560); return Shot([A,M,F],(1,1.14,16,-16,0,0),focus=(540,880),seed=1,punch=(1.45,540,880,1430),word_y=1440,sway=12)
def S_knife():
    def b(seed,c_): A=Layer(.9); q=Pen(A.c,seed); deck(q,-260); shadow(A.c,.5); M=Layer(1); q=Pen(M.c,seed+1); fish(q,540,800,1.05,cut=c_); return A,M,q
    A,M,q=b(4,0); q.shape([(560,860),(640,900),(560,1010),(420,960)],'#d4dce4',lw=11,smooth_=False,rim='#ffffff'); at(q,640,960,.5,1,lambda:q.box(-20,-40,220,80,WD,lw=11)); arm(q,[(1300,1700),(1080,1360),(840,1070)]); q.hand(840,1070,2.0,SK,2.0,1); a=Shot([A,M],(1,1.08,0,0,0,0),focus=(540,820),seed=5,word_y=1440); A,M,q=b(4,1); return Swap(a,Shot([A,M],(1.2,1.5,0,0,0,0),focus=(590,880),seed=6,word_y=1440))
def S_crack(): A=Layer(.9); q=Pen(A.c,7); deck(q,-260); shadow(A.c,.55); M=Layer(1); q=Pen(M.c,8); phone(q,540,740,1.25); [q.shape([(x,y),(x+16,y+40),(x,y+58),(x-16,y+40)],MEAT,lw=6,shade=None) for x,y in ((330,1200),(560,1240),(740,1190))]; arm(q,[(1300,1800),(1060,1520),(860,1240)]); q.hand(850,1230,2.4,SK,math.pi-.7,1); return Shot([A,M],(1,1.14,0,0,0,0),focus=(560,640),seed=9,word_y=1530)
def S_pocket():
    A=sea(10); M=Layer(1); q=Pen(M.c,11); me(q,540,720,1.6,(0,14),'worry',1.4,arms=False,hands=None,eye=28); q.box(610,1230,250,260,'#c08a1e',lw=13,hatch=10); at(q,735,1210,.08,1,lambda:phone(q,0,0,.36,False)); q.box(610,1290,250,200,'#c08a1e',lw=13,hatch=10); return Shot([A,M],(1,1.08,0,0,0,0),focus=(540,820),seed=12,punch=(1.7,680,1190,1500),word_y=1080)
def S_name(): A,p=bg(13,DEEP); shadow(A.c,.5); M=Layer(1); q=Pen(M.c,14); phone(q,540,760,1.5,True,'ME'); return Shot([A,M],(1,1.2,0,0,0,0),focus=(540,740),seed=15,word_y=1480,sway=14)
def onphone(seed,z,look,mouth,mv,punch=None,wy=1470):
    A=sea(seed,860); M=Layer(1); q=Pen(M.c,seed+1); glow(M.c,760,860,500,GLOWP,.35); me(q,480,780,z,look,mouth,1.5,arms=False,hands=None,eye=28); at(q,480+150*z,820,.14,1,lambda:q.box(-50,-150,100,290,'#23242c',lw=12,rim='#8a90a8')); arm(q,[(860,1700),(960,1340),(480+165*z,980)],(200,170,130)); q.hand(480+160*z,970,1.8,SK,math.pi-.1,1); return Shot([A,M],mv,focus=(480,800),seed=seed,punch=punch,word_y=wy)
def S_answer(): return onphone(16,1.6,(8,3),'worry',(1,1.13,0,0,0,0))
def S_voice(): return onphone(18,1.8,(0,0),'o',(1,1.12,0,0,0,0),(1.7,480,800,1450))
def S_radio():
    A,p=bg(20,'#3a5060'); [p.box(-260,y,1700,120,'#46606e',lw=9,hatch=6) for y in range(-260,1200,120)]; p.oval(850,340,150,150,'#c9a24a',lw=16,shade=(14,14)); p.oval(850,340,112,112,DEEP,lw=10,shade=None); shadow(A.c,.4); M=Layer(1); q=Pen(M.c,21); q.box(120,300,520,420,'#2f3440',lw=16,hatch=20,rim='#8a9ab0'); [q.line([(170,380+k*36),(400,380+k*36)],11,col='#0c0e14') for k in range(7)]; q.oval(520,430,60,60,GRY,lw=11); q.oval(520,590,44,44,COR,lw=11); glow(M.c,520,590,150,COR,.5); plain(M.c,'HARBOR',290,690,60); q.arm([(520,700),(640,900),(560,1060),(700,1180)],[22]*4,'#14161e',lw=7); q.box(640,960,150,240,'#2f3440',lw=14,rim='#8a9ab0'); arm(q,[(1200,1900),(1020,1540),(760,1230)]); q.hand(760,1220,2.2,SK,math.pi-.5,1); [q.line([(60-k*30,420+k*0-40),(40-k*36,500),(60-k*30,580)],10,col=LIT) for k in range(2)]; return Shot([A,M],(1,1.13,-16,16,0,0),focus=(500,760),seed=22,word_y=1470)
def S_line():
    A=sea(23,640); M=Layer(1); q=Pen(M.c,24); q.arm([(-200,1500),(200,980),(560,560),(860,560)],[60,46,30,16],WD,lw=11,hatch=12,rim='#e0b088'); q.line([(860,560),(870,800),(850,1080)],9,col='#ffffff',taper=False); q.oval(850,1110,120,34,DEEP,lw=9,shade=None); [q.line([(850+s*150,1110-k*8),(850+s*(200+k*30),1060-k*20)],9,col='#cfe8ea') for s in (-1,1) for k in range(2)]; q.oval(150,1140,110,110,GRY,lw=13,shade=(14,14),rim='#ffffff'); q.oval(150,1140,44,44,'#4a5560',lw=9); F=Layer(1.25); f=Pen(F.c,25); rail(f,1500); return Shot([A,M,F],(1.02,1.14,0,0,0,0),focus=(700,900),seed=26,sway=22,word_y=1390)
GH='#9ab4b0'
def S_hand():
    A=sea(27,700); M=Layer(1); q=Pen(M.c,28); q.arm([(560,2000),(600,1500),(540,1130)],[230,200,150],'#b8982a',lw=13,hatch=14,rim='#fff6b0') ; q.box(-260,1120,1700,120,'#9a6a48',lw=15,hatch=26,rim='#e0b088'); [q.arm([(430+k*76,1100),(420+k*78,1010-abs(k-1.5)*10),(424+k*76,1130),(430+k*74,1230-abs(k-1.5)*14)],[60,66,60,44],GH,lw=12,shade=(8,10)) for k in range(4)]; q.box(-260,1240,1700,1000,WD,lw=14,hatch=60); [q.shape([(x,y),(x+16,y+40),(x,y+58),(x-16,y+40)],GLOWP,lw=6,shade=None) for x,y in ((420,1260),(560,1290),(700,1262))]; q.line([(300,-260),(480,500),(520,1080)],7,col='#e8e8dc',taper=False); return Shot([A,M],(1,1.2,0,0,0,0),focus=(540,1080),seed=29,word_y=1480,sway=13)
def S_coat():
    A=sea(30,700); M=Layer(1); q=Pen(M.c,31); x,y,z=540,860,1.3; q.coat(x,y+138*z,z,'#c8a026',lapel=False,arms=False,hands=None,neck=GH,rim='#fff6b0',hatch=60); q.shape([(x-180*z,y+60*z),(x-120*z,y-60*z),(x-70*z,y-150*z),(x,y-176*z),(x+70*z,y-150*z),(x+120*z,y-60*z),(x+180*z,y+60*z),(x+90*z,y+130*z),(x-90*z,y+130*z)],'#c8a026',lw=12,hatch=30,rim='#fff6b0',shade=(30,12)); [lock_(q,x+a*z,y+(40+abs(a)*.3)*z) for a in (-120,-40,60,130)]; q.box(-260,1420,1700,110,'#9a6a48',lw=15,hatch=20,rim='#e0b088'); [(q.arm([(x+s*190,1120),(x+s*330,1260),(x+s*300,1420)],[150,130,100],'#c8a026',lw=12,rim='#fff6b0'),[q.arm([(x+s*300-60+k*40,1410),(x+s*300-60+k*40,1470),(x+s*300-60+k*40,1510)],[40,40,26],GH,lw=9) for k in range(4)]) for s in (-1,1)]; return Shot([A,M],(1,1.14,0,0,40,-10),focus=(540,960),seed=32,word_y=1640,sway=12)
def lock_(q,x,y): q.arm([(x,y),(x+20,y+110),(x-16,y+240),(x+10,y+340)],[26,34,26,8],'#2f6a52',lw=8,hatch=4)
def S_face():
    a=S_coat(); a.wy=1640; A=sea(33,900); M=Layer(1); q=Pen(M.c,34,lw=8); glow(M.c,540,1300,800,GLOWP,.35); me(q,540,820,2.2,(0,0),'grin',-.3,wet=True,skin=GH,arms=False,hands=None,eye=31); lock_(q,300,620); lock_(q,800,700); return Swap(a,Shot([A,M],(1,1.28,0,0,0,0),focus=(540,820),seed=35,sway=10,word_y=1500))
def S_take():
    A=sea(36,700); M=Layer(1); q=Pen(M.c,37); me(q,560,720,1.4,(-8,0),'grin',-.3,wet=True,skin=GH,arms=False,hands=None,eye=28); q.box(-260,1500,1700,900,WD,lw=14,hatch=30); R=(540,1240)
    [q.arm([(R[0]+math.cos(t)*190,R[1]+math.sin(t)*190),(R[0]+math.cos(t)*340,R[1]+math.sin(t)*340)],[34,44],'#9a6a48',lw=10) for t in np.linspace(.2,5.7,8)]; q.oval(*R,250,250,'#9a6a48',lw=15,hatch=20,rim='#e0b088',inner=lambda c:None) if False else [q.line([(R[0]+math.cos(t)*r,R[1]+math.sin(t)*r) for t in np.linspace(0,6.28,30)],w,col=c_,taper=False) for r,w,c_ in ((240,66,'#07090c'),(240,44,'#9a6a48'))]; q.oval(*R,60,60,'#c9a24a',lw=13)
    [(q.arm([(560+s*200,1000),(560+s*330,1160),(540+s*236,1200)],[150,130,96],'#c8a026',lw=12,rim='#fff6b0'),[q.arm([(540+s*236-40+k*28,1190),(540+s*236-40+k*28,1240),(540+s*236-40+k*28,1280)],[34,34,24],GH,lw=8) for k in range(4)]) for s in (-1,1)]; return Shot([A,M],(1,1.13,20,-20,0,0),focus=(550,860),seed=38,sway=14,word_y=1600)
def under(seed,z,y,deep=False,mv=(1,1.1,0,0,0,0)):
    A,p=bg(seed,SEA); vgrad(A.c,-B,-B,LW,LH,[(0,'#3f98a0' if not deep else '#1f5a66',1),(.5,'#1f5a66' if not deep else DEEP,1),(1,'#060f18',1)]); [(A.c.move_to(300+k*160,-260),A.c.line_to(420+k*160,-260),A.c.line_to(200+k*260,1700),A.c.line_to(-20+k*260,1700),fill(A.c,'#cfe8ea',.08)) for k in range(4)]; M=Layer(1); q=Pen(M.c,seed+1); q.shape([(260,-100),(820,-100),(720,150),(360,150)],'#2a1c1a',lw=13,hatch=20,smooth_=False); me(q,540,y,z,(0,-14),'shout',1.6,skin='#a8b0a0',arms=False,hands=None); [(q.arm([(540+s*150*z,y+240*z),(540+s*290*z,y+120*z),(540+s*300*z,y-120*z)],[110*z,92*z,70*z],YEL,lw=11,rim='#fff6b0'),q.hand(540+s*300*z,y-110*z,1.1*z,'#a8b0a0',math.pi+s*.2,-s)) for s in (-1,1)]
    [(q.oval(540+q.r.uniform(-300,300),y-q.r.uniform(100,700),r,r,'#5ab0b8',lw=6,shade=(-3,-3),rim='#ffffff')) for r in q.r.uniform(8,34,16)]
    if deep: q.shape([(-300,2200),(-200,1500),(60,1240),(540,1160),(1020,1240),(1280,1500),(1380,2200)],'#1a0c14',lw=18,shade=None); [q.shape([(x-46,1230+abs(x-540)*.35),(x+46,1230+abs(x-540)*.35),(x,1420+abs(x-540)*.2)],'#efe6cc',lw=11,smooth_=False,shade=(8,0)) for x in range(60,1060,96)]
    return Shot([A,M],mv,focus=(540,860),seed=seed,word_y=1500)
def S_fall(): return Swap(under(39,1.1,700),under(41,.8,760,True,(1.05,1.3,0,0,0,-40)))
def belly(seed,z,y,look,mouth,mv,punch=None,wy=1470,scr=False):
    A,p=bg(seed,'#6a2434'); [p.arm([(-300,y0),(200,y0-150-k*8),(880,y0-150-k*8),(1380,y0)],[90,70,70,90],'#8a3444',lw=13,hatch=14,rim=COR2) for k,y0 in enumerate(range(-100,2300,230))]; [p.line([(x,-260),(x+40,800),(x-20,2200)],9,col='#4a1420') for x in (100,420,760,1000)]; shadow(A.c,.6); M=Layer(1); q=Pen(M.c,seed+1,lw=8); glow(M.c,540,1250,900,GLOWP,.5 if scr else .25); me(q,540,y,z,look,mouth,1.6,arms=False,hands=None,eye=29)
    if scr: at(q,540,1290,-.06,1,lambda:phone(q,0,0,.62,True,'ME')); [(arm(q,[(540+s*600,1900),(540+s*400,1560),(540+s*170,1400)],(200,170,120)),q.hand(540+s*160,1400,1.7,SK,math.pi+s*.6,-s)) for s in (-1,1)]
    return Shot([A,M],mv,focus=(540,y+60),seed=seed,punch=punch,word_y=wy)
def S_dark(): return belly(43,1.5,820,(-8,-6),'worry',(1,1.12,0,0,0,0))
def S_call(): return belly(45,1.4,640,(0,13),'worry',(1,1.08,0,0,0,0),(1.6,540,1180,1640),1680,True)
def S_end():
    a=belly(47,1.9,780,(0,0),'o',(1,1.1,0,0,0,0),wy=1480); A=sea(49,700,(200,200)); M=Layer(1); q=Pen(M.c,50); q.line([(800,-260),(790,300),(780,480)],7,col='#e8e8dc',taper=False); fish(q,640,760,1.0,ang=-.3,ringing=True,glowb=True); F=Layer(1.15); f=Pen(F.c,51); me(f,250,1200,1.25,(10,-9),'worry',.9,arms=False,hands=None); f.arm([(430,1480),(620,1420),(700,1150)],[150,130,100],YEL,lw=12,rim='#fff6b0'); f.hand(705,1140,1.5,SK,math.pi+.2,1); return Swap(a,Shot([A,M,F],(1.0,1.22,0,0,0,0),focus=(560,900),seed=52,sway=13,word_y=1560))
if __name__=='__main__': main(globals(),dict(name=.85))
