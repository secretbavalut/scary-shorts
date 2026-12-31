from inkx import *
BUR='#7a2f4a'; BUR2='#8f3d58'; MNT='#8fd0b0'; MD='#4f9a80'; BR='#e0ac48'; WD='#5a3a34'; NAV='#1c2038'; SK='#a8714e'; PJ='#d8d2c0'; LIT='#ffd98a'; BLK='#08070d'
def damask(p,x,y,z): p.shape([(x,y-52*z),(x+22*z,y-20*z),(x+44*z,y),(x+20*z,y+18*z),(x,y+56*z),(x-20*z,y+18*z),(x-44*z,y),(x-22*z,y-20*z)],BUR2,lw=3,shade=None); p.oval(x,y,9*z,12*z,BUR,lw=3,shade=None)
def wallp(seed,floor=1250,depth=.75,dark=.4):
    L,p=bg(seed,BUR,depth); [damask(p,x,y,1) for j,y in enumerate(range(-200,floor,150)) for x in range(-220+(j%2)*80,1340,160)]
    if floor<2000: p.box(-260,floor-90,1700,90,WD,lw=11,rim='#b07a6a'); p.box(-260,floor,1700,1200,'#4a3038',lw=12,hatch=34); [p.line([(540+(x-540)*.7,floor),(540+(x-540)*2,2200)],7) for x in range(-300,1500,160)]
    shadow(L.c,dark); return L,p
def door(p,x,y,w,h,open_=0,nails=False,hand=False,rot=0,peep=False):
    """mint door; x middle, y floor"""
    def f():
        z=w/300; p.box(-w*.60,-h-w*.10,w*1.20,h+w*.10,WD,lw=max(5,14*z),shade=(8*z,8*z),rim='#b07a6a'); p.box(-w/2,-h,w,h,BLK if open_ else MNT,lw=max(4,11*z),shade=None if open_ else (24*z,0),hatch=int(10*z),rim=None if open_ else '#e0fff0')
        if open_: p.shape([(-w/2,-h),(-w/2+w*(1-open_),-h+w*.12),(-w/2+w*(1-open_),-w*.12+12*z),(-w/2,0)],MNT,smooth_=False,lw=max(4,10*z),shade=(14*z,0),hatch=6); return
        for X in (-.39,.05):
            for Y,H in ((.93,.36),(.50,.40)): p.box(w*X,-h*Y,w*.34,h*H,MD,lw=max(3,8*z),shade=(8*z,8*z))
        p.oval(w*.40,-h*.47,w*.055,w*.055,BR,lw=max(3,7*z)); 
        if peep: p.oval(0,-h*.80,w*.06,w*.06,BLK,lw=6*z,rim=BR)
        if nails: [at(p,a*w*.5,-h*b,c_,1,lambda:p.box(-w*.34,-w*.07,w*.68,w*.14,'#a8784a',lw=max(4,9*z),hatch=6)) for a,b,c_ in ((0,.76,.25),(0,.5,-.2),(0,.22,.14))]; [p.oval(s*w*.27,-h*b+s*c_*w*.27,8*z,8*z,'#c8ccd8',lw=4*z) for b,c_ in ((.76,.25),(.5,-.2),(.22,.14)) for s in (-1,1)]
    at(p,x,y,rot,1,f)
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,eye=26,open_=False,**k):
    """round-faced man, black side-parted hair, thick brows, cream pyjamas with burgundy piping"""
    if body: p.coat(x,y+138*z,z,PJ,lapel=False,hands=k.pop('hands',SK),neck='#8a5a3c',rim='#ffffff',**k); p.line([(x,y+200*z),(x+3*z,y+900*z)],9*z,col=BUR); [p.oval(x-22*z,y+(280+j*110)*z,9*z,9*z,BUR,lw=4*z) for j in range(5)]; [p.shape([(x+i*4*z,y+196*z),(x+i*30*z,y+134*z),(x+i*90*z,y+160*z),(x+i*66*z,y+230*z)],'#ece6d6',smooth_=False,lw=7*z) for i in (-1,1)]
    p.oval(x,y+84*z,84*z,68*z,SK,lw=7*z,shade=(14*z,6*z)); p.head(x,y,z,SK,'#1c1418','bald',look,mouth,brow,eye=eye)
    p.shape([(x-96*z,y+0*z),(x-104*z,y-90*z),(x-60*z,y-156*z),(x+20*z,y-168*z),(x+84*z,y-134*z),(x+102*z,y-60*z),(x+94*z,y+4*z),(x+82*z,y-66*z),(x+30*z,y-108*z),(x-30*z,y-96*z),(x-80*z,y-60*z)],'#1c1418',lw=8*z,hatch=16,rim='#6a7ab0'); p.line([(x-40*z,y-104*z),(x-20*z,y-150*z)],6*z,col='#6a7ab0')
def bedp(q,y=1150,z=1.0,sleep=False,look=(0,0),mouth='worry',brow=1):
    q.shape([(140,y-420),(180,y-600),(540,y-660),(900,y-600),(940,y-420),(940,y),(140,y)],WD,lw=14,hatch=20,rim='#b07a6a'); q.shape([(230,y-180),(260,y-340),(540,y-380),(820,y-340),(850,y-180),(780,y-100),(300,y-100)],'#ece6f0',lw=12,shade=(16,12)); me(q,540,y-230,1.1,look,mouth,brow,body=False,eye=.1 if sleep else 27)
    if sleep: [q.line([(540+i*37-28,y-222),(540+i*37,y-206),(540+i*37+28,y-222)],9) for i in (-1,1)]
    q.shape([(140,y),(300,y-60),(540,y-40),(780,y-60),(940,y),(1040,y+900),(40,y+900)],MD,lw=14,hatch=70,rim='#c0ffe0',shade=(30,-14))
def lampb(q,x,y): glow(q.c,x,y,700,LIT,.42); q.shape([(x-80,y+50),(x-46,y-60),(x+46,y-60),(x+80,y+50)],LIT,smooth_=False,lw=11,shade=(12,0)); q.box(x-8,y+50,16,200,BR,lw=8)
def S_door(): 
    A,p=wallp(1); door(p,130,1160,200,440); door(p,960,1160,180,380); M=Layer(1); q=Pen(M.c,2); glow(M.c,540,760,700,MNT,.25); door(q,540,1330,400,860); q.box(330,1330,420,30,'#c9a45a',lw=9); F=Layer(1.35); f=Pen(F.c,3); f.box(-180,900,230,1400,WD,lw=14,hatch=20); return Shot([A,M,F],(1,1.16,20,-20,0,0),focus=(540,880),seed=1,punch=(1.5,560,900,1480),word_y=1540)
def S_mouse():
    A,p=bg(4,BUR,.8); [damask(p,x,y,2.3) for j,y in enumerate(range(-200,1050,340)) for x in range(-220+(j%2)*180,1340,360)]; p.box(-260,860,1700,300,WD,lw=14,rim='#b07a6a',hatch=16); p.box(-260,1160,1700,1200,'#4a3038',lw=13,hatch=40); shadow(A.c,.45); M=Layer(1); q=Pen(M.c,5); glow(M.c,430,960,420,MNT,.35); door(q,430,1160,170,300); q.oval(740,1130,110,66,'#a8a4b4',lw=11,hatch=20,rim='#ffffff'); q.oval(645,1112,52,40,'#a8a4b4',lw=10); [q.oval(x,1072,26,26,'#d8a0a8',lw=8) for x in (640,684)]; q.oval(628,1106,6,6,'#050505',lw=2,shade=None); q.oval(596,1118,8,8,'#d86a7a',lw=5); q.line([(846,1140),(940,1150),(1000,1100),(1060,1120)],12); [q.line([(604,1124),(560,1112+k*16)],3) for k in range(3)]; return Shot([A,M],(1,1.2,0,0,0,0),focus=(500,1020),seed=6,word_y=1430)
def S_stairs():
    A,p=wallp(7,1400); M=Layer(1); q=Pen(M.c,8); q.shape([(-260,1400),(-260,1240),(1100,60),(1340,60),(1340,1400)],'#8a5a48',lw=14,smooth_=False,hatch=40); [q.box(-200+k*150,1180-k*130,170,60,'#a87058',lw=10) for k in range(9)]; [q.box(-140+k*150,900-k*130,18,290,'#c9a45a',lw=7) for k in range(9)]; q.arm([(-200,960),(400,430),(1200,-260)],[34,34,34],'#c9a45a',lw=10); door(q,760,1400,250,560,peep=True); lampb(q,130,560) if False else None; return Shot([A,M],(1,1.15,-14,14,0,0),focus=(740,1100),seed=9,word_y=1560)
def S_ceil():
    A,p=bg(10,'#c8bcae',.8); [p.line([(p.r.uniform(-200,1200),y),(p.r.uniform(-200,1200),y+20)],4,a=.3) for y in range(-240,2100,110)]; p.shape([(-260,1500),(1340,1500),(1340,2200),(-260,2200)],BUR,lw=14,smooth_=False,shade=None); [damask(p,x,1760,1.4) for x in range(-200,1340,200)]; p.box(-260,1470,1700,60,PJ,lw=12); shadow(A.c,.55); M=Layer(1); q=Pen(M.c,11); door(q,560,1130,360,740,rot=.12); q.line([(200,-260),(200,240)],10); q.shape([(110,330),(160,240),(240,240),(290,330)],LIT,smooth_=False,lw=11); glow(M.c,200,340,500,LIT,.4); return Shot([A,M],(1,1.15,0,0,0,0),focus=(540,760),seed=12,sway=10,word_y=1340)
def builder(q,x,y,z,look):
    q.coat(x,y+138*z,z,'#3a6a9a',lapel=False,arms=False,hands=None,neck='#c08a70',w=1.2,rim='#a0d8ff'); q.shape([(x-120*z,y+190*z),(x-50*z,y+170*z),(x-40*z,y+900*z),(x-130*z,y+900*z)],'#e8c23a',lw=8*z,smooth_=False,hatch=8); q.shape([(x+120*z,y+190*z),(x+50*z,y+170*z),(x+40*z,y+900*z),(x+130*z,y+900*z)],'#e8c23a',lw=8*z,smooth_=False,hatch=8); q.head(x,y,z,'#d8a084','#8a5a3a','bald',look,None,.1,age=1,eye=22); q.shape([(x-60*z,y+84*z),(x,y+58*z),(x+60*z,y+84*z),(x+40*z,y+110*z),(x,y+84*z),(x-40*z,y+110*z)],'#8a5a3a',lw=7*z,hatch=8); q.line([(x-20*z,y+112*z),(x+20*z,y+112*z)],6*z); q.shape([(x-104*z,y-60*z),(x-96*z,y-140*z),(x,y-190*z),(x+96*z,y-140*z),(x+104*z,y-60*z)],'#e8c23a',lw=9*z,hatch=8,rim='#fff6b0'); q.box(x-124*z,y-72*z,248*z,24*z,'#e8c23a',lw=8*z); q.line([(x,y-186*z),(x,y-76*z)],12*z,col='#b8942a')
def S_build():
    A,p=wallp(13); door(p,860,1160,330,760); M=Layer(1); q=Pen(M.c,14); lampb(q,90,520); builder(q,360,760,1.4,(11,0)); q.arm([(540,1110),(660,1180),(700,980)],[150,120,90],'#3a6a9a',lw=11,rim='#a0d8ff'); q.arm([(700,980),(690,860),(660,760)],[26,26,26],WD,lw=9); q.box(600,700,150,70,'#9aa0b0',lw=11,rim='#ffffff'); q.hand(700,1000,1.5,'#d8a084',math.pi,1); [q.line([(790+k*20,720-k*26),(830+k*24,690-k*30)],9,col='#ffffff') for k in range(3)]; return Shot([A,M],(1,1.13,14,-14,0,0),focus=(480,820),seed=15,word_y=1450)
def bricks(q): 
    for j,y in enumerate(range(-200,2100,110)):
        for x in range(-300-(j%2)*110,1340,220): q.box(x+6,y+6,208,98,('#8a4a42','#7a3e3a','#96564a')[int(q.r.integers(3))],lw=8,hatch=4,shade=(10,10))
def S_solid():
    A,p=wallp(16); M=Layer(1); q=Pen(M.c,17); builder(q,540,760,1.7,(0,0)); a=Shot([A,M],(1,1.1,0,0,0,0),focus=(540,800),seed=18,word_y=1460)
    C=Layer(.9); q=Pen(C.c,19); q.c.save(); q.c.rectangle(170,-260,740,1800); q.c.clip(); bricks(q); q.c.restore(); shadow(C.c,.4); D=Layer(1); q=Pen(D.c,20); q.box(-260,-260,420,2000,BUR,lw=14); q.box(920,-260,420,2000,BUR,lw=14); [damask(q,x,y,1.2) for y in range(-100,1500,200) for x in (20,1060)]; q.box(130,-260,60,1800,WD,lw=13); q.box(890,-260,60,1800,WD,lw=13); q.shape([(190,-200),(380,-60),(380,1420),(190,1540)],MNT,smooth_=False,lw=13,shade=(20,0),hatch=16); q.box(-260,1540,1700,900,'#4a3038',lw=13,hatch=30); return Swap(a,Shot([C,D],(1.02,1.2,0,0,0,0),focus=(620,760),seed=21,word_y=1460))
def S_knock():
    A,p=wallp(22,dark=.7); M=Layer(1); q=Pen(M.c,23); glow(M.c,540,1400,300,LIT,.3); door(q,540,1360,440,960); q.box(320,1350,440,16,LIT,lw=6,shade=None); [q.line([(540+s*(40+k*36),620-k*30),(540+s*(70+k*46),590-k*50)],10,col='#ffffff') for s in (-1,1) for k in range(3)]; [q.shape([(460+k*110,1366),(520+k*110,1366),(530+k*110,1480),(450+k*110,1480)],BLK,lw=.1,outline=False,shade=None) for k in (0,1)]; return Shot([A,M],(1,1.1,0,0,0,0),focus=(540,900),seed=24,punch=(1.7,540,760,1450),word_y=1560)
def S_nail():
    A,p=wallp(25); door(p,150,1160,240,540,nails=True); door(p,930,1160,240,540,nails=True); M=Layer(1); q=Pen(M.c,26); door(q,540,1350,420,920,nails=True); q.arm([(1240,1900),(1040,1500),(860,1090)],[260,210,150],PJ,lw=13,hatch=10); q.arm([(850,1080),(800,900),(740,740)],[36,36,36],WD,lw=11); at(q,730,700,-.3,1,lambda:q.box(-110,-50,220,100,'#9aa0b0',lw=13,rim='#ffffff')); q.hand(850,1090,2.0,SK,math.pi-.3,1); return Shot([A,M],(1,1.13,0,0,0,0),focus=(560,900),seed=27,sway=11,word_y=1580)
def nail(q,x,y,a,z=1): at(q,x,y,a,z,lambda:(q.shape([(-9,-70),(9,-70),(7,50),(0,84),(-7,50)],'#b8bccc',smooth_=False,lw=6,rim='#ffffff'),q.oval(0,-72,28,12,'#d0d4e0',lw=6)))
def S_gone():
    A,p=bg(28,MD,.9); [p.line([(x,-260),(x+80,2200)],8,a=.4) for x in range(-300,1340,150)]; shadow(A.c,.45); M=Layer(1); q=Pen(M.c,29); q.shape([(60,560),(200,400),(540,360),(880,400),(1020,560),(1040,900),(960,1160),(540,1230),(120,1160),(40,900)],'#ece6f0',lw=15,shade=(30,30),hatch=20); q.oval(540,800,250,190,'#c8c0d4',lw=6,shade=(16,16)); [nail(q,540+math.cos(a)*r,800+math.sin(a)*r*.8,q.r.uniform(-3,3),1.25) for a,r in ((k*.9,60+k*22) for k in range(14))]; return Shot([A,M],(1,1.16,0,0,0,0),focus=(540,800),seed=30,word_y=1440)
def S_row():
    A,p=bg(31,BLK,.8); M=Layer(1); q=Pen(M.c,32); q.shape([(-260,-260),(400,560),(400,960),(-260,2200)],BUR,smooth_=False,lw=13,shade=None); q.shape([(1340,-260),(680,560),(680,960),(1340,2200)],BUR,smooth_=False,lw=13,shade=None); q.shape([(-260,2200),(400,960),(680,960),(1340,2200)],'#4a3038',smooth_=False,lw=13,shade=None,hatch=20); q.shape([(-260,-260),(400,560),(680,560),(1340,-260)],'#5a4a50',smooth_=False,lw=13,shade=None); door(q,540,960,170,340); q.shape([(-60,2200),(480,960),(600,960),(1140,2200)],ROSE_ if False else '#a8485a',smooth_=False,lw=9,shade=None); glow(M.c,540,560,300,LIT,.35)
    for s in (-1,1):
        for u0,u1 in ((.02,.20),(.28,.46),(.54,.70),(.78,.88)):
            P=lambda u,v:(540+s*lerp(720,140,u**.7),lerp(lerp(-120,600,u**.7),lerp(1960,960,u**.7),v)); q.shape([P(u0,.30),P(u1,.30),P(u1,1),P(u0,1)],MNT,smooth_=False,lw=11,shade=(10,0),hatch=6,rim='#e0fff0'); q.shape([P(lerp(u0,u1,.2),.38),P(lerp(u0,u1,.8),.38),P(lerp(u0,u1,.8),.60),P(lerp(u0,u1,.2),.60)],MD,smooth_=False,lw=7); X,Y=P(lerp(u0,u1,.85),.68); q.oval(X,Y,14-u0*8,14-u0*8,BR,lw=5)
    return Shot([A,M],(1,1.36,0,0,0,0),focus=(540,780),seed=33,word_y=1480)
def S_close():
    A,p=wallp(34,1200,dark=.55); [door(p,x,1110,190,h,rot=0) for x,h in ((40,480),(300,520),(800,520),(1050,480))]; M=Layer(1); q=Pen(M.c,35); bedp(q,1250,look=(-10,0),brow=1.4); return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,1000),seed=36,punch=(1.7,540,1000,1440),word_y=1560)
def S_chair():
    A,p=wallp(37,dark=.5); door(p,170,1160,200,460,nails=True); door(p,930,1160,200,460); M=Layer(1); q=Pen(M.c,38); q.shape([(200,1560),(210,800),(320,620),(760,620),(870,800),(880,1560)],'#3a5a8a',lw=14,hatch=30,rim='#a0c8ff'); me(q,540,800,1.35,(10,0),'worry',.9,arms=False,hands=None,eye=28); q.box(420,1240,30,300,WD,lw=10) if False else None; lampb(q,120,680); return Shot([A,M],(1,1.12,18,-18,0,0),focus=(540,840),seed=39,word_y=1480)
def S_none():
    A,p=wallp(40,dark=.5); p.box(330,280,420,420,NAV,lw=16,shade=None); p.oval(610,400,54,54,'#ece6f0',lw=8); p.line([(540,280),(540,700)],11); p.line([(330,490),(750,490)],11); p.box(860,200,150,360,WD,lw=12); p.oval(935,290,54,54,PJ,lw=9); p.line([(935,290),(935,250)],8); p.line([(935,290),(962,300)],8); M=Layer(1); q=Pen(M.c,41); lampb(q,130,840); return Shot([A,M],(1,1.12,-20,20,0,0),focus=(540,760),seed=42,punch=(1.5,540,560,1400),word_y=1480)
def S_relief(): A,p=wallp(43); M=Layer(1); q=Pen(M.c,44); bedp(q,1250,sleep=True,mouth='smirk',brow=0); lampb(q,60,760); return Shot([A,M],(1,1.14,0,0,0,0),focus=(540,1000),seed=45,word_y=1520)
def S_itch():
    A,p=wallp(46); M=Layer(1); q=Pen(M.c,47,lw=8); glow(M.c,200,400,700,LIT,.35); me(q,540,760,1.7,(0,14),'worry',1.4,arms=False,hands=None,eye=29); q.arm([(840,1290),(980,1560),(700,1400)],[200,170,120],PJ,lw=12); q.hand(700,1400,2.0,SK,1.5,1); q.line([(500,1300),(470,1380),(520,1440)],10); q.oval(520,1340,56,60,PJ,lw=8,shade=(-10,-10)); return Shot([A,M],(1,1.16,0,0,0,0),focus=(540,900),seed=48,word_y=1130)
def chest(seed,full,mv,wy=1480,open_=0,hand=False):
    A,p=bg(seed,PJ,.85); p.shape([(120,-260),(960,-260),(1010,600),(960,2200),(120,2200),(70,600)],SK,lw=15,shade=(40,0),hatch=16); [p.line(P,10) for P in ([(180,60),(360,120),(520,90)],[(900,60),(720,120),(560,90)],[(540,130),(544,300)])]; [p.line([(140+s*0,y),(300,y+70),(420,y+60)] if s==0 else [(940,y),(780,y+70),(660,y+60)],7,a=.6) for s in (0,1) for y in (1300,1440,1580)]; [p.box(x,-260,120,2600,PJ,lw=13,hatch=12) for x in (-60,1020)]; shadow(A.c,.45); M=Layer(1); q=Pen(M.c,seed+1)
    if full:
        glow(M.c,540,800,520,MNT,.3); q.shape([(330,460),(750,460),(770,1180),(310,1180)],'#7a4a34',lw=11,shade=None,hatch=20); door(q,540,1150,330,640,open_=open_)
        if open_: [q.arm([(560+k*30,820+k*50),(480+k*20,800+k*54),(410+k*10,850+k*54)],[34,30,16],'#cfd8d0',lw=9,shade=(4,4)) for k in range(4)]; [(q.oval(x,690,30,32,'#f6f3e6',lw=7,shade=(4,4)),q.oval(x,694,6,6,'#050505',lw=1,shade=None)) for x in (580,652)]
    else: q.oval(540,800,120,120,'#c0855e',lw=9,shade=(-14,-14)); q.oval(540,800,70,70,BR,lw=13,shade=(14,14),rim='#fff0b0'); q.oval(540,800,30,30,'#c08a2e',lw=7,shade=(-5,-5)); q.oval(540,930,16,20,BLK,lw=8,shade=None); q.shape([(532,940),(548,940),(556,980),(524,980)],BLK,lw=6,shade=None)
    return Shot([A,M],mv,focus=(540,820),seed=seed,word_y=wy)
def S_handle(): return chest(50,False,(1.2,1.5,0,0,0,0))
def S_chest():
    A,p=wallp(52); M=Layer(1); q=Pen(M.c,53,lw=8); me(q,540,560,1.5,(0,14),'shout',1.6,arms=False,hands=None,eye=30); q.shape([(420,860),(540,800),(660,860),(700,1400),(380,1400)],SK,lw=12,shade=(16,0)); q.shape([(420,860),(300,980),(320,1420),(400,1420)],'#ece6d6',lw=11,hatch=8); q.shape([(660,860),(780,980),(760,1420),(680,1420)],'#ece6d6',lw=11,hatch=8); door(q,540,1340,190,370); a=Shot([A,M],(1,1.08,0,0,0,0),focus=(540,900),seed=54,word_y=1560); return Swap(a,chest(55,True,(1.0,1.16,0,0,0,0)))
def S_end():
    a=chest(57,True,(1.05,1.12,0,0,0,0)); q=Pen(a.L[1].c,59); [q.line([(540+s*(230+k*34),700-k*20),(540+s*(270+k*44),670-k*36)],11,col='#ffffff') for s in (-1,1) for k in range(3)]; return Swap(a,chest(60,True,(1.1,1.5,0,0,0,0),open_=.55,wy=1480))
if __name__=='__main__': main(globals(),dict(ceil=.58,gone=.5,close=.76,chair=.8,itch=.82,relief=.85,handle=.8,row=.85,build=.9))
