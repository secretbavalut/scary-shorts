from inkx import *
CYN='#3fc0c8'; MAG='#d8508a'; NAV='#20284e'; MUS='#c89a3a'; SK='#e8b494'; ROBE='#a8383a'; WD='#6a4630'; BLU='#4a6ab0'; HAIR='#f0d06a'; LIT='#ffe0a0'; WLL='#6a6a9a'; STAT='#c8e8f0'
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,eye=25,**k):
    """round man, one curl on a bald head, red dressing gown"""
    if body: p.coat(x,y+150*z,z,ROBE,shirt=SK,hands=None,arms=False,neck=None,w=1.32,rim='#ff9a8a',hatch=50); p.shape([(x-190*z,y+640*z),(x+190*z,y+640*z),(x+194*z,y+700*z),(x-194*z,y+700*z)],MUS,lw=8*z,hatch=8)
    p.oval(x,y+104*z,112*z,80*z,SK,lw=9*z,shade=(16*z,8*z)); p.head(x,y,z*1.04,SK,'#5a3a28','bald',look,mouth if mouth in('grit','shout') else None,brow,eye=eye); [p.oval(x+s*62*z,y+52*z,26*z,18*z,'#e08a7c',lw=.1,outline=False,shade=None) for s in (-1,1)]; p.line([(x-10*z,y-146*z),(x-24*z,y-196*z),(x+16*z,y-214*z),(x+34*z,y-182*z),(x+8*z,y-174*z)],11*z,col='#5a3a28')
    if mouth=='worry': p.line([(x-22*z,y+98*z),(x,y+88*z),(x+22*z,y+98*z)],8*z)
    if mouth=='o': p.oval(x,y+96*z,18*z,20*z,'#1c0a0a',lw=6*z,shade=None)
    p.line([(x-50*z,y+128*z),(x,y+146*z),(x+50*z,y+128*z)],5*z)
def arm(q,P,w=(170,145,110)): q.arm(P,list(w),ROBE,lw=12,rim='#ff9a8a',hatch=8)
def girl(q,x,y,z,mood='smile',look=(0,0),point=None,papers=False):
    q.coat(x,y+138*z,z,CYN,shirt='#ffffff',arms=False,hands=None,neck='#d8a488',rim='#e0ffff'); q.oval(x,y-60*z,168*z,150*z,HAIR,lw=10*z,hatch=20,rim='#fff8c0'); [q.oval(x+s*140*z,y+50*z,62*z,92*z,HAIR,lw=9*z,hatch=8) for s in (-1,1)]; q.head(x,y,z,'#f0c4a8',HAIR,'bald',look,None,{'smile':-.1,'worry':1.4,'cry':1.7}[mood],eye=26); q.shape([(x-96*z,y-30*z),(x-90*z,y-120*z),(x,y-160*z),(x+90*z,y-120*z),(x+96*z,y-30*z),(x+50*z,y-80*z),(x-20*z,y-96*z)],HAIR,lw=8*z,hatch=14)
    [q.line([(x+s*(20+k*14)*z,y-28*z),(x+s*(16+k*18)*z,y-44*z)],4*z) for s in (-1,1) for k in range(3)]
    if mood=='smile': q.teeth(x,y+86*z,104*z,36*z,z,n=9,curve=20*z)
    elif mood=='worry': q.line([(x-26*z,y+96*z),(x,y+84*z),(x+26*z,y+96*z)],10*z,col='#c03a5a')
    else: q.oval(x,y+94*z,24*z,18*z,'#3a0c1c',lw=6*z,shade=None); [[q.line([(x+(s*30+k*14)*z,y+30*z),(x+(s*34+k*15)*z,y+64*z),(x+(s*32+k*14)*z,y+(92+k*s*8)*z)],8*z,col='#2a2a3a',a=.85) for k in (0,1)] for s in (-1,1)]
    if point: px,py=point; m=1 if px>x else -1; q.arm([(x+m*120*z,y+240*z),(x+m*200*z,y+350*z),(px,py)],[96*z,80*z,60*z],CYN,lw=9*z,rim='#e0ffff'); q.hand(px,py,1.0*z,'#f0c4a8',math.pi+m*.3,-m); q.arm([(px,py-60*z),(px+m*14*z,py-110*z)],[20*z,12*z],'#f0c4a8',lw=5*z)
def housemap(q,x,y,z,marks=()):
    """cut-away plan of the narrator's house: rooms by name"""
    q.shape([(x-250*z,y-220*z),(x,y-400*z),(x+250*z,y-220*z)],'#c86a4a',smooth_=False,lw=11*z,hatch=8); q.box(x-220*z,y-220*z,440*z,480*z,'#f0e8d0',lw=12*z,shade=None); q.line([(x-220*z,y+10*z),(x+220*z,y+10*z)],10*z,smooth_=False,taper=False); q.line([(x+20*z,y-220*z),(x+20*z,y+10*z)],10*z,smooth_=False,taper=False); q.line([(x-40*z,y+10*z),(x-40*z,y+260*z)],10*z,smooth_=False,taper=False); [q.box(x+(40+k*28)*z,y+(230-k*36)*z,30*z,(30+k*36)*z,'#c8a888',lw=6*z,shade=None) for k in range(5)]; q.box(x-190*z,y-90*z,150*z,60*z,MAG,lw=7*z); q.box(x-190*z,y+170*z,80*z,90*z,CYN,lw=7*z)
    for kind,mx,my in marks:
        X,Y=x+mx*z,y+my*z
        if kind in('rain','dark'):
            col='#8ab0e0' if kind=='rain' else '#1a1424'; [q.line([(X-34*z+k*24*z,Y+20*z),(X-42*z+k*24*z,Y+70*z)],8*z,col='#4a7ad0' if kind=='rain' else '#1a1424') for k in range(4)]; q.shape([(X-66*z,Y+20*z),(X-70*z,Y-16*z),(X-34*z,Y-46*z),(X+6*z,Y-56*z),(X+46*z,Y-36*z),(X+68*z,Y),(X+60*z,Y+22*z)],col,lw=9*z,shade=(4*z,6*z))
            if kind=='dark': [q.oval(X+s*18*z,Y-10*z,8*z,10*z,'#ffffff',lw=2*z,shade=None) for s in (-1,1)]
        if kind=='snow': [q.line([(X-34*z*math.cos(a),Y-34*z*math.sin(a)),(X+34*z*math.cos(a),Y+34*z*math.sin(a))],9*z,col='#5a9ae0',smooth_=False,taper=False) for a in (0,1.05,2.1)]
        if kind=='foot': [q.oval(X+a*z,Y+b*z,11*z,19*z,'#1a1424',lw=4*z,shade=None) for a,b in ((-30,30),(4,-4),(30,-44))]
def tvroom(seed,night=True):
    A,p=bg(seed,WLL); [p.shape([(x,y),(x+20,y-34),(x+40,y),(x+20,y+34)],'#7a7aac',lw=3,shade=None) for j,y in enumerate(range(-200,1200,110)) for x in range(-240+(j%2)*60,1340,120)]; p.box(-260,1230,1700,1000,WD,lw=12,hatch=30); shadow(A.c,.45); return A
def tv(q,x,y,z,draw,plug=True):
    glow(q.c,x,y,900*z,CYN,.4); q.line([(x-20*z,y-440*z),(x-200*z,y-640*z)],12*z,smooth_=False); q.line([(x+20*z,y-440*z),(x+190*z,y-660*z)],12*z,smooth_=False); [q.oval(X,Y,16*z,16*z,MAG,lw=6*z) for X,Y in ((x-200*z,y-640*z),(x+190*z,y-660*z))]; q.shape([(x-480*z,y-420*z),(x+480*z,y-420*z),(x+500*z,y+430*z),(x-500*z,y+430*z)],'#8a5238',smooth_=False,lw=16*z,hatch=24,rim='#e0a080',shade=(20*z,20*z)); q.shape([(x-430*z,y-350*z),(x,y-380*z),(x+300*z,y-350*z),(x+320*z,y),(x+300*z,y+350*z),(x,y+376*z),(x-430*z,y+350*z),(x-450*z,y)],NAV,lw=14*z,shade=None,inner=draw); [q.oval(x+405*z,y+(-260+k*130)*z,40*z,40*z,'#e0c890',lw=10*z) for k in range(2)]; [q.line([(x+365*z,y+(60+k*40)*z),(x+445*z,y+(60+k*40)*z)],9*z) for k in range(6)]; [q.shape([(x+s*330*z-26*z,y+430*z),(x+s*330*z+26*z,y+430*z),(x+s*380*z,y+560*z)],WD,lw=10*z) for s in (-1,1)]
def studio(seed,draw,mv=(1,1.12,0,0,0,0),punch=None,wy=1560,col='#3a5a9a'):
    """full-screen broadcast, scan lines and a rolling band"""
    A,p=bg(seed,col); [p.line([(-260,y),(1340,y)],4,a=.25,smooth_=False,col='#a0d0ff') for y in range(-240,2100,120)]; [p.line([(x,-260),(x,2100)],4,a=.25,smooth_=False,col='#a0d0ff') for x in range(-240,1340,120)]; shadow(A.c,.35); M=Layer(1); q=Pen(M.c,seed+1); draw(q); s=Shot([A,M],mv,focus=(540,820),seed=seed,punch=punch,word_y=wy); r=np.random.default_rng(seed)
    def live(img,t,p):
        o=img.copy(); o[::5]=(o[::5]*.70).astype(np.uint8); y=int((t*330)%(H+400))-200; a,b=max(0,y),min(H,y+150); o[a:b]=np.clip(o[a:b].astype(np.int16)*1.22+8,0,255).astype(np.uint8); g=int(t*3.1)
        if (t*3.1)%1<.10: y=int(r.integers(200,1500)); o[y:y+60]=np.roll(o[y:y+60],40,1)
        return o
    s.live=live; return s
def S_tv(): A=tvroom(1); M=Layer(1); q=Pen(M.c,2); tv(q,540,800,1.0,lambda c:(rect(c,0,300,1100,1000,'#3a5a9a'),housemap(q,680,820,.72,(('rain',-130,130),)),girl(q,300,840,.78,'smile'))); q.box(60,1360,960,60,'#8a5a40',lw=13); return Shot([A,M],(1,1.14,0,0,0,0),focus=(500,800),seed=1,punch=(1.7,560,800,1500),word_y=1560)
def S_girl(): return studio(3,lambda q:(housemap(q,760,760,.95,(('rain',-130,130),)),girl(q,310,760,1.25,'smile',(6,0),(600,900))))
def kitchen(seed): A,p=bg(seed,'#7a9a8a'); [p.line([(x,-260),(x,1100)],4,a=.4,smooth_=False) for x in range(-260,1340,120)]; [p.line([(-260,y),(1340,y)],4,a=.4,smooth_=False) for y in range(-260,1100,120)]; p.box(-260,120,560,360,MUS,lw=13,hatch=10); p.box(20,150,250,300,'#b0842a',lw=9); p.box(760,60,420,1100,'#d8dce0',lw=14,shade=(24,0)); p.line([(760,460),(1180,460)],9); p.box(-260,1050,1100,70,'#f0e8d0',lw=13); p.box(-260,1120,1100,1000,MUS,lw=12,hatch=14); p.box(-260,1500,1700,900,'#5a5a6a',lw=12,hatch=30); shadow(A.c,.4); return A
def rainlive(col=(255,220,170),n=110):
    r=np.random.default_rng(3); q=[(r.uniform(0,W),r.uniform(0,H),r.uniform(50,120),r.uniform(1500,2300)) for _ in range(n)]
    def f(img,t,p):
        o=img.copy()
        for x,y,l,v in q: Y=(y+v*t)%(H+200)-150; cv2.line(o,(int(x),int(Y)),(int(x-8),int(Y+l)),col,4,cv2.LINE_AA)
        return cv2.addWeighted(o,.65,img,.35,0)
    return f
def cloudk(q,x,y,z,col='#a8b8d0'): q.shape([(x-300*z,y+60*z),(x-330*z,y-20*z),(x-220*z,y-110*z),(x-90*z,y-130*z),(x,y-190*z),(x+120*z,y-150*z),(x+230*z,y-120*z),(x+320*z,y-20*z),(x+290*z,y+60*z)],col,lw=13*z,shade=(10*z,-24*z),hatch=16,rim='#ffffff')
def S_rain(): A=kitchen(5); M=Layer(1); q=Pen(M.c,6); [q.oval(x,1620,r,r*.2,'#8ab8d8',lw=9,shade=None) for x,r in ((260,220),(800,260))]; me(q,460,860,1.25,(4,-12),'o',1.4); cloudk(q,520,250,1.5); s=Shot([A,M],(1,1.12,0,0,0,0),focus=(500,860),seed=7,word_y=1520); s.live=rainlive(); return s
def S_cold(): return studio(8,lambda q:(housemap(q,330,760,.95,(('snow',100,-110),('snow',150,-40))),girl(q,790,780,1.2,'smile',(-6,0),(520,760))))
def S_ice():
    A=tvroom(9); M=Layer(1); q=Pen(M.c,10); q.box(330,620,400,460,'#e8eef4',lw=16,shade=(30,8),rim='#ffffff'); q.line([(730,730),(860,770),(850,940),(730,980)],50); q.line([(730,730),(860,770),(850,940),(730,980)],28,col='#e8eef4'); q.shape([(330,640),(360,520),(430,570),(480,440),(560,560),(630,470),(690,580),(730,640)],'#a0dcf0',lw=13,shade=(10,10),rim='#ffffff',smooth_=False); [q.shape([(350+k*62,1080),(400+k*62,1080),(376+k*62,1170+(k*47)%90)],'#a0dcf0',lw=10,smooth_=False,rim='#ffffff') for k in range(6)]; plain(M.c,'NO.1 DAD' if False else 'HOME',530,900,92,ROBE); arm(q,[(-200,1700),(160,1420),(330,1010)],(250,200,150)); q.oval(330,900,90,120,'#a8c4e0',lw=13,hatch=10); [q.arm([(330,830+k*52),(430,816+k*52),(480,836+k*52)],[54,56,40],'#a8c4e0',lw=11) for k in range(4)]; [q.line([(420+k*90,400-(k%2)*50),(410+k*90,320-(k%2)*50),(430+k*90,250-(k%2)*50)],9,col='#ffffff',a=.6) for k in range(3)]; return Shot([A,M],(1,1.16,0,0,0,0),focus=(520,820),seed=11,word_y=1440)
def S_call():
    A=tvroom(12); M=Layer(1); q=Pen(M.c,13); me(q,460,800,1.5,(8,2),'worry',1.2); arm(q,[(720,1180),(880,1330),(700,980)]); q.arm([(640,690),(716,830),(650,990)],[74,48,74],'#2a2c40',lw=12,rim='#a0a8d0'); q.hand(712,980,1.6,SK,math.pi-.1,1); return Shot([A,M],(1,1.1,0,0,0,0),focus=(480,820),seed=14,punch=(1.5,480,820,1480),word_y=1560)
def S_next(): return studio(15,lambda q:(housemap(q,330,780,1.0,(('foot',110,120),)),girl(q,800,760,1.2,'smile',(-8,6),(520,900))))
def S_steps(): return studio(17,lambda q:housemap(q,540,860,1.75,(('foot',110,130),)),(1,1.12,0,0,0,0),(1.9,740,1080,1500),1560)
def stairs(seed,foot=False):
    A,p=bg(seed,'#2c3056'); [p.line([(x,-260),(x,2200)],26,a=.2,smooth_=False,taper=False) for x in range(-240,1340,120)]; M=Layer(1); q=Pen(M.c,seed+1); q.box(330,40,420,500,'#0a0a16',lw=16,shade=None)
    for k in range(8): t=k/7; q.box(540-(220+t*330),540+t*1000,2*(220+t*330),150,('#7a5a50','#6a4a42')[k%2],lw=12,shade=(0,16),hatch=10)
    [q.shape([(x-34*z,y-54*z),(x+30*z,y-56*z),(x+42*z,y+10*z),(x+30*z,y+60*z),(x-30*z,y+60*z),(x-40*z,y+10*z)],'#0a0a16',lw=.1,outline=False,shade=None) for x,y,z in ((470,650,.8),(620,790,.95),(430,940,1.1),(680,1110,1.3),(400,1290,1.5))]; glow(M.c,540,1650,700,CYN,.3); return A,M
def S_two(): A,M=stairs(19); q=Pen(M.c,21); q.box(880,300,170,170,'#e0c890',lw=12) if False else None; return Shot([A,M],(1,1.2,0,0,0,0),focus=(540,760),seed=20,word_y=1560,sway=14)
def S_unplug(): A=tvroom(22); M=Layer(1); q=Pen(M.c,23); q.box(160,560,300,380,'#f0e8d0',lw=14,shade=(16,16)); q.oval(310,750,96,96,'#d8d0b8',lw=11,shade=(-8,-8)); [q.oval(310+s*38,750,14,19,'#0b0a12',lw=6,shade=None) for s in (-1,1)]; [q.line([(430,750),(430+math.cos(a)*90,750+math.sin(a)*90),(430+math.cos(a+.2)*170,750+math.sin(a+.2)*170)],10,col='#fff6d0',smooth_=False) for a in (-1.1,-.5,.1,.7,1.3)]; [q.box(580,Y,90,22,'#d9c07a',lw=8) for Y in (705,775)]; q.shape([(660,665),(790,680),(850,740),(790,800),(660,830)],'#2a2c40',lw=12,smooth_=False,rim='#a0a8d0'); q.arm([(840,740),(980,900),(1100,1300),(1280,1500)],[34]*4,'#2a2c40',lw=9,shade=None); arm(q,[(1340,480),(1120,600),(920,700)],(230,190,140)); q.hand(900,705,2.3,SK,1.6,-1); return Shot([A,M],(1,1.13,20,-14,0,0),focus=(560,760),seed=24,word_y=1400)
def S_still():
    A=tvroom(25); M=Layer(1); q=Pen(M.c,26); tv(q,540,800,1.0,lambda c:(rect(c,0,300,1100,1000,'#2a3a6a'),girl(q,460,800,1.05,'worry'))); q.arm([(900,1360),(700,1480),(420,1440),(260,1560)],[28]*4,'#2a2c40',lw=9,shade=None); q.shape([(230,1530),(290,1560),(280,1640),(200,1610)],'#2a2c40',lw=11,smooth_=False); [q.box(210+k*40,1630,14,50,'#d9c07a',lw=6) for k in range(2)]; return Swap(Shot([A,M],(1,1.08,0,0,0,0),focus=(500,860),seed=27,word_y=1240),studio(28,lambda q:girl(q,540,820,1.8,'worry'),(1,1.12,0,0,0,0),wy=1540,col='#2a3a6a'))
def S_map(): return studio(30,lambda q:(housemap(q,740,800,1.0,(('dark',-130,200),)),girl(q,290,780,1.2,'worry',(8,4),(560,960))),col='#2a3a6a')
def S_move(): return Swap(studio(32,lambda q:housemap(q,540,860,1.7,(('dark',-130,120),)),(1,1.06,0,0,0,0),wy=1560,col='#2a3a6a'),studio(32,lambda q:housemap(q,540,860,1.7,(('dark',110,90),)),(1.06,1.16,0,0,0,0),wy=1560,col='#2a3a6a'))
def S_door():
    A,p=bg(34,'#2c3056'); [p.line([(x,-260),(x,1250)],26,a=.2,smooth_=False,taper=False) for x in range(-240,1340,120)]; p.box(-260,1300,1700,1000,WD,lw=12,hatch=30); shadow(A.c,.5); M=Layer(1); q=Pen(M.c,35); q.box(230,150,620,1170,'#6a4634',lw=17); q.box(285,205,510,1110,BLU,lw=13,shade=(26,0),hatch=20,rim='#a0c0ff'); [q.box(x,y,180,h,'#3a5898',lw=10,shade=(10,10)) for x in (330,570) for y,h in ((270,340),(840,380))]; q.oval(735,760,32,32,'#e0b84a',lw=11); q.box(285,1312,510,18,'#ffe0a0',lw=5,shade=None); [q.shape([(x-60,1320),(x+60,1320),(x+80,1520),(x-80,1520)],'#0a0a16',lw=.1,outline=False,shade=None) for x in (440,640)]; [q.shape([(285+k*70,1318),(330+k*76,1390+(k%2)*60),(380+k*70,1318)],'#1a1424',lw=6,shade=None) for k in range(7)]; return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,900),seed=36,punch=(1.6,540,1150,1540),word_y=1640)
def S_tomorrow(): A=tvroom(37); M=Layer(1); q=Pen(M.c,38); glow(M.c,980,900,900,CYN,.5); me(q,480,820,1.6,(13,2),'worry',1.6,eye=28); return Shot([A,M],(1,1.12,0,0,0,0),focus=(480,820),seed=39,word_y=1540)
def S_cry(): return studio(40,lambda q:(girl(q,540,760,1.6,'cry',(0,10)),[at(q,x,y,a,1,lambda:(q.box(-120,-80,240,170,'#f4f0e4',lw=11),[q.line([(-90,-40+k*34),(80,-40+k*34)],6,a=.6) for k in range(3)])) for x,y,a in ((230,1340,-.3),(850,1380,.35),(560,1420,.05))]),col='#2a3a6a',wy=1600)
def S_end():
    a=studio(42,lambda q:girl(q,540,800,1.9,'cry',(0,0)),(1,1.08,0,0,0,0),wy=1560,col='#2a3a6a'); A,p=bg(44,'#16182e'); p.box(-260,1230,1700,1000,'#2a1c1c',lw=12,hatch=30); M=Layer(1); q=Pen(M.c,45); tv(q,540,820,.95,lambda c:(rect(c,0,300,1100,1100,'#2a3a6a'),housemap(q,470,860,.78,()),plain(c,'TOMORROW',470,560,70),))
    q.shape([(-260,2200),(-160,1700),(120,1480),(300,1420),(330,2200)],ROBE,lw=13,hatch=20); q.shape([(400,2200),(360,1000),(420,520),(470,300),(560,230),(650,300),(700,520),(760,1000),(730,2200)],'#07060e',lw=16,shade=None,rim='#4a5a9a'); q.arm([(420,700),(230,900),(200,1300)],[90,70,40],'#07060e',lw=12,shade=None); q.arm([(700,700),(890,900),(930,1300)],[90,70,40],'#07060e',lw=12,shade=None); [q.arm([(X,1290),(X+dx,1380),(X+dx*1.4,1480)],[26,20,8],'#07060e',lw=8,shade=None) for X in (200,930) for dx in (-60,-20,20,60)]; [(glow(M.c,560+s*42,390,90,'#ffffff',.6),q.oval(560+s*42,390,24,28,'#ffffff',lw=6,shade=None),q.oval(560+s*42,392,5,5,'#050505',lw=1,shade=None)) for s in (-1,1)]
    return Swap(a,Shot([A,M],(1,1.28,0,0,0,40),focus=(560,620),seed=46,sway=10,word_y=1560,grade=1.7))
if __name__=='__main__': main(globals(),dict(rain=.74,steps=.8,two=1.2,call=.92,door=1.15))
