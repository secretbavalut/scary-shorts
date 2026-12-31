from inkx import *
CHK='#2f8a9a'; CRM='#e8dcc0'; RED='#c23a3a'; BLU='#2f4f9a'; HAIR='#2a1a16'; HR='#8a5a3a'; CHR='#a8b2bc'; WAL='#4a8a92'; NAV='#161c30'; SK='#ecc09a'; LIT='#ffe2a0'; LEA='#8a2f34'
def strands(p,P,n=30,w=7,cols=('#1a100e','#4a2e22','#6a4430')):
    """hair lines inside polygon direction list P: list of (x0,y0,x1,y1,sway)"""
    for x0,y0,x1,y1,s in P: p.line([(x0,y0),((x0*2+x1)/3+s,(y0*2+y1)/3),((x0+x1*2)/3-s,(y0+y1*2)/3),(x1,y1)],p.r.uniform(.5,1.1)*w,col=p.r.choice(cols),a=.95)
def lock(p,pts,w,col=HAIR):
    p.arm(pts,[w*.5,w,w*.8,w*.15] if len(pts)>3 else [w*.6,w,w*.15],col,lw=max(6,w*.10),shade=(w*.1,w*.14),rim='#a07a62'); Q=p.curve(pts,False,6); d=np.gradient(Q,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6; N=np.c_[-d[:,1],d[:,0]]; k=len(Q)
    for o in (-.28,-.08,.12,.3): p.line(Q[1:-1]+N[1:-1]*w*o*np.interp(np.arange(1,k-1),[0,k*.4,k],[.5,1,.1])[:,None],max(3,w*.05),col=p.r.choice(('#6a4430','#4a2e22','#120a08')))
def pile(p,x,y,rx,ry,n=16):
    p.oval(x,y+ry*.4,rx,ry*.7,HAIR,lw=11,shade=(10,10),hatch=20)
    for i in range(n): a=p.r.uniform(0,6.283); r=p.r.uniform(.3,.95); X,Y=x+math.cos(a)*rx*r,y+math.sin(a)*ry*r*.7; s=p.r.choice((-1,1)); lock(p,[(X,Y),(X+s*rx*.18,Y-ry*.35),(X+s*rx*.42,Y-ry*.1),(X+s*rx*.5,Y+ry*.22)],rx*.12)
def pole(p,x,y,z):
    p.box(x-40*z,y,80*z,420*z,CRM,lw=11*z,inner=lambda c:[p.shape([(x-60*z,y+(k*80)*z),(x+60*z,y+(k*80-70)*z),(x+60*z,y+(k*80-34)*z),(x-60*z,y+(k*80+36)*z)],(RED,BLU)[k%2],smooth_=False,lw=.1,outline=False,shade=None) for k in range(8)]); p.box(x-50*z,y-50*z,100*z,56*z,CHR,lw=10*z,rim='#ffffff'); p.box(x-50*z,y+414*z,100*z,56*z,CHR,lw=10*z,rim='#ffffff')
def shop(seed,floor=1180,mirror=True,sg=True):
    L,p=bg(seed,WAL,.72); rect(L.c,-B,700,LW,floor-700,CRM); [p.line([(-260,y),(1340,y)],4,a=.4,smooth_=False) for y in range(700,floor,80)]; [p.line([(x,700),(x,floor)],4,a=.4,smooth_=False) for x in range(-260,1340,80)]; p.box(-260,680,1700,40,RED,lw=10)
    if mirror: p.box(120,150,420,480,'#8ac0c8',lw=18,shade=None); p.line([(170,520),(260,220)],22,col='#ffffff',a=.5); p.line([(230,560),(340,230)],10,col='#ffffff',a=.5); p.box(60,740,560,44,CHR,lw=11,rim='#ffffff'); [p.box(x,740-h,w,h,c_,lw=8,hatch=4) for x,w,h,c_ in ((110,44,110,'#c9a24a'),(180,36,150,'#7ad0a0'),(240,50,90,RED),(430,40,130,BLU))]
    if sg: pole(p,910,170,.95)
    c=L.c
    for j,(y0,y1) in enumerate(zip([floor+q*q*26 for q in range(8)],[floor+q*q*26 for q in range(1,9)])):
        f=lambda x,y:540+(x-540)*(.6+(y-floor)/700)
        for i in range(-9,11): p.path(np.array([(f(540+i*130,y0),y0),(f(540+(i+1)*130,y0),y0),(f(540+(i+1)*130,y1),y1),(f(540+i*130,y1),y1)])); fill(c,'#1e2432' if (i+j)%2 else '#b8c0c0')
    p.line([(-260,floor),(1340,floor)],11); shadow(c,.45); return L
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,eye=25,bald=False,**k):
    """barber: slick quiff, curled moustache, white coat with teal trim, comb in the pocket"""
    if body: p.coat(x,y+138*z,z,'#eef0ec',lapel=False,hands=k.pop('hands',SK),neck='#d0a080',rim='#ffffff',**k); p.arm([(x-90*z,y+176*z),(x-20*z,y+260*z),(x-30*z,y+900*z)],[16*z,16*z,16*z],CHK,lw=5*z,shade=None); [p.oval(x-60*z,y+(300+j*110)*z,9*z,9*z,CHK,lw=4*z) for j in range(5)]; p.box(x+34*z,y+300*z,90*z,100*z,'#dfe4e0',lw=6*z); p.box(x+54*z,y+262*z,46*z,70*z,'#c9742a',lw=5*z); p.shape([(x-70*z,y+146*z),(x,y+176*z),(x+70*z,y+146*z),(x+64*z,y+192*z),(x-64*z,y+192*z)],CHK,lw=7*z)
    p.head(x,y,z,SK,'#3a2018','bald',look,mouth if mouth in('grit','shout') else None,brow,eye=eye)
    if not bald: p.shape([(x-96*z,y+4*z),(x-104*z,y-80*z),(x-84*z,y-150*z),(x-20*z,y-186*z),(x+60*z,y-184*z),(x+104*z,y-140*z),(x+104*z,y-80*z),(x+94*z,y+4*z),(x+80*z,y-80*z),(x+20*z,y-118*z),(x-50*z,y-110*z),(x-80*z,y-70*z)],'#3a2018',lw=9*z,hatch=20,rim='#c08a60')
    if mouth not in('grit','shout'): [p.arm([(x,y+66*z),(x+s*40*z,y+76*z),(x+s*78*z,y+60*z),(x+s*84*z,y+34*z)],[20*z,24*z,14*z,6*z],'#3a2018',lw=6*z,shade=None) for s in (-1,1)]; p.line([(x-22*z,y+(104 if mouth=='worry' else 96)*z),(x,y+(96 if mouth=='worry' else 104)*z),(x+22*z,y+(104 if mouth=='worry' else 96)*z)],7*z)
def chairb(q,x,y,z,back=False):
    """barber's chair; y = seat"""
    q.box(x-30*z,y+100*z,60*z,260*z,CHR,lw=11*z,rim='#ffffff'); q.oval(x,y+370*z,190*z,44*z,CHR,lw=12*z,rim='#ffffff'); q.shape([(x-150*z,y+40*z),(x-160*z,y-420*z),(x-90*z,y-480*z),(x+90*z,y-480*z),(x+160*z,y-420*z),(x+150*z,y+40*z)],LEA,lw=13*z,hatch=24,rim='#ff9a90',shade=(30*z,10*z)); q.box(x-70*z,y-590*z,140*z,110*z,LEA,lw=11*z,rim='#ff9a90')
    if not back: q.box(x-190*z,y,380*z,100*z,LEA,lw=13*z,rim='#ff9a90')
    [q.box(x+s*200*z-34*z,y-120*z,68*z,60*z,CHR,lw=11*z,rim='#ffffff') for s in (-1,1)]
def hairman(q,x,y,z,mouth=0,trim=False,cape=True,look=None):
    """a sitting shape made only of hair; y = where the eyes should be"""
    if cape: q.shape([(x-80*z,y+170*z),(x-230*z,y+260*z),(x-300*z,y+800*z),(x+300*z,y+800*z),(x+230*z,y+260*z),(x+80*z,y+170*z)],'#dfe6e8',lw=12*z,hatch=24,shade=(50*z,10*z)); [q.line([(x+a*z,y+300*z),(x+a*1.4*z,y+780*z)],7*z,a=.6) for a in (-150,-60,60,150)]
    W0=110 if trim else 160; q.shape([(x-W0*z,y+60*z),(x-(W0-6)*z,y-110*z),(x-60*z,y-190*z),(x+60*z,y-190*z),(x+(W0-6)*z,y-110*z),(x+W0*z,y+60*z),(x+(W0*.8)*z,y+210*z),(x-(W0*.8)*z,y+210*z)],HAIR,lw=12*z,shade=(30*z,10*z))
    for s in (-1,1):
        for i in range(9 if not trim else 7):
            t=i/8; x0=x+s*(6+t*60)*z; lock(q,[(x0,y-185*z+t*40*z),(x+s*(20+t*W0*.95)*z,y-90*z),(x+s*(16+t*W0*1.02)*z,y+60*z),(x+s*(14+t*W0*(1.25 if not trim else .7))*z,y+((330 if not trim else 190)+(i%3)*30)*z)],46*z)
    if mouth: 
        w=90*mouth; q.shape([(x-w*z,y+80*z),(x,y+(110+20*mouth)*z),(x+w*z,y+80*z),(x+w*.6*z,y+(110+60*mouth)*z),(x,y+(124+70*mouth)*z),(x-w*.6*z,y+(110+60*mouth)*z)],'#1a0508',lw=10*z,shade=None); n=9; [q.shape([(x+(a-7)*z,y+(84+26*(1-(a/w)**2))*z),(x+(a+7)*z,y+(84+26*(1-(a/w)**2))*z),(x+a*z,y+(112+34*(1-(a/w)**2))*z)],'#f4ecd4',lw=4*z,smooth_=False,shade=None) for a in np.linspace(-w*.8,w*.8,n)]
def scissors(q,x,y,z,a,open_=.35):
    def f():
        for s in (-1,1): at(q,0,0,s*open_/2,1,lambda:(q.shape([(-12,-10),(12,-10),(4,-250),(-2,-250)],'#d4dce4',smooth_=False,lw=8,rim='#ffffff',shade=(5,0)),q.arm([(0,0),(-s*14,90),(-s*20,130)],[24,20,20],CHR,lw=8),[q.line([(-s*30+math.cos(t)*40,170+math.sin(t)*46) for t in np.linspace(0,6.2,16)],20,taper=False),q.line([(-s*30+math.cos(t)*40,170+math.sin(t)*46) for t in np.linspace(0,6.2,16)],9,col='#d4dce4',taper=False)]))
        q.oval(0,0,13,13,'#c9a24a',lw=6)
    at(q,x,y,a,z,f)
def S_floor(): A=shop(1,900); M=Layer(1); q=Pen(M.c,2); chairb(q,230,1000,.75); pile(q,600,1210,400,230,26); [lock(q,[(600+s*300,1230),(600+s*430,1330),(600+s*380,1470),(600+s*560,1560)],46) for s in (-1,1)]; return Shot([A,M],(1,1.15,14,-14,0,0),focus=(560,1000),seed=1,punch=(1.5,600,1190,1500),word_y=1640)
def S_sweep():
    A=shop(3); M=Layer(1); q=Pen(M.c,4); pile(q,760,1420,260,130,14); me(q,400,760,1.35,(8,10),'worry',.6,arms=False,hands=None); q.arm([(840,1330),(620,900),(520,560)],[34,34,34],'#c9a25a',lw=10); at(q,830,1310,-.45,1,lambda:q.shape([(-50,-20),(50,-20),(110,150),(-110,150)],'#e0b84a',lw=12,hatch=26,smooth_=False)); [(q.arm([(400+s*150,1090),(400+s*190,1230),(tx-20,ty+30)],[130,112,84],'#eef0ec',lw=11),q.hand(tx,ty,1.4,SK,a,m)) for s,tx,ty,a,m in ((-1,600,850,-1.9,1),(1,690,1040,math.pi-.6,1))]; return Shot([A,M],(1,1.13,-14,14,0,0),focus=(500,860),seed=5,word_y=1640)
def S_long():
    A,p=bg(6,'#1e2432',.85); [rect(A.c,x,y,320,320,'#b8c0c0') for j,y in enumerate(range(-260,2100,320)) for x in range(-260+(j%2)*320,1340,640)]; shadow(A.c,.55); M=Layer(1); q=Pen(M.c,7); [lock(q,[(-200,1500-k*110),(200,1200-k*120),(620,1100-k*70),(1300,700-k*110)],150) for k in range(6)]; q.arm([(1300,1900),(900,1560),(640,1180)],[260,210,150],'#eef0ec',lw=13,hatch=8); q.hand(630,1180,2.4,SK,2.4,1); [q.line([(300+k*130,560+30*math.sin(k)),(330+k*130,470),(300+k*130,390),(330+k*130,310)],10,col='#e8f0f4',a=.6) for k in range(4)]; return Shot([A,M],(1,1.12,20,-20,0,0),focus=(540,900),seed=8,punch=(1.5,540,860,1440),word_y=1500)
def S_drain():
    A=shop(9,sg=False); M=Layer(1); q=Pen(M.c,10); q.shape([(260,800),(820,800),(770,1500),(310,1500)],'#6a7280',smooth_=False,lw=14,hatch=20,rim='#c0c8d8'); [q.shape([(x-w,830),(x-w*.8,700),(x-w*.2,h),(x+w*.3,690),(x+w,830)],c_,lw=10,shade=None) for x,w,h,c_ in ((430,120,430,'#e0702a'),(640,130,380,'#e0702a'),(540,120,340,'#f0a030'),(540,60,560,'#ffe08a'))]; glow(M.c,540,640,560,'#ff9a40',.5); q.box(250,800,580,60,CHR,lw=13); a=Shot([A,M],(1,1.1,0,0,0,0),focus=(540,800),seed=11,word_y=1620)
    C,p=bg(12,CRM,.8); [p.line([(x,-260),(x,2200)],5,a=.4,smooth_=False) for x in range(-260,1340,170)]; [p.line([(-260,y),(1340,y)],5,a=.4,smooth_=False) for y in range(-260,2200,170)]; shadow(C.c,.5); D=Layer(1); q=Pen(D.c,13); q.shape([(60,900),(1020,900),(960,1250),(760,1420),(320,1420),(120,1250)],'#eef4f4',lw=16,shade=(24,24)); q.oval(540,910,480,110,'#dfe8ea',lw=15,shade=(0,16)); q.oval(540,930,90,28,'#101018',lw=9,shade=None); q.arm([(540,300),(540,480),(540,640)],[70,60,56],CHR,lw=12,rim='#ffffff'); [q.oval(540+s*170,420,64,54,CHR,lw=11,rim='#ffffff') for s in (-1,1)]; [lock(q,[(540+a*10,940),(540+a*60,700-abs(a)*20),(540+a*150,620+abs(a)*40),(540+a*(210),1130+abs(a)*60)],80) for a in (-2,-1,0.4,1,2)]; [lock(q,[(540+s*280,880),(540+s*400,1040),(540+s*380,1300),(540+s*460,1560)],70) for s in (-1,1)]; return Swap(a,Shot([C,D],(1.02,1.18,0,0,0,0),focus=(540,900),seed=14,word_y=1580))
def S_plumb():
    A=shop(15,sg=False); M=Layer(1); q=Pen(M.c,16); x,y,z=400,760,1.45; q.coat(x,y+138*z,z,'#c9742a',lapel=False,arms=False,hands=None,neck='#7a4c34',w=1.15,rim='#ffd0a0'); q.head(x,y,z,'#9a6444','#1a1216','cap',(9,3),'grit',1.2,eye=26); lock(q,[(1300,620),(900,900),(600,1130),(300,1180)],110); lock(q,[(1300,900),(980,1000),(700,1150),(420,1240)],80); [(q.arm([(x+s*150,1110),(x+s*180,1280),(x+100+s*90,1160)],[150,130,96],'#c9742a',lw=11,rim='#ffd0a0'),q.hand(x+110+s*90,1160,1.5,'#9a6444',-1.4+s*.2,1)) for s in (-1,1)]; [q.shape([(px,py),(px+13,py+34),(px,py+48),(px-13,py+34)],'#a0e0f0',lw=6,shade=None) for px,py in ((230,700),(560,650),(250,840))]; return Shot([A,M],(1,1.12,-20,20,0,0),focus=(480,860),seed=17,sway=13,word_y=1500)
def S_eye():
    A,p=bg(18,NAV,.8); shadow(A.c,.5); M=Layer(1); q=Pen(M.c,19); glow(M.c,540,760,600,LIT,.35); [lock(q,[(540+a*30,-260),(540+a*90,300),(540+a*130,900),(540+a*170,1700)],120) for a in (-3,-2,2,3,-1.3,1.3)]; [lock(q,[(540+a*24,-260),(540+a*30,200),(540+a*60,460),(540+a*36,620)],90) for a in (-1,0,1)]; q.shape([(430,640),(480,590),(540,620),(600,590),(650,640),(650,770),(610,960),(570,1010),(548,860),(530,860),(500,1010),(470,960),(430,770)],'#f4ecd4',lw=15,shade=(22,16),hatch=10,rim='#ffffff'); q.arm([(500,680),(480,740)],[20,12],'#ffffff',lw=.1,outline=False,shade=None); return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,780),seed=20,punch=(1.6,540,800,1460),word_y=1500)
def S_mirror():
    A=shop(21); M=Layer(1); q=Pen(M.c,22); [chairb(q,x,1200,.72) for x in (190,560,930)]; web=[q.line(P,4,col='#ffffff',a=.7) for P in ([(80,900),(20,1000)],[(300,860),(420,900)],[(300,980),(420,980)])]; me(q,540,1260,.001,body=False) if False else None; return Shot([A,M],(1,1.12,40,-40,0,0),focus=(540,950),seed=23,word_y=1640)
def hat(q,x,y,z,k):
    col=('#6a4a3a','#3a4a6a','#c9a24a','#7a3a4a','#4a6a4a')[k%5]
    if k%3==0: q.shape([(x-70*z,y+90*z),(x-60*z,y-20*z),(x,y-44*z),(x+60*z,y-20*z),(x+70*z,y+90*z)],col,lw=10*z,hatch=12,rim='#ffe0c0'); q.oval(x,y+96*z,130*z,26*z,col,lw=10*z,rim='#ffe0c0'); q.box(x-70*z,y+56*z,140*z,26*z,'#1a1418',lw=6*z)
    elif k%3==1: q.shape([(x-100*z,y+90*z),(x-90*z,y+10*z),(x,y-30*z),(x+90*z,y+10*z),(x+100*z,y+90*z)],col,lw=10*z,hatch=12,rim='#c0d8ff'); q.shape([(x-100*z,y+84*z),(x+20*z,y+80*z),(x+160*z,y+104*z),(x+20*z,y+116*z)],col,lw=9*z)
    else: q.shape([(x-84*z,y+100*z),(x-80*z,y+10*z),(x,y-40*z),(x+80*z,y+10*z),(x+84*z,y+100*z)],col,lw=10*z,hatch=14,rim='#fff0c0'); q.oval(x,y-52*z,28*z,28*z,CRM,lw=9*z); q.box(x-92*z,y+70*z,184*z,44*z,col,lw=9*z)
def S_hats():
    A,p=bg(24,WAL,.75); [p.line([(x,-260),(x,2200)],26,a=.16,smooth_=False,taper=False) for x in range(-240,1340,120)]; shadow(A.c,.45); M=Layer(1); q=Pen(M.c,25); glow(M.c,540,300,800,LIT,.3)
    for j,y in enumerate((470,1000)):
        q.box(-60,y-90,1200,70,'#7a4a34',lw=12,hatch=14,rim='#c99a72')
        for i in range(4 if j else 3): x=(180+i*240) if j else 260+i*280; q.arm([(x,y-60),(x,y+10),(x+30,y+20)],[18,18,18],'#c9a24a',lw=8); hat(q,x,y+20,1.0,i+j*3)
    [q.shape([(x-70,1400),(x+70,1400),(x+110,2000),(x-110,2000)],c_,lw=13,hatch=16) for x,c_ in ((200,'#4a3a4a'),(480,'#6a5a3a'),(800,'#3a5a5a'))] if False else None; return Shot([A,M],(1,1.13,-20,20,0,0),focus=(540,820),seed=26,word_y=1500)
def S_lock():
    A=shop(27,mirror=False,sg=False); q=Pen(A.c,28); q.box(260,120,560,1080,'#7a4a34',lw=16,rim='#c99a72'); q.box(320,180,440,620,NAV,lw=13,shade=None); plain(A.c,'CLOSED',540,520,100,RED); q.box(680,900,60,100,CHR,lw=10); M=Layer(1); q=Pen(M.c,29,lw=8); me(q,540,840,1.7,(0,0),'worry',1.4,arms=False,hands=None,eye=29); return Shot([A,M],(1,1.16,0,0,0,0),focus=(540,840),seed=30,word_y=1500)
def S_chair():
    A=shop(31,sg=True); M=Layer(1); q=Pen(M.c,32); glow(M.c,540,500,700,LIT,.35); q.line([(540,-260),(540,160)],9); q.shape([(430,240),(490,150),(590,150),(650,240)],CHR,smooth_=False,lw=11); [lock(q,[(540+a*30,700),(540+a*80,1000),(540+a*110,1300),(540+a*150,1660)],80) for a in (-2,-1,0,1,2)]; q.oval(540,760,130,150,HAIR,lw=12); [lock(q,[(540+a*14,600),(540+a*40,680),(540+a*46,800),(540+a*50,960)],50) for a in (-3,-2,-1,0,1,2,3)]; chairb(q,540,1300,1.15,True); return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,900),seed=33,punch=(1.5,540,860,1480),word_y=1640)
def S_slow():
    A=shop(34); M=Layer(1); q=Pen(M.c,35); chairb(q,620,1260,1.2); hairman(q,620,800,1.05); q.arm([(-160,1700),(80,1340),(330,1130)],[240,190,130],'#eef0ec',lw=13,hatch=8); q.hand(350,1120,2.0,SK,-2.2,1); q.line([(300,560),(420,500),(560,480)],16,col='#ffffff',a=.7); q.shape([(560,450),(620,480),(560,516)],'#ffffff',lw=7,shade=None,smooth_=False); return Shot([A,M],(1,1.12,-60,40,0,0),focus=(600,860),seed=36,word_y=1620)
def hm(seed,z,y,mouth=0,trim=False,mv=(1,1.12,0,0,0,0),wy=1500,punch=None):
    A=shop(seed); M=Layer(1); q=Pen(M.c,seed+1); glow(M.c,540,300,800,LIT,.3); chairb(q,540,y+420*z,1.1*z) if z<1.4 else None; hairman(q,540,y,z,mouth,trim); return Shot([A,M],mv,focus=(540,y),seed=seed,word_y=wy,punch=punch)
def S_man(): return Swap(hm(37,1.2,780,wy=1560),hm(39,2.3,760,mv=(1.02,1.2,0,0,0,0),wy=1500))
def S_voice(): return hm(41,2.0,740,.8,wy=1500)
def S_trim(): s=hm(43,1.5,760,.45,wy=1540); q=Pen(s.L[1].c,44); q.arm([(1000,1500),(930,1250),(790,760)],[130,100,60],HAIR,lw=11); lock(q,[(960,1400),(900,1100),(820,820),(720,540)],70); return s
def S_cut():
    A=shop(45,mirror=False,sg=False); M=Layer(1); q=Pen(M.c,46); me(q,620,720,1.5,(-6,12),'grit',1.5,arms=False,hands=None,eye=28); [lock(q,[(260+a*40,1060),(250+a*60,1200),(250+a*80,1400),(240+a*110,1700)],90) for a in (-3,-2,-1,0,1,2)]; q.oval(250,1130,170,150,HAIR,lw=12,hatch=30); scissors(q,470,1050,1.15,-1.1,.6); q.arm([(780,1080),(860,1300),(620,1170)],[150,130,96],'#eef0ec',lw=12); q.hand(640,1160,1.6,SK,1.6,1); [q.line([(440+s*50,860),(440+s*80,820)],9) for s in (-1,1)]; return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,900),seed=47,sway=16,word_y=1560)
def S_blood():
    def b(seed,cut):
        A,p=bg(seed,WAL,.8); shadow(A.c,.5); M=Layer(1); q=Pen(M.c,seed+1); glow(M.c,540,700,700,LIT,.3); [lock(q,[(300+k*130,-260),(280+k*140,200),(300+k*126,500),(310+k*124,760)],100) for k in range(5)]
        if not cut: [lock(q,[(310+k*124,640),(300+k*130,900),(320+k*120,1200),(280+k*140,1700)],100) for k in range(5)]
        else:
            for k in range(5): 
                x=310+k*124; lock(q,[(x,1130),(x+30,1300),(x-20,1500),(x+20,1900)],100); q.oval(x,1080,54,72,'#e0a898',lw=11,shade=(8,8)); q.oval(x,1106,28,34,'#2a0810',lw=8,shade=None); [q.line([(x+s*22-12,1040+s*0),(x+s*22+12,1052)],8) for s in (-1,1)]; [q.line([(x+a*16,990),(x+a*30,930)],8,col='#ffffff') for a in (-1,0,1)]
        scissors(q,960,860,1.9,-1.55,.12 if cut else .7); return A,M
    return Swap(Shot(b(48,False),(1,1.08,0,0,0,0),focus=(540,840),seed=49,word_y=1480),Shot(b(50,True),(1.04,1.2,0,0,0,0),focus=(540,980),seed=51,sway=20,word_y=1440))
def S_done():
    A=shop(52); M=Layer(1); q=Pen(M.c,53); chairb(q,900,1200,.8); glow(M.c,480,300,800,LIT,.3); q.shape([(330,1080),(230,1200),(220,2200),(740,2200),(730,1200),(630,1080)],HAIR,lw=14,hatch=20); [lock(q,[(480+a*34,1060),(480+a*62,1200),(480+a*58,1500),(480+a*64,1900)],86) for a in (-4,-3,-2,-1,0,1,2,3,4)]; hairman(q,480,760,1.35,1.0,True,cape=False); return Shot([A,M],(1,1.16,0,0,40,-20),focus=(480,860),seed=54,word_y=1560)
def S_end():
    A=shop(55); M=Layer(1); q=Pen(M.c,56); hairman(q,540,620,1.35,1.0,True,cape=False); [lock(q,[(540+a*34,900),(540+a*90,1080),(540+a*100,1400),(540+a*110,1900)],96) for a in (-3,-2,-1,1,2,3)]; q.arm([(860,1700),(800,1400),(600,1330)],[150,110,70],HAIR,lw=12); scissors(q,540,1240,1.35,.1,.45); [lock(q,[(700,1420),(640,1370),(560,1390),(480,1420)],40) for _ in range(1)]; a=Shot([A,M],(1,1.08,0,0,0,0),focus=(540,840),seed=57,word_y=1620)
    C=shop(58,mirror=False,sg=False); D=Layer(1); q=Pen(D.c,59); q.box(110,60,860,1330,'#c9a24a',lw=18,rim='#fff0b0',shade=(20,20)); q.box(170,120,740,1210,'#5a98a4',lw=13,shade=None,inner=lambda c:(glow(c,540,600,700,LIT,.3),hairman(q,740,470,1.2,1.0,True,cape=False),me(q,430,820,1.45,(9,-4),'shout',1.6,bald=True,arms=False,hands=None,eye=29),[q.line([(430+a,640-abs(a)*.1),(430+a+8,600-abs(a)*.1)],7,smooth_=False) for a in range(-90,100,30)])); lock(q,[(1000,-60),(800,300),(620,420),(520,560)],100); q.line([(200,560),(290,260)],24,col='#ffffff',a=.4); return Swap(a,Shot([C,D],(1.03,1.34,0,0,0,0),focus=(500,740),seed=60,sway=11,word_y=1500))
if __name__=='__main__': main(globals(),dict(sweep=.64,drain=.6,plumb=.78,mirror=.8,lock=.66,chair=.76,slow=.62,man=.64,voice=.84,trim=.66,cut=.66,hats=.85,end=.86,eye=1.2))
