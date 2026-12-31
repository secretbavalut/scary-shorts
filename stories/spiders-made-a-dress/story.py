from inkx import *
LIL='#8d86b4'; SIL='#e6e8f4'; CRI='#a32c44'; WD='#5a4048'; DK='#1a1626'; CAN='#ffcf6a'; SK='#f0cdb0'; VEST='#2f5a58'
def spider(p,x,y,z,a=0,col='#1b1622',eyes=True):
    def f():
        for s in (-1,1):
            for k,(ax,ay,bx,by) in enumerate(((44,-60,70,-6),(66,-34,98,18),(66,-10,98,54),(46,10,66,82))): p.arm([(s*14,-6+k*6),(s*ax,ay),(s*bx,by)],[11,9,4],col,lw=4,shade=None,rim='#8a80b0')
        p.oval(0,30,36,42,col,lw=6,shade=(8,8),hatch=8,rim='#8a80b0'); p.oval(0,-18,24,22,col,lw=5,rim='#8a80b0'); p.shape([(-9,20),(9,20),(0,34),(10,50),(-10,50),(0,34)],CRI,lw=.1,outline=False,shade=None)
        if eyes: [(p.c.arc(ex,ey,r,0,7),fill(p.c,'#ffe9a0')) for ex,ey,r in ((-8,-26,4.4),(8,-26,4.4),(-15,-20,2.6),(15,-20,2.6))]
    at(p,x,y,a,z,f)
def web(p,x,y,r,a0=0,a1=6.283,n=12,rings=7,w=4,a=.75):
    A=np.linspace(a0,a1,n+1); [p.line([(x,y),(x+math.cos(t)*r,y+math.sin(t)*r)],w,col=SIL,a=a,smooth_=False,taper=False) for t in A]
    for j in range(1,rings+1):
        q=r*j/rings*.95; [p.line([(x+math.cos(t)*q,y+math.sin(t)*q),(x+math.cos((t+u)/2)*q*.90,y+math.sin((t+u)/2)*q*.90),(x+math.cos(u)*q,y+math.sin(u)*q)],w*.8,col=SIL,a=a) for t,u in zip(A,A[1:])]
def thread(p,x,y0,y1,w=4): p.line([(x,y0),(x+3,(y0+y1)/2),(x,y1)],w,col=SIL,a=.8,taper=False)
def attic(seed,win=True,cand=None):
    L,p=bg(seed,'#4a3e5a'); c=L.c; [p.box(x,-260,120,2400,'#544662',lw=8,shade=(8,0),hatch=5) for x in range(-260,1340,126)]
    if win: glow(c,540,330,460,'#c8d0ff',.6); p.oval(540,330,170,170,'#2c3a78',lw=22,shade=None); p.oval(600,290,54,54,'#e8ecff',lw=7); p.line([(540,160),(540,500)],13); p.line([(370,330),(710,330)],13)
    for s in (-1,1): p.shape([(540+s*60,-260),(540+s*190,-260),(540+s*1000,900),(540+s*1000,1130)],WD,smooth_=False,lw=14,hatch=20,shade=(0,-18),rim='#a07a80')
    p.box(-260,1400,1700,900,WD,lw=12,hatch=40); [p.line([(540+(x-540)*.5,1400),(540+(x-540)*2,2200)],7) for x in range(-300,1500,190)]; web(p,-60,60,520,.05,1.5,6,7); web(p,1140,60,460,1.65,3.1,6,6)
    if cand: glow(c,*cand,700,CAN,.45)
    return L
def dress(p,x,y,z,sleeves=2,veil=False,h=1000):
    c=p.c; glow(c,x,y+300*z,560*z,'#d8dcff',.45); 
    for k in range(sleeves//2):
        for s in (-1,1): e=k*74*z; p.arm([(x+s*90*z,y+30*z+e),(x+s*(250+k*24)*z,y+(-10+k*96)*z),(x+s*(330-k*6)*z,y+(170+k*120)*z)],[94*z,74*z,54*z],SIL,lw=8*z,shade=(12*z,8*z),hatch=8); p.oval(x+s*(330-k*6)*z,y+(172+k*120)*z,34*z,17*z,'#c4c8e4',lw=6*z)
    p.shape([(x-70*z,y-10*z),(x-100*z,y+20*z),(x-86*z,y+230*z),(x-64*z,y+300*z),(x-300*z,y+h*z),(x-200*z,y+(h+34)*z),(x-100*z,y+(h-6)*z),(x,y+(h+36)*z),(x+100*z,y+(h-6)*z),(x+200*z,y+(h+34)*z),(x+300*z,y+h*z),(x+64*z,y+300*z),(x+86*z,y+230*z),(x+100*z,y+20*z),(x+70*z,y-10*z),(x,y+44*z)],SIL,lw=11*z,shade=(34*z,8*z),hatch=36,rim='#ffffff'); web(p,x,y+130*z,96*z,.4,2.74,5,4,3*z,.0) if False else None
    [p.line([(x+a*16*z,y+310*z),(x+a*44*z,y+600*z),(x+a*66*z,y+(h-20)*z)],5*z,col='#7a7ea8',a=.8) for a in (-3,-2,-1,0,1,2,3)]; [p.line([(x-270*z+j*20*z,y+(h-60-j*70)*z),(x,y+(h-20-j*70)*z),(x+270*z-j*20*z,y+(h-60-j*70)*z)],4*z,col='#7a7ea8',a=.8) for j in range(6)]; [p.oval(x,y+(80+j*44)*z,8*z,8*z,CRI,lw=4*z) for j in range(4)]; p.shape([(x-68*z,y+282*z),(x+68*z,y+282*z),(x+72*z,y+320*z),(x-72*z,y+320*z)],CRI,lw=7*z,hatch=6)
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,eye=26,**k):
    if body: p.coat(x,y+138*z,z,VEST,shirt='#f2ecd8',lapel=True,tie=CRI,neck='#d8b090',hands=k.pop('hands',SK),rim='#a8e0d8',**k)
    p.head(x,y,z,SK,'#b87a3a','short',look,mouth,brow,eye=eye); p.shape([(x-96*z,y-60*z),(x-80*z,y-150*z),(x+10*z,y-184*z),(x+92*z,y-140*z),(x+98*z,y-60*z),(x+60*z,y-110*z),(x-30*z,y-112*z)],'#b87a3a',lw=8*z,hatch=20,rim='#ffd890'); [p.shape([(x+i*88*z,y-30*z),(x+i*92*z,y+50*z),(x+i*70*z,y+70*z),(x+i*74*z,y)],'#b87a3a',lw=5*z,shade=None) for i in (-1,1)]
def S_attic():
    A=attic(1); M=Layer(1); p=Pen(M.c,2); [thread(p,x,-260,y) for x,y in ((470,640),(610,640),(300,800),(800,820),(180,520),(930,600))]; dress(p,540,640,.92,2,h=900); [spider(p,x,y,z,a) for x,y,z,a in ((300,800,.9,0),(800,830,1.0,.2),(180,520,.7,0),(930,600,.75,0),(420,1250,.9,1),(690,1130,.8,-1.2))]; F=Layer(1.35); f=Pen(F.c,3); f.box(-120,1560,420,700,'#6a4a3a',lw=14,hatch=20,rim='#c99a72'); spider(f,140,1510,1.7,.1); return Shot([A,M,F],(1,1.14,14,-14,0,0),focus=(540,840),seed=1,punch=(1.5,560,880,1460),word_y=1660)
def S_glove():
    A,p=bg(4,WD,.9); [p.line([(-260,y),(1340,y+14)],9) for y in range(-200,2200,210)]; shadow(A.c,.5); M=Layer(1); q=Pen(M.c,5); glow(M.c,540,760,640,'#d8dcff',.4); web(q,540,800,620,0,6.283,14,8,4,.5); at(q,540,620,0,4.0,lambda:q.hand(0,0,1,SIL)); q.shape([(440,520),(640,520),(670,600),(610,640),(470,640),(410,600)],'#ffffff',lw=12,hatch=8); spider(q,800,560,1.5,-.8); spider(q,300,1130,1.3,2.2); return Shot([A,M],(1,1.16,0,0,0,0),focus=(540,800),seed=6,word_y=1430)
def S_veil():
    A=attic(7); M=Layer(1); p=Pen(M.c,8); c=M.c; [thread(p,x,-260,430) for x in (400,540,680)]; Q=[(400,430),(540,390),(680,430),(800,800),(900,1330),(760,1300),(640,1370),(500,1300),(380,1370),(200,1320),(290,800)]; c.push_group(); p.shape(Q,SIL,lw=9,shade=(30,10),hatch=30); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(.66); web(p,540,410,900,.95,2.2,9,12,4,.8); p.arm([(390,440),(540,380),(690,440)],[34,44,34],CRI,lw=9,hatch=8); [p.oval(x,y,26,24,CRI,lw=7,shade=(5,5)) for x,y in ((440,410),(540,384),(640,410))]; spider(p,770,640,1.2,.5); return Shot([A,M],(1,1.14,-14,14,0,0),focus=(540,800),seed=9,word_y=1470)
def dshot(seed,sl,mv,z=1.0,wy=1620,n=5,punch=None):
    A=attic(seed); M=Layer(1); p=Pen(M.c,seed+1); [thread(p,x,-260,560) for x in (450,540,630)]; dress(p,540,540,z,sl,h=900); [spider(p,540+(-1)**k*p.r.uniform(150,420),p.r.uniform(420,1300),p.r.uniform(.8,1.2),p.r.uniform(-1,1)) for k in range(n)]; return Shot([A,M],mv,focus=(540,820),seed=seed,word_y=wy,punch=punch)
def S_dress():
    A,p=bg(10,'#241c30'); p.box(230,-260,620,2600,'#3c3048',lw=16,shade=None); shadow(A.c,.4); M=Layer(1); q=Pen(M.c,11); [q.box(210,y,660,70,WD,lw=12,hatch=10,rim='#a07a80') for y in (600,840,1090,1350,1640)]; [q.box(x,-260,70,2600,WD,lw=13,hatch=14) for x in (180,830)]; glow(M.c,540,260,560,'#c8d0ff',.55); q.box(180,380,720,60,'#8a6a70',lw=12); bareback(q,540,1150,.95,SK,'#b87a3a',VEST); return Swap(Shot([A,M],(1,1.1,0,0,0,0),focus=(540,500),seed=12,word_y=1000),dshot(13,2,(1.02,1.16,0,0,0,0)))
def S_priest():
    A,p=bg(14,'#6a5a7a'); [p.line([(x,-260),(x,1250)],26,a=.2,smooth_=False,taper=False) for x in range(-240,1340,110)]; p.box(120,220,300,380,'#c9a45a',lw=14); p.box(155,260,230,300,'#3a4a6a',lw=9,shade=None); p.oval(270,390,52,64,'#c9a48a',lw=7); p.box(-260,1250,1700,1000,WD,lw=12,hatch=26); M=Layer(1); q=Pen(M.c,15); glow(M.c,850,200,760,CAN,.4); x,y,z=560,740,1.5; q.coat(x,y+138*z,z,'#9a5a3a',lapel=False,pattern='knit',arms=False,hands=None,neck='#d8b090',rim='#ffc09a',w=1.1); q.head(x,y,z,SK,'#8a4a24','messy',(6,1),'smirk',-.4,eye=21); q.arm([(740,1130),(900,1250),(850,900)],[150,130,100],'#9a5a3a',lw=11,rim='#ffc09a'); q.box(830,300,44,1500,'#c99a62',lw=11,hatch=6); q.shape([(770,120),(930,120),(960,330),(740,330)],'#e0b84a',lw=12,hatch=24,smooth_=False); q.hand(850,920,1.5,SK,math.pi,1); return Shot([A,M],(1,1.13,0,0,0,0),focus=(560,800),seed=16,word_y=1440)
def S_broom():
    A=attic(17); M=Layer(1); p=Pen(M.c,18); dress(p,560,560,.95,2,h=880); web(p,560,700,560,2.2,4.2,6,5,5,.9); F=Layer(1.15); f=Pen(F.c,19); f.arm([(-60,1900),(300,1300),(620,800)],[44,44,44],'#c99a62',lw=12,hatch=10); at(f,640,770,.62,1.3,lambda:f.shape([(-60,20),(60,20),(110,-210),(-110,-210)],'#e0b84a',lw=11,hatch=30,smooth_=False)); f.hand(250,1390,1.8,SK,2.2,1); a=Shot([A,M,F],(1,1.1,-20,20,0,0),focus=(560,800),seed=20,sway=14,word_y=1620)
    C,p=bg(21,SIL,.9); [p.line([(x,-260),(x+p.r.uniform(-60,60),2200)],5,a=.4,col='#7a7ea8') for x in range(-240,1340,60)]; [p.line([(-260,y),(1340,y+p.r.uniform(-40,40))],5,a=.35,col='#7a7ea8') for y in range(-240,2200,60)]; shadow(C.c,.55); D=Layer(1); q=Pen(D.c,22); q.line([(330,250),(500,560),(460,820),(620,1200)],30,col='#3a3450'); [q.line([(350+k*24+q.r.uniform(-10,10)-60,330+k*75),(350+k*24+90,310+k*75)],12,col='#ffffff',taper=False) for k in range(12)]; spider(q,620,560,2.6,.5); spider(q,330,880,2.3,-.7); spider(q,700,1130,2.0,1.4); return Swap(a,Shot([C,D],(1.02,1.18,0,0,0,0),focus=(540,760),seed=23,word_y=1430,grade=.52))
def S_sleeve(): return Swap(dshot(24,4,(1,1.1,20,-20,0,0),n=7),dshot(25,8,(1.04,1.24,0,0,0,0),n=9))
def S_trunk():
    A=attic(26,cand=(200,700)); M=Layer(1); p=Pen(M.c,27); p.box(180,900,720,460,'#7a4a34',lw=15,hatch=30,rim='#d99a72'); [p.box(x,900,50,460,'#c9a45a',lw=10) for x in (250,780)]; p.shape([(160,900),(220,560),(860,560),(920,900)],'#5a3426',lw=14,smooth_=False,hatch=20); p.shape([(200,900),(880,900),(840,820),(240,820)],'#0e0a14',lw=11,smooth_=False,shade=None); web(p,540,560,300,.1,3.04,8,4,4,.8); at(p,500,840,-.12,1,lambda:(p.box(-190,-120,380,240,'#efe2c0',lw=12,hatch=8),p.line([(-190,-120),(0,20),(190,-120)],9),p.oval(0,20,36,36,CRI,lw=9,shade=(6,6)))); p.arm([(1250,1500),(980,1200),(740,960)],[230,190,130],VEST,lw=12,hatch=12,rim='#a8e0d8'); p.hand(730,960,2.0,SK,2.0,1); spider(p,330,1100,1.1,.3); return Shot([A,M],(1,1.15,0,0,0,0),focus=(520,860),seed=28,word_y=1480)
def paper(seed,lines,stamp=False):
    A,p=bg(seed,'#3a2c3e',.8); shadow(A.c,.5); M=Layer(1); q=Pen(M.c,seed+1); glow(M.c,300,300,900,CAN,.35); at(q,540,800,-.03,1,lambda:(q.shape([(-410,-600),(400,-590),(420,560),(150,600),(-420,580)],'#ead9b0',lw=14,hatch=20,smooth_=False,shade=(20,20)),[q.line([(-320,-470+k*74),(-320+q.r.uniform(420,640),-466+k*74)],6,col='#5a4a4a',a=.75) for k in range(4)],[plain(M.c,t_,0,y,s,co) for t_,y,s,co in lines],[q.line([(-320,320+k*70),(-320+q.r.uniform(300,600),324+k*70)],6,col='#5a4a4a',a=.75) for k in range(3)])); return A,M,q
def S_letter():
    A,M,q=paper(29,[('THE HOUSE',-60,96,'#3a2c3e'),('WAS FREE',50,96,'#3a2c3e')]); a=Shot([A,M],(1,1.08,0,0,0,0),focus=(540,800),seed=30,word_y=1580); A,M,q=paper(31,[('NOT A GIFT',-20,118,CRI),('A PRICE',120,118,CRI)]); spider(q,820,560,1.9,.5); return Swap(a,Shot([A,M],(1.1,1.28,0,0,0,0),focus=(540,800),seed=31,word_y=1500))
def S_baby():
    A,p=bg(32,'#141a3c'); p.sky('#141a3c','#6a5a9a',hor=1200,clouds=6,tint='#3a3a76'); glow(A.c,240,240,340,'#e8ecff',.4); p.oval(240,240,80,80,'#e8ecff',lw=8,shade=(20,10)); p.box(-260,1200,1700,1000,'#2c2840',lw=11,hatch=40); M=Layer(1); q=Pen(M.c,33); q.house(330,760,440,460,'#7a6a96','#2a2038',win=((.24,.25),(.76,.25),(.24,.68)),lit=CAN); q.box(590,1010,110,210,CRI,lw=9)
    for s in (-1,1):
        for k,(ax,ay,bx,by) in enumerate(((300,250,430,640),(420,330,520,900),(400,430,560,1180),(280,560,400,1300))): q.arm([(550+s*60,390+k*16),(550+s*ax,ay),(550+s*bx,by)],[52,40,16],DK,lw=10,shade=None,rim='#8a80b0')
    q.oval(550,470,170,140,DK,lw=12,hatch=26,rim='#8a80b0'); q.oval(550,600,96,74,DK,lw=11,rim='#8a80b0'); [(glow(M.c,ex,ey,r*4,CAN,.5),q.oval(ex,ey,r,r,'#ffe9a0',lw=5,shade=None)) for ex,ey,r in ((520,590,17),(580,590,17),(488,612,11),(612,612,11),(510,560,9),(590,560,9))]; return Shot([A,M],(1,1.16,0,0,0,0),focus=(550,700),seed=34,word_y=1450)
def S_ring():
    A,p=bg(35,'#3c3a62'); p.box(-260,300,1700,700,WD,lw=14,hatch=26,rim='#a07a80'); shadow(A.c,.45); M=Layer(1); q=Pen(M.c,36); q.shape([(120,900),(180,720),(540,660),(900,720),(960,900),(800,1040),(280,1040)],'#d8d4e8',lw=13,shade=(20,14)); me(q,500,850,1.35,(10,12),'worry',1.4,body=False,eye=28); q.shape([(-260,1180),(200,1090),(540,1120),(880,1090),(1340,1180),(1340,2200),(-260,2200)],CRI,lw=14,hatch=80,rim='#ff9aa8',shade=(0,-20)); q.arm([(860,1700),(880,1400),(820,1160)],[150,120,90],SK,lw=12); q.hand(820,1180,2.1,SK,math.pi+.1,1); q.line([(796,1040),(850,1046)],16,col='#ffffff',taper=False); return Shot([A,M],(1,1.13,0,0,0,0),focus=(620,900),seed=37,word_y=1500)
def S_ring2():
    A,p=bg(38,'#3c3a62',.8); shadow(A.c,.5); M=Layer(1); q=Pen(M.c,39); glow(M.c,520,640,700,'#d8dcff',.45); [q.arm([(X,1700),(X+dx*.4,1000),(X+dx,y1)],[180,150,110],SK,lw=14,shade=(24,0),hatch=6) for X,dx,y1 in ((180,-60,560),(400,-10,330),(640,30,300),(880,90,520))]; q.shape([(60,1300),(1010,1280),(1060,2100),(30,2100)],SK,lw=13,outline=False,shade=None); [q.shape([(X+dx-36,y1+84),(X+dx-34,y1+22),(X+dx,y1+6),(X+dx+34,y1+22),(X+dx+36,y1+84),(X+dx,y1+94)],'#ffe6d8',lw=7,shade=None) for X,dx,y1 in ((180,-60,560),(400,-10,330),(640,30,300),(880,90,520))]
    [q.arm([(318,820+k*24),(398,846+k*24),(478,820+k*24)],[26,26,26],SIL,lw=7,shade=(0,6)) for k in range(4)]; web(q,398,800,100,3.4,6.0,6,3,5,1); q.oval(398,790,40,36,CRI,lw=10,rim='#ff9aa8'); thread(q,398,-260,750,7); return Shot([A,M],(1,1.3,0,0,0,0),focus=(400,820),seed=40,punch=(1.5,420,780,1430),word_y=1430)
def hall(seed): L,p=bg(seed,'#54486a'); [p.line([(x,-260),(x,1300)],26,a=.2,smooth_=False,taper=False) for x in range(-240,1340,110)]; p.box(-260,1300,1700,1000,WD,lw=12,hatch=30); return L,p
def S_door():
    A,p=hall(41); p.box(250,240,580,1080,'#3a2a34',lw=16); p.box(300,290,480,1030,VEST,lw=13,hatch=20,shade=(24,0)); [p.box(x,y,170,h,'#274c4a',lw=9,shade=(8,8)) for x in (350,560) for y,h in ((350,340),(790,440))]; p.oval(730,760,30,30,'#e0b84a',lw=9); shadow(A.c,.4); M=Layer(1); q=Pen(M.c,42); bareback(q,540,1180,1.25,SK,'#b87a3a',VEST); a=Shot([A,M],(1,1.2,0,0,0,0),focus=(540,820),seed=43,sway=15,word_y=980)
    C,p=bg(44,VEST,.9); p.box(-260,-260,760,2600,'#3a2a34',lw=16,hatch=20); shadow(C.c,.5); D=Layer(1); q=Pen(D.c,45); q.oval(800,820,100,100,'#e0b84a',lw=14,shade=(20,20)); [(q.line([(330+q.r.uniform(-20,20),y),(680+q.r.uniform(-20,20),y+110)],22,col=SIL,taper=False),q.line([(680+q.r.uniform(-20,20),y),(330+q.r.uniform(-20,20),y+110)],22,col=SIL,taper=False)) for y in range(-60,1900,170)]; web(q,800,820,430,0,6.283,13,6,7,.9); spider(q,560,520,2.0,.6); spider(q,660,1180,1.7,-2); return Swap(a,Shot([C,D],(1.02,1.18,0,0,0,0),focus=(560,800),seed=46,word_y=1440))
def S_guests():
    A,p=hall(47); web(p,-60,60,560,.05,1.5,6,7); web(p,1140,60,560,1.65,3.1,6,7); p.box(500,300,80,700,'#6a4a50',lw=10) if False else None; M=Layer(1); q=Pen(M.c,48); glow(M.c,540,500,900,CAN,.35)
    for y,z,n in ((760,.6,5),(1010,.85,4),(1340,1.2,3)):
        for i in range(n):
            X=540+(i-(n-1)/2)*1150/n; q.box(X-86*z,y-330*z,172*z,330*z,'#7a4a34',lw=10*z,hatch=8,rim='#d99a72'); q.box(X-100*z,y-20*z,200*z,46*z,CRI,lw=9*z); [q.box(X+s*86*z-12*z,y+26*z,24*z,160*z,'#7a4a34',lw=7*z) for s in (-1,1)]; [spider(q,X+q.r.uniform(-70,70)*z,y-q.r.uniform(40,300)*z,q.r.uniform(.4,.62)*z*1.25,q.r.uniform(-.5,.5)) for _ in range(5)]
    return Shot([A,M],(1,1.14,40,-40,0,0),focus=(540,900),seed=49,word_y=1560)
def stairs(seed,legs=0,wy=1500,mv=(1,1.1,0,0,0,0),punch=None):
    A,p=bg(seed,'#33294a'); [p.line([(x,-260),(x,2200)],26,a=.2,smooth_=False,taper=False) for x in range(-240,1340,110)]; M=Layer(1); q=Pen(M.c,seed+1); glow(M.c,540,260,620,'#c8d0ff',.6); q.box(330,60,420,480,'#0c0a14',lw=16,shade=None)
    for k in range(8): t=k/7; q.box(540-(220+t*330),540+t*1000,2*(220+t*330),150,('#7a5a64','#6a4a54')[k%2],lw=12,shade=(0,16),hatch=10)
    if legs:
        for s in (-1,1):
            for k in range(legs//2): q.arm([(540+s*60,330+k*36),(540+s*(190+k*66),250+k*110),(540+s*(230+k*70),640+k*170)],[44,36,14],DK,lw=10,shade=None,rim='#a8a0d0')
        bride(q,540,250,.62,0)
    return Shot([A,M],mv,focus=(540,600),seed=seed,word_y=wy,punch=punch)
def S_music(): return stairs(50,punch=(1.6,540,420,1450))
def S_steps(): return Swap(stairs(52,0,mv=(1.05,1.14,0,0,0,0)),stairs(53,8,mv=(1.05,1.26,0,0,0,0)))
def bride(q,x,y,z,open_):
    q.shape([(x-150*z,y+900*z),(x-170*z,y+300*z),(x-60*z,y+180*z),(x+60*z,y+180*z),(x+170*z,y+300*z),(x+150*z,y+900*z)],SIL,lw=10*z,hatch=40,shade=(40*z,8*z)); [q.oval(x,y+(300+j*56)*z,10*z,10*z,CRI,lw=5*z) for j in range(5)]
    q.shape([(x-92*z,y-60*z),(x-60*z,y-150*z),(x,y-176*z),(x+60*z,y-150*z),(x+92*z,y-60*z),(x+84*z,y+60*z),(x+40*z,y+150*z),(x,y+176*z),(x-40*z,y+150*z),(x-84*z,y+60*z)],'#b8b0d0',lw=10*z,hatch=26,shade=(26*z,10*z),rim='#ffffff')
    if open_:
        for ex,ey,r in ((-38,-6,31),(38,-6,31),(-66,-50,15),(66,-50,15),(-26,-74,17),(26,-74,17),(-60,34,11),(60,34,11)): q.oval(x+ex*z,y+ey*z,r*z,r*1.05*z,'#f8f4e0',lw=6*z,shade=(3*z,4*z),sa=.25); q.oval(x+ex*z,y+ey*z,r*.52*z,r*.52*z,CRI,lw=3*z,shade=None); q.oval(x+ex*z,y+ey*z,r*.2*z,r*.2*z,'#050505',lw=1,shade=None)
        for s in (-1,1): q.shape([(x+s*8*z,y+84*z),(x+s*44*z,y+80*z),(x+s*48*z,y+128*z),(x+s*18*z,y+170*z),(x+s*24*z,y+126*z)],DK,lw=7*z,hatch=6,rim='#a8a0d0')
    c=q.c
    if not open_: c.push_group(); q.shape([(x-110*z,y-120*z),(x,y-200*z),(x+110*z,y-120*z),(x+190*z,y+300*z),(x+230*z,y+700*z),(x-230*z,y+700*z),(x-190*z,y+300*z)],SIL,lw=10*z,hatch=20,shade=(30*z,10*z)); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(.86); web(q,x,y-170*z,800*z,.9,2.24,9,13,4,.0) if False else [q.line([(x+a*20*z,y-180*z),(x+a*44*z,y+100*z),(x+a*64*z,y+660*z)],4*z,col='#7a7ea8') for a in range(-3,4)]
    else: [q.shape([(x+s*70*z,y-160*z),(x+s*120*z,y-110*z),(x+s*180*z,y+200*z),(x+s*250*z,y+560*z),(x+s*160*z,y+520*z),(x+s*104*z,y+60*z)],SIL,lw=9*z,hatch=14,shade=(10*z,6*z)) for s in (-1,1)]
    q.arm([(x-112*z,y-116*z),(x,y-196*z),(x+112*z,y-116*z)],[26*z,40*z,26*z],CRI,lw=9*z,hatch=8); [q.oval(x+a*z,y+b*z,20*z,19*z,CRI,lw=6*z) for a,b in ((-76,-146),(0,-184),(76,-146))]
    for s in (-1,1):
        for k in range(2 if not open_ else 3): q.arm([(x+s*150*z,y+(330+k*70)*z),(x+s*(270+k*24)*z,y+(200+k*110)*z),(x+s*(140+k*60)*z,y+((20 if open_ and k==0 else 130)+k*170)*z)],[40*z,32*z,12*z],DK,lw=8*z,shade=None,rim='#a8a0d0')
def S_end():
    def b(seed,o,z,y): A,p=bg(seed,'#2c2444'); web(p,540,560,1100,0,6.283,18,10,5,.4); shadow(A.c,.5); M=Layer(1); q=Pen(M.c,seed+1); glow(M.c,540,600,760,'#c8d0ff',.4); bride(q,540,y,z,o); return A,M
    return Swap(Shot(b(56,0,1.5,640),(1,1.1,0,0,0,0),focus=(540,700),seed=56,word_y=1420),Shot(b(58,1,2.3,760),(1.0,1.36,0,0,0,0),focus=(540,740),seed=57,sway=11,word_y=1430))
if __name__=='__main__': main(globals(),dict(attic=.74,veil=.74,dress=.78,priest=.82,broom=.8,sleeve=.72,letter=.56,ring=.8,ring2=.55,steps=.9,end=.68))
