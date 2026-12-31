from inkx import *
BUT='#e6c65c'; TUR='#3f9a9c'; WHT='#eef0e4'; HAZ='#e8e4d4'; PINK='#c8627a'; SK='#e8bf9c'; NIGHT='#1c2344'; LIT='#ffe08a'
def ant(p,x,y,z,a=0,dead=False):
    c=p.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(z,z); c.set_source_rgba(.05,.03,.05,1); c.set_line_width(2.6); c.set_line_cap(1)
    for s in (-1,1):
        for k,(dx,ex) in enumerate(((-5,-13),(0,-1),(5,12))): c.move_to(dx*.6,0); c.line_to(dx*1.3,s*(8 if not dead else 5)); c.line_to(ex,s*(15 if not dead else 9)); c.stroke()
        c.move_to(16,0); c.line_to(23,s*6); c.line_to(29,s*5); c.stroke()
    for X,rx,ry in ((-13,10,7.5),(1,6,4.6),(14,6.6,5.8)): c.save(); c.translate(X,0); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore(); c.fill()
    c.set_source_rgba(1,.8,.7,.5); c.arc(-15,-3,2,0,7); c.fill(); c.restore()
def spots(txt,size,step):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1400,int(size*1.6)); c=cairo.Context(s); plain(c,txt,700,size*1.15,size,'#ffffff'); s.flush(); b=np.frombuffer(s.get_data(),np.uint8).reshape(-1,1400,4)[:,:,3]
    d=cv2.distanceTransform((b>128).astype(np.uint8),cv2.DIST_L2,3); r=np.random.default_rng(4); P=[]; ys,xs=np.where(d>size*.035); o=np.argsort(-d[ys,xs]+r.uniform(0,size*.05,len(ys)))
    G={}
    for i in o:
        x,y=xs[i],ys[i]; k=(int(x/step),int(y/step))
        if all((x-a)**2+(y-b_)**2>step*step for dx in(-1,0,1) for dy in(-1,0,1) for a,b_ in G.get((k[0]+dx,k[1]+dy),[])): G.setdefault(k,[]).append((x,y)); P.append((x-700,y-size*.8))
    return P
def write(p,txt,x,y,size,z=1.0,step=None,frac=1,straggle=26):
    P=spots(txt,size,step or 21*z)
    for X,Y in P:
        if p.r.uniform()<frac: ant(p,x+X,y+Y,z*p.r.uniform(.85,1.1),p.r.uniform(0,6.3))
    for _ in range(straggle): a=p.r.uniform(0,6.3); ant(p,x+math.cos(a)*p.r.uniform(300,620),y+math.sin(a)*p.r.uniform(130,420),z,p.r.uniform(0,6.3))
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,eye=26,**k):
    if body: p.coat(x,y+138*z,z,'#7a9ad0',lapel=False,pattern='stripe',hands=k.pop('hands',SK),rim='#dcecff',**k); [p.oval(x+4*z,y+(260+j*110)*z,9*z,9*z,WHT,lw=4*z) for j in range(4)]; [p.shape([(x+i*4*z,y+190*z),(x+i*30*z,y+134*z),(x+i*84*z,y+160*z),(x+i*64*z,y+220*z)],'#9ab8e6',smooth_=False,lw=6*z) for i in (-1,1)]
    p.head(x,y,z,SK,'#3a2418','messy',look,mouth,brow,eye=eye); [p.arm([(x+a*z,y-150*z),(x+(a+b)*z,y-200*z)],[22*z,6*z],'#3a2418',lw=5*z) for a,b in ((-40,-24),(0,8),(40,26))]
def mask(p,x,y,z,body=True):
    """the man in the white suit: a long black beak of rubber and two round glass eyes"""
    if body: p.coat(x,y+138*z,z,HAZ,lapel=False,hands=None,neck=None,arms=False,w=1.15,rim='#ffffff',hatch=60); p.line([(x,y+210*z),(x+4*z,y+900*z)],8*z); p.box(x+40*z,y+320*z,100*z,40*z,PINK,lw=6*z)
    p.shape([(x-120*z,y+130*z),(x-132*z,y-40*z),(x-96*z,y-160*z),(x,y-206*z),(x+96*z,y-160*z),(x+132*z,y-40*z),(x+120*z,y+130*z),(x+60*z,y+190*z),(x-60*z,y+190*z)],HAZ,lw=9*z,shade=(26*z,10*z),hatch=24,rim='#ffffff')
    p.shape([(x-88*z,y-70*z),(x-30*z,y-104*z),(x+30*z,y-104*z),(x+88*z,y-70*z),(x+90*z,y+40*z),(x+56*z,y+100*z),(x+44*z,y+270*z),(x,y+300*z),(x-44*z,y+270*z),(x-56*z,y+100*z),(x-90*z,y+40*z)],'#23242c',lw=9*z,shade=(20*z,8*z),hatch=24,rim='#8a90a8'); [p.line([(x-50*z,y+(130+j*32)*z),(x,y+(142+j*32)*z),(x+50*z,y+(130+j*32)*z)],7*z) for j in range(4)]
    for i in (-1,1): p.oval(x+i*44*z,y-14*z,37*z,39*z,'#12131a',lw=9*z,shade=None,rim='#8a90a8'); p.oval(x+i*44*z,y-14*z,28*z,30*z,'#d8e070',lw=5*z,shade=(8*z,8*z)); p.oval(x+i*44*z,y-12*z,4*z,4*z,'#050505',lw=1,shade=None); p.line([(x+(i*44-14)*z,y-28*z),(x+(i*44-2)*z,y-34*z)],6*z,col='#ffffff')
def kitchen(seed,night=False):
    L,p=bg(seed,BUT if not night else '#4a4a6a'); c=L.c
    for y in range(-260,1200,110):
        for x in range(-260,1340,110): 
            if (x//110+y//110)%2: rect(c,x,y,110,110,'#f0dc92' if not night else '#56567c')
    [p.line([(x,-260),(x,1200)],3,a=.4,smooth_=False) for x in range(-260,1340,110)]; [p.line([(-260,y),(1340,y)],3,a=.4,smooth_=False) for y in range(-260,1200,110)]
    p.box(-260,60,560,360,TUR,lw=12,hatch=10); p.box(20,90,250,300,'#358a8c',lw=8); p.oval(250,240,12,12,WHT,lw=6); p.box(640,120,330,430,NIGHT,lw=15,shade=None); p.line([(805,120),(805,550)],9); p.line([(640,335),(970,335)],9); p.box(-260,1120,1700,70,WHT,lw=12,shade=(0,14)); p.box(-260,1190,1700,1000,TUR,lw=12,hatch=20); [p.box(x,1260,380,700,'#358a8c',lw=9) for x in (-60,350,760)]; return L
def wall(seed,col='#f0e2b0',line='#d8c480'):
    L,p=bg(seed,col,.85); [p.line([(p.r.uniform(-200,1200),y),(p.r.uniform(-200,1200),y+12)],4,a=.25,col='#6a5a30') for y in range(-200,2100,80)]; shadow(L.c,.5); return L,p
def S_hello():
    A,p=bg(1,TUR,.9); [p.line([(x,-260),(x,2200)],4,a=.35,smooth_=False) for x in range(-260,1340,150)]; [p.line([(-260,y),(1340,y)],4,a=.35,smooth_=False) for y in range(-260,2200,150)]; shadow(A.c,.45); M=Layer(1); q=Pen(M.c,2); glow(M.c,540,700,700,LIT,.35); q.oval(880,1290,250,240,WHT,lw=13,shade=(20,20)); q.oval(880,1290,180,172,'#dfe2d2',lw=6); q.shape([(790,1230),(960,1210),(980,1340),(820,1370)],'#c98a4a',lw=9,hatch=12); q.box(60,1200,300,300,WHT,lw=12,hatch=8); plain(M.c,'SUGAR',210,1370,82,'#a83a4a'); [q.oval(q.r.uniform(80,560),q.r.uniform(1080,1180),6,6,'#ffffff',lw=2,shade=None) for _ in range(40)]
    write(q,'HI',540,700,460,1.0,straggle=44); return Shot([A,M],(1,1.12,14,-14,0,0),focus=(540,760),seed=1,punch=(1.5,540,720,1480),word_y=1620)
def ants_on(seed,lines,col='#f0e2b0',mv=(1,1.14,0,0,0,0),wy=1420,z=.78,punch=None,extra=None):
    A,p=wall(seed,col); M=Layer(1); q=Pen(M.c,seed+1); extra and extra(q)
    for t_,y,s in lines: write(q,t_,540,y,s,z,straggle=16)
    return Shot([A,M],mv,focus=(540,760),seed=seed,word_y=wy,punch=punch)
def S_word1():
    A=kitchen(3); M=Layer(1); q=Pen(M.c,4); [ant(q,x,1150+q.r.uniform(-24,24),1.3,q.r.uniform(-.3,.3)) for x in range(-40,1140,46)]; q.box(120,860,170,270,PINK,lw=12,hatch=8); plain(M.c,'JAM',205,1010,72); q.box(700,900,260,230,'#b8c0cc',lw=12,hatch=8,rim='#ffffff'); q.shape([(740,900),(760,830),(900,830),(920,900)],'#d89a50',lw=9)
    return Swap(Shot([A,M],(1,1.08,20,-10,0,0),focus=(540,900),seed=3,word_y=1450),ants_on(5,[('HELLO',760,222)],'#f0dc92',(1.05,1.2,0,0,0,0)))
def S_film():
    A=kitchen(7); M=Layer(1); q=Pen(M.c,8); [ant(q,q.r.uniform(-20,1100),q.r.uniform(1130,1500),1.5,q.r.uniform(0,6)) for _ in range(60)]; x,y,z=640,760,1.5; q.coat(x,y+138*z,z,'#8a4a5a',lapel=False,pattern='knit',arms=False,hands=None,w=1.2,rim='#f0a8b8',neck='#c08a68'); q.head(x,y,z,'#c99470','#8a8a88','bald',(-6,8),None,-.7,age=1,eye=20); q.shape([(x-60*z,y+84*z),(x,y+58*z),(x+60*z,y+84*z),(x,y+76*z)],'#8a8a88',lw=6*z,hatch=6); q.line([(x-20*z,y+104*z),(x+26*z,y+98*z)],7*z); q.arm([(460,1130),(300,1220),(330,1030)],[150,120,90],'#8a4a5a',lw=11,rim='#f0a8b8'); q.hand(330,1040,1.5,'#c99470',math.pi+.4,-1); return Shot([A,M],(1,1.13,0,0,0,0),focus=(600,800),seed=9,word_y=1440)
def S_word2(): return Swap(ants_on(10,[('H',760,360)],'#e8d8d0',(1,1.08,0,0,0,0)),ants_on(11,[('HE IS',560,280),('HERE',900,300)],'#e8d8d0',(1.04,1.2,0,0,0,0),1430))
def S_look():
    A,p=bg(12,'#5a5a86'); [p.box(x,200,300,1100,'#3a3a5e',lw=13) for x in (60,720)]; p.box(100,240,220,1060,'#0e0f1e',lw=10,shade=None); p.box(760,240,220,1060,LIT,lw=10,shade=None); p.box(-260,1300,1700,1000,'#6a4a5a',lw=12,hatch=30); M=Layer(1); q=Pen(M.c,13); glow(M.c,330,1000,600,LIT,.4); me(q,560,780,1.4,(-10,1),'worry',1.1,arms=False,hands=None); q.arm([(400,1110),(280,1250),(300,1010)],[140,120,96],'#7a9ad0',lw=11,rim='#dcecff'); q.box(262,760,80,230,'#e0a83a',lw=11,rim='#ffffff'); q.shape([(240,760),(364,760),(390,680),(214,680)],'#e0a83a',lw=11,smooth_=False); q.hand(302,1010,1.5,SK,math.pi,1); M.c.move_to(230,680); M.c.line_to(374,680); M.c.line_to(520,-200); M.c.line_to(-20,-200); fill(M.c,LIT,.28); return Shot([A,M],(1,1.13,24,-24,0,0),focus=(540,820),seed=14,word_y=1440)
def S_word3():
    def x(q): [q.line([(540+a,1200),(540+a+q.r.uniform(-60,60),1330),(540+a*1.5,1500)],10) for a in (-160,20,190)]
    return Swap(ants_on(15,[('HE LIKES',760,178)],'#c9d8d0',(1,1.06,0,0,0,0)),ants_on(16,[('THE',560,260),('WALLS',870,205)],'#c9d8d0',(1.04,1.2,0,0,0,0),1130,extra=x))
def phone(seed,look,mouth,night=False):
    A=kitchen(seed,night); M=Layer(1); q=Pen(M.c,seed+1); glow(M.c,300,300,800,LIT,.3); me(q,480,800,1.6,look,mouth,1.1,arms=False,hands=None); q.arm([(700,1190),(860,1330),(700,960)],[170,150,110],'#7a9ad0',lw=12,rim='#dcecff'); at(q,690,850,.14,1,lambda:(q.box(-46,-130,92,250,'#23242c',lw=11,rim='#8a90a8'))); q.hand(700,960,1.6,SK,math.pi-.1,1); return A,M
def S_call(): A,M=phone(17,(6,2),'worry'); return Shot([A,M],(1,1.13,0,0,0,0),focus=(480,820),seed=18,word_y=1480)
def S_man():
    A,p=bg(19,'#6a8a8c'); p.box(150,60,780,1700,WHT,lw=16); p.box(210,120,660,1700,NIGHT,lw=13,shade=None); glow(A.c,540,300,500,'#9ab0ff',.35); p.box(-260,1640,1700,600,'#6a4a5a',lw=12,hatch=20); M=Layer(1); q=Pen(M.c,20); mask(q,540,640,1.25); q.box(720,1220,190,330,TUR,lw=13,hatch=14,rim='#b0f0f0'); q.arm([(700,960),(820,1090),(815,1220)],[130,110,84],HAZ,lw=11); q.hand(815,1190,1.4,'#23242c',0,1); q.arm([(380,960),(270,1130),(280,1330)],[130,110,84],HAZ,lw=11); q.hand(280,1310,1.4,'#23242c',0,1); return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,760),seed=21,punch=(1.9,540,700,1400),word_y=1600)
def S_spray():
    A=kitchen(22); M=Layer(1); q=Pen(M.c,23); [ant(q,q.r.uniform(-20,620),q.r.uniform(1130,1500),1.5,q.r.uniform(0,6)) for _ in range(50)]; mask(q,700,640,1.35); q.arm([(560,980),(380,1080),(330,900)],[150,130,100],HAZ,lw=12); q.hand(330,910,1.6,'#23242c',math.pi-.3,1); at(q,250,790,-.5,1,lambda:(q.box(-180,-22,260,44,'#b8c0cc',lw=10,rim='#ffffff'),q.box(20,-10,60,130,PINK,lw=10)))
    [glow(M.c,130-k*30+q.r.uniform(-60,60),900+k*70,120+k*34,'#d8f0b0',.34) for k in range(9)]; return Shot([A,M],(1,1.13,20,-14,0,0),focus=(560,800),seed=24,word_y=1600)
def S_dead():
    A,p=bg(25,TUR,.9); [p.line([(x,-260),(x,2200)],5,a=.4,smooth_=False) for x in range(-260,1340,190)]; [p.line([(-260,y),(1340,y)],5,a=.4,smooth_=False) for y in range(-260,2200,190)]; shadow(A.c,.5); M=Layer(1); q=Pen(M.c,26); [ant(q,q.r.normal(540,330),q.r.normal(850,400),q.r.uniform(1.5,2.2),q.r.uniform(0,6.3),True) for _ in range(230)]; q.shape([(690,1290),(880,1230),(1100,1260),(1100,2000),(700,2000)],HAZ,lw=13,hatch=20); q.shape([(560,1330),(720,1240),(1000,1260),(1040,1400),(700,1450)],'#23242c',lw=13,hatch=14,rim='#8a90a8'); return Shot([A,M],(1,1.1,0,0,20,-20),focus=(540,900),seed=27,punch=(1.7,480,800,1460),word_y=1180)
def bedroom(seed): 
    L,p=bg(seed,'#3a3f6e'); [p.line([(x,-260),(x,1300)],20,a=.16,col='#8a90d0',smooth_=False,taper=False) for x in range(-240,1340,96)]; p.box(690,170,270,360,NIGHT,lw=14,shade=None); glow(L.c,825,300,260,'#c8d8ff',.4); p.oval(850,290,46,46,'#e8ecff',lw=7); p.line([(825,170),(825,530)],9); p.box(-260,1300,1700,1000,'#4a3a4e',lw=12,hatch=26); shadow(L.c,.4); return L,p
def S_sleep():
    A,p=bedroom(28); M=Layer(1); q=Pen(M.c,29); q.shape([(130,760),(170,560),(540,500),(910,560),(950,760),(950,1200),(130,1200)],'#8a5a3a',lw=14,hatch=20,rim='#d9a06a'); q.shape([(230,1000),(260,840),(540,800),(820,840),(850,1000),(780,1080),(300,1080)],WHT,lw=12,shade=(16,12)); me(q,540,960,1.15,body=False,eye=.1,brow=0,mouth='smirk'); [q.line([(540+i*38-28,968),(540+i*38,986),(540+i*38+28,968)],9) for i in (-1,1)]; q.shape([(130,1190),(300,1130),(540,1150),(780,1130),(950,1190),(1040,2000),(40,2000)],TUR,lw=14,hatch=70,rim='#a8f0f0',shade=(30,-14)); return Shot([A,M],(1,1.14,0,0,0,0),focus=(540,960),seed=30,word_y=1450)
def S_few():
    A,p=bg(31,'#4a5088',.85); [p.line([(x,-260),(x,2200)],24,a=.18,col='#9aa0e0',smooth_=False,taper=False) for x in range(-240,1340,120)]; shadow(A.c,.45); M=Layer(1); q=Pen(M.c,32); glow(M.c,540,800,640,'#c8d8ff',.35)
    for k,(x,y) in enumerate(((520,460),(600,590),(480,700),(640,800),(530,900),(420,980),(600,1060),(500,1170),(580,1290))): ant(q,x,y,3.6,-math.pi/2+q.r.uniform(-.35,.35))
    q.box(-40,1500,1200,500,'#8a5a3a',lw=13,hatch=20,rim='#d9a06a'); return Shot([A,M],(1.02,1.12,0,0,40,-20),focus=(540,860),seed=33,word_y=1430)
def S_slow():
    A,p=bedroom(34); M=Layer(1); q=Pen(M.c,35,lw=8); glow(M.c,540,1200,800,'#c8d8ff',.25); me(q,540,820,2.0,(0,-13),'worry',1.4,arms=False,hands=None,eye=29); [ant(q,x,y,2.6,a) for x,y,a in ((230,420,-1.2),(300,250,-1),(870,360,-2))]; return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,800),seed=36,punch=(1.7,540,800,1460),word_y=1470)
def S_never():
    s=ants_on(37,[('HE',430,260),('NEVER',740,215),('LEFT',1040,260)],'#5a62a0',(1,1.22,0,0,0,0),1420,.8); return s
def S_window():
    A,p=bg(38,NIGHT); p.sky('#12163a','#3a4a80',hor=900,clouds=4,stars=40,tint='#2a3468'); p.box(-260,1000,1700,400,'#2c3252',lw=10,hatch=10); [p.house(x,760,240,240,'#4a5490','#22264a') for x in (-120,800)]; glow(A.c,300,520,420,LIT,.5); p.lamp(300,500,520,1.0)
    p.shape([(330,1100),(330,800),(700,800),(790,930),(900,960),(900,1100)],WHT,lw=13,smooth_=False,hatch=10,shade=(0,-16)); p.shape([(660,830),(700,830),(766,930),(660,930)],'#1a1c34',lw=9,smooth_=False,shade=None); [(p.oval(x,1105,56,56,'#23242c',lw=9),p.oval(x,1105,24,24,'#b8c0cc',lw=6)) for x in (430,800)]; plain(A.c,'PEST CONTROL',520,1010,36,'#a83a4a'); at(p,500,900,0,2.6,lambda:ant(p,0,0,1))
    F=Layer(1.2); f=Pen(F.c,39); [f.box(*b,'#8a5a3a',lw=14,rim='#d9a06a') for b in ((-260,-260,300,2600),(1040,-260,300,2600),(-260,1380,1700,130),(-260,-260,1700,330))]; f.box(520,60,34,1330,'#8a5a3a',lw=11) if False else None; me(f,240,1560,1.1,(5,-9),body=False) if False else bareback(f,300,1500,1.15,SK,'#3a2418','#7a9ad0',pattern='stripe'); return Shot([A,F],(1,1.12,0,0,0,0),focus=(560,900),seed=40,punch=(1.55,600,950,1330),word_y=1290)
def S_ring():
    A,p=bedroom(41); M=Layer(1); q=Pen(M.c,42); glow(M.c,540,760,700,'#9ac8ff',.45); at(q,540,760,-.05,1,lambda:(q.box(-250,-470,500,960,'#23242c',lw=16,rim='#8a90a8'),q.box(-215,-410,430,830,'#2a4a8a',lw=9,shade=None),q.oval(0,-190,104,104,WHT,lw=9),ant(q,0,-190,4.2,-.5),plain(M.c,'PEST CONTROL',0,10,48),plain(M.c,'CALLING',0,76,36,'#9ac8ff'),q.oval(-110,280,64,64,'#d84a4a',lw=9),q.oval(110,280,64,64,'#4ab86a',lw=9))); q.arm([(1200,1900),(960,1560),(800,1290)],[260,210,150],'#7a9ad0',lw=13,rim='#dcecff'); q.hand(800,1300,2.3,SK,math.pi-.5,1); return Shot([A,M],(1,1.1,0,0,0,0),focus=(540,760),seed=43,punch=(1.6,540,740,1470),word_y=1560)
def S_sorry():
    A,p=bedroom(44); M=Layer(1); q=Pen(M.c,45,lw=8); glow(M.c,760,760,500,'#9ac8ff',.4); me(q,480,800,1.9,(0,0),'worry',1.5,arms=False,hands=None,eye=30); at(q,730,820,.16,1,lambda:q.box(-50,-150,100,290,'#23242c',lw=12,rim='#8a90a8')); q.arm([(850,1700),(930,1330),(760,980)],[190,160,120],'#7a9ad0',lw=12,rim='#dcecff'); q.hand(750,980,1.8,SK,math.pi-.1,1); return Shot([A,M],(1,1.12,0,0,0,0),focus=(480,800),seed=46,punch=(1.7,480,800,1440),word_y=1470)
def S_end():
    A,p=bedroom(47); M=Layer(1); q=Pen(M.c,48); me(q,700,1000,1.5,(-12,-2),'grit',1.5,arms=False,hands=None,eye=28); q.shape([(120,560),(210,520),(300,600),(260,740),(300,860),(200,900),(110,820),(150,700)],'#0a0a14',lw=11,smooth_=False,shade=None); [q.line(P,8) for P in ([(210,520),(240,400),(200,300)],[(300,860),(380,960)],[(110,820),(20,900)])]; [glow(M.c,300+k*34,720+k*10,60+k*16,'#d8f0b0',.3) for k in range(6)]; a=Shot([A,M],(1,1.08,0,0,0,0),focus=(500,860),seed=49,word_y=1500)
    C,p=bg(50,'#4a5088',.8); shadow(C.c,.4); D=Layer(1); q=Pen(D.c,51); q.shape([(60,240),(330,120),(560,60),(800,150),(1030,260),(960,560),(1060,900),(930,1280),(600,1400),(260,1330),(40,1050),(130,640)],'#0a0a14',lw=18,smooth_=False,shade=None); D.c.save(); D.c.rectangle(-260,-260,1600,1580); D.c.clip(); mask(q,540,700,2.05); D.c.restore(); [q.line(P,13) for P in ([(60,240),(-60,120),(-200,140)],[(1030,260),(1160,160)],[(930,1280),(1010,1480),(960,1640)],[(260,1330),(180,1500)])]; q.arm([(1000,1500),(800,1360),(640,1290)],[150,120,90],HAZ,lw=12) if False else None; [q.arm([(170+k*64,1210),(150+k*64,1330),(166+k*62,1430)],[62,60,48],'#23242c',lw=11,rim='#8a90a8') for k in range(4)]; [q.arm([(700+k*64,1210),(700+k*66,1330),(690+k*64,1430)],[62,60,48],'#23242c',lw=11,rim='#8a90a8') for k in range(4)]; [glow(D.c,540+q.r.uniform(-260,260),1180+q.r.uniform(-60,120),180,'#d8f0b0',.28) for _ in range(5)]
    return Swap(a,Shot([C,D],(1.02,1.34,0,0,0,0),focus=(540,720),seed=52,sway=11,word_y=1560))
if __name__=='__main__': main(globals(),dict(hello=.68,word1=.62,film=.60,word2=.52,look=.70,word3=.56,call=.52,man=.62,spray=.52,dead=.85,sleep=.74,few=.8,slow=.76,window=.84,sorry=.76,end=.98))
