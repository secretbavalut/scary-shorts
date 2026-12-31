from inkx import *
ICE='#8fb6cc'; ICE2='#cfe4ee'; NAV='#1a2c4c'; RED='#b8323a'; SW='#c8443c'; GOLD='#e8b04a'; WD='#6a4632'; SK='#e2b492'; LIT='#ffd98a'; WALL='#4c6a7c'
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,eye=26,**k):
    """big ginger-grey beard, round ears, red knitted sweater with a white snow band"""
    if body: p.coat(x,y+138*z,z,SW,lapel=False,pattern='knit',hands=k.pop('hands',SK),rim='#ffb0a0',**k); p.shape([(x-146*z,y+390*z),(x,y+410*z),(x+146*z,y+390*z),(x+146*z,y+470*z),(x,y+490*z),(x-146*z,y+470*z)],ICE2,lw=7*z,hatch=6); [p.line([(x+a*z,y+410*z),(x+(a+16)*z,y+460*z),(x+(a+32)*z,y+410*z)],7*z,col=SW) for a in range(-130,110,44)]; p.shape([(x-62*z,y+150*z),(x+62*z,y+150*z),(x+56*z,y+194*z),(x-56*z,y+194*z)],'#a8342e',lw=7*z,hatch=8)
    p.head(x,y,z,SK,'#5a5048','short',look,None,brow,eye=eye); p.shape([(x-92*z,y+4*z),(x-70*z,y+50*z),(x-34*z,y+58*z),(x,y+54*z),(x+34*z,y+58*z),(x+70*z,y+50*z),(x+92*z,y+4*z),(x+92*z,y+90*z),(x+56*z,y+164*z),(x,y+192*z),(x-56*z,y+164*z),(x-92*z,y+90*z)],'#6a5c50',lw=8*z,hatch=40,rim='#b0a090')
    if mouth=='o': p.oval(x,y+98*z,18*z,20*z,'#1c0a0a',lw=6*z,shade=None)
    elif mouth=='grit': p.teeth(x,y+94*z,80*z,30*z,z,curve=-8*z)
    else: p.line([(x-26*z,y+(100 if mouth=='worry' else 88)*z),(x,y+(92 if mouth=='worry' else 100)*z),(x+26*z,y+(100 if mouth=='worry' else 88)*z)],8*z)
def cottage(p,x,y,z,lit=False,man=False,smoke=False):
    """the house with the red door; x middle, y ground"""
    p.shape([(x-250*z,y-280*z),(x,y-520*z),(x+250*z,y-280*z)],'#4a3a4a',smooth_=False,lw=11*z,hatch=10); p.shape([(x-262*z,y-270*z),(x-130*z,y-420*z),(x,y-540*z),(x+130*z,y-420*z),(x+262*z,y-270*z),(x+190*z,y-300*z),(x+110*z,y-366*z),(x+40*z,y-410*z),(x-40*z,y-420*z),(x-120*z,y-350*z),(x-200*z,y-300*z)],'#eef6fa',lw=9*z,shade=(8*z,10*z)); p.box(x+110*z,y-560*z,60*z,130*z,'#8a5a4a',lw=9*z); p.box(x-210*z,y-284*z,420*z,284*z,'#d8c49a',lw=11*z,shade=(40*z,0),hatch=16)
    p.box(x-46*z,y-190*z,92*z,190*z,RED,lw=10*z,shade=(10*z,0)); p.oval(x+28*z,y-94*z,8*z,8*z,GOLD,lw=4*z)
    for s in (-1,1):
        L_=lit and s==1
        if L_: glow(p.c,x+s*128*z,y-160*z,260*z,LIT,.7)
        p.box(x+s*128*z-46*z,y-214*z,92*z,100*z,LIT if L_ else '#22304a',lw=9*z,shade=None)
        if L_ and man: p.shape([(x+92*z,y-116*z),(x+96*z,y-150*z),(x+118*z,y-162*z),(x+138*z,y-162*z),(x+160*z,y-150*z),(x+164*z,y-116*z)],'#1a1420',lw=3*z,shade=None,smooth_=False); p.oval(x+128*z,y-178*z,17*z,21*z,'#1a1420',lw=3*z,shade=None)
        p.line([(x+s*128*z,y-214*z),(x+s*128*z,y-114*z)],6*z,smooth_=False); p.line([(x+s*128*z-46*z,y-164*z),(x+s*128*z+46*z,y-164*z)],6*z,smooth_=False)
def pine(p,x,y,h): p.box(x-h*.05,y-h*.2,h*.1,h*.2,WD,lw=max(4,h*.02)); [p.shape([(x-h*w,y-h*b),(x,y-h*t),(x+h*w,y-h*b),(x+h*w*.4,y-h*(b-.03)),(x-h*w*.4,y-h*(b-.03))],'#2f5a50',lw=max(5,h*.022),hatch=6,shade=(h*.05,0),rim='#eef6fa') for w,b,t in ((.32,.16,.55),(.25,.4,.78),(.17,.62,1.0))]
def flakes(p,n,x0,x1,y0,y1,s=1): [p.oval(p.r.uniform(x0,x1),p.r.uniform(y0,y1),p.r.uniform(4,11)*s,p.r.uniform(4,11)*s,'#ffffff',lw=2,shade=None,outline=False) for _ in range(n)]
def globe(p,x,y,r,lit=False,man=False,fl=60,base=True):
    c=p.c
    if base: p.shape([(x-r*.82,y+r*.72),(x+r*.82,y+r*.72),(x+r*1.0,y+r*1.28),(x-r*1.0,y+r*1.28)],WD,smooth_=False,lw=r*.035,hatch=20,shade=(r*.12,r*.04),rim='#c99a72'); p.box(x-r*.42,y+r*.92,r*.84,r*.22,GOLD,lw=r*.025); plain(c,'HOME',x,y+r*1.09,r*.17,'#4a2a1a')
    def inn(c):
        vgrad(c,x-r,y-r,2*r,2*r,[(0,'#243c66',1),(.7,'#7fa6c4',1),(1,'#cfe4ee',1)]); [pine(p,x+a*r,y+r*.44,r*h) for a,h in ((-.66,.7),(.70,.6),(-.42,.5))]; p.shape([(x-r*1.1,y+r*.46),(x-r*.4,y+r*.36),(x+r*.3,y+r*.42),(x+r*1.1,y+r*.36),(x+r*1.1,y+r*1.2),(x-r*1.1,y+r*1.2)],'#eef6fa',lw=r*.03,shade=None,hatch=6); cottage(p,x+r*.06,y+r*.56,r/500,lit,man); flakes(p,fl,x-r,x+r,y-r,y+r*.8,r/400)
    p.oval(x,y,r,r,NAV,lw=r*.04,shade=(r*.10,r*.08),sa=.3,inner=inn); p.line([(x-r*.72,y-r*.2),(x-r*.62,y-r*.52),(x-r*.36,y-r*.74)],r*.07,col='#ffffff',a=.85); p.line([(x+r*.70,y+r*.34),(x+r*.62,y+r*.5)],r*.04,col='#ffffff',a=.6)
def room(seed,win=True,snow=False):
    L,p=bg(seed,WALL); c=L.c; [p.shape([(x,y),(x+24,y+34),(x,y+68),(x-24,y+34)],'#587a8e',lw=3,shade=None) for j,y in enumerate(range(-200,1200,130)) for x in range(-200+(j%2)*70,1340,140)]; p.box(-260,1200,1700,1100,WD,lw=12,hatch=30)
    if win: p.box(630,170,340,440,NAV,lw=17,shade=None,inner=lambda c:(vgrad(c,630,170,340,440,[(0,'#142440',1),(1,'#5a86a8',1)]),flakes(p,26,630,970,170,610))); p.line([(800,170),(800,610)],11); p.line([(630,390),(970,390)],11); [p.shape([(600+s*400,130),(700+s*200,130),(680+s*240,420),(600+s*400,680)],RED,lw=11,hatch=12) for s in (0,1)]
    shadow(c,.4); return L
def lamp(q,x,y): glow(q.c,x,y,760,LIT,.45); q.shape([(x-90,y+60),(x-54,y-70),(x+54,y-70),(x+90,y+60)],LIT,smooth_=False,lw=11,shade=(12,0)); q.box(x-9,y+60,18,240,GOLD,lw=8)
def S_globe():
    A=room(1); M=Layer(1); p=Pen(M.c,2); lamp(p,110,560); p.box(-260,1340,1700,900,'#7a5238',lw=14,hatch=30,rim='#d9a06a'); globe(p,540,860,400,True,True); return Shot([A,M],(1,1.16,14,-14,0,0),focus=(560,860),seed=1,punch=(2.0,650,940,1500),word_y=1560)
def S_shop():
    A,p=bg(3,'#3a4a6a'); [p.box(-260,y,1700,34,WD,lw=10,hatch=8) for y in (330,620,910)]
    for y in (330,620,910):
        for k,x in enumerate(range(-140,1240,170)):
            i=(k+y//290)%4; col=('#a8443a','#c9a24a','#5a8a7a','#8a6a9a')[i]
            if i==0: p.box(x-50,y-130,100,130,col,lw=9,hatch=6)
            elif i==1: p.oval(x,y-60,52,60,col,lw=9); p.oval(x,y-130,22,24,col,lw=8)
            elif i==2: p.shape([(x-34,y),(x-52,y-80),(x-18,y-170),(x+18,y-170),(x+52,y-80),(x+34,y)],col,lw=9,hatch=6)
            else: globe(p,x,y-94,66,fl=8)
    shadow(A.c,.45); M=Layer(1); q=Pen(M.c,4); lamp(q,900,420); x,y,z=500,760,1.45; q.coat(x,y+138*z,z,'#4a5a4a',tie=GOLD,arms=False,hands=None,neck='#c9b0a0',rim='#c0e0b0'); q.head(x,y,z,'#d9c4b4','#d8d8d4','bald',(4,6),None,-.3,age=2,eye=23); [q.shape([(x+i*74*z,y-90*z),(x+i*130*z,y-110*z),(x+i*126*z,y+10*z),(x+i*92*z,y+30*z)],'#e4e4e0',lw=7*z,hatch=8) for i in (-1,1)]; q.teeth(x,y+88*z,110*z,22*z,z,n=9,curve=20*z); q.box(-260,1450,1700,800,WD,lw=14,hatch=30,rim='#c99a72'); globe(q,740,1180,180,fl=20); q.arm([(640,1120),(560,1330),(640,1320)],[130,110,80],'#4a5a4a',lw=11); q.hand(600,1290,1.5,'#d9c4b4',-1.4,1); at(q,180,1180,-.12,1,lambda:(q.box(-150,-90,300,180,'#ece4c8',lw=11),plain(M.c,'CLOSING',0,-10,58,RED),plain(M.c,'DOWN',0,60,58,RED))); return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,820),seed=5,word_y=1620)
def inside(seed,lit=False,man=False,z=1.35,mv=(1,1.15,0,0,0,0),punch=None,wy=1480,night=True):
    A,p=bg(seed,NAV,.6); vgrad(A.c,-B,-B,LW,LH,[(0,'#142440',1),(.55,'#5a86a8',1),(1,'#cfe4ee',1)]); [pine(p,x,1080,h) for x,h in ((40,620),(1000,560),(260,420),(880,400))]; M=Layer(1); q=Pen(M.c,seed+1); q.shape([(-260,1110),(200,1060),(700,1090),(1340,1050),(1340,2200),(-260,2200)],'#dcebf4',lw=13,hatch=30,shade=None); cottage(q,540,1220,z,lit,man); flakes(q,70,-200,1280,-200,1900,1.3); F=Layer(1.3); f=Pen(F.c,seed+2); f.line([(-40,1500),(-110,900),(40,300),(330,-60)],46,col='#ffffff',a=.35); f.line([(60,1200),(20,900),(90,560)],24,col='#ffffff',a=.4); return Shot([A,M,F],mv,focus=(540,940),seed=seed,punch=punch,word_y=wy)
def S_house(): return inside(6,mv=(1,1.2,0,0,0,0))
def S_mine():
    A,p=bg(9,NAV,.6); vgrad(A.c,-B,-B,LW,LH,[(0,'#142440',1),(1,'#4a7090',1)]); p.lamp(960,560,700,1.0); p.box(-260,1200,1700,1000,'#c4d6e2',lw=11,shade=None,hatch=20); M=Layer(1); q=Pen(M.c,10); cottage(q,480,1220,1.3); [q.box(x,1130,34,170,'#eef0ea',lw=8) for x in range(-120,1240,90) if not 380<x<580]; q.box(740,1090,120,80,'#4a6a9a',lw=9); q.box(792,1170,18,130,WD,lw=7); a=Shot([A,M],(1,1.06,0,0,0,0),focus=(480,940),seed=11,word_y=1480)
    b=Shot([A,M],(1.06,1.12,0,0,0,0),focus=(480,940),seed=11); F=Layer(1.25); f=Pen(F.c,12); globe(f,760,1380,270,fl=30); f.arm([(1240,2100),(1100,1800),(960,1660)],[240,190,130],SW,lw=13,hatch=12,rim='#ffb0a0'); f.hand(950,1660,2.0,SK,2.0,1); b.L=b.L+[F]; b.wy=880; return Swap(a,b)
def S_light(): return inside(13,True,z=1.5,mv=(1.05,1.35,0,0,0,0))
def S_walk(): s=inside(16,True,True,z=2.2,mv=(1.02,1.2,30,-30,0,0),wy=1500); return s
def S_glass():
    A=room(19); M=Layer(1); q=Pen(M.c,20); lamp(q,90,520); me(q,560,800,1.55,(0,9),'worry',.4,arms=False,hands=None); q.oval(590,800,176,176,'#c9a24a',lw=14,shade=(12,12)); 
    def inn(c): rect(c,300,500,600,600,SK); q.oval(590,800,120,126,'#f6f3e6',lw=13,shade=(14,14),sa=.25); q.oval(596,820,46,46,'#5a7a9a',lw=9); q.oval(596,820,20,20,'#050505',lw=2,shade=None); q.line([(460,690),(590,640),(720,690)],24,col='#5a5048')
    q.oval(590,800,148,148,SK,lw=9,inner=inn,shade=None); q.line([(490,720),(530,680)],16,col='#ffffff',a=.8); q.arm([(700,930),(760,1040),(800,1130)],[40,46,46],WD,lw=11); q.arm([(620,1500),(860,1420),(810,1150)],[190,150,110],SW,lw=12,rim='#ffb0a0'); q.hand(806,1170,1.6,SK,math.pi,1); return Shot([A,M],(1,1.15,0,0,0,0),focus=(560,820),seed=21,word_y=1560)
def lensview(seed,draw,mv=(1,1.12,0,0,0,0),punch=None,wy=1520):
    A,p=bg(seed,'#1a2030'); shadow(A.c,.6); M=Layer(1); q=Pen(M.c,seed+1)
    def inn(c): vgrad(c,0,200,1080,1200,[(0,'#4c6a7c',1),(1,'#6a8a9c',1)]); draw(q,c); flakes(q,26,60,1020,300,1300,1.4)
    q.arm([(780,1190),(920,1480),(1060,1800)],[80,96,100],WD,lw=15,hatch=8); q.oval(540,780,560,560,GOLD,lw=17,shade=(24,24)); q.oval(540,780,490,490,WALL,lw=15,shade=None,inner=inn); q.line([(170,640),(230,470),(350,370)],34,col='#ffffff',a=.6); return Shot([A,M],mv,focus=(540,780),seed=seed,punch=punch,word_y=wy)
def chair(q,x,y,z): q.shape([(x-190*z,y+420*z),(x-200*z,y-40*z),(x-110*z,y-170*z),(x+110*z,y-170*z),(x+200*z,y-40*z),(x+190*z,y+420*z)],'#3f7a6a',lw=12*z,hatch=20,rim='#a0e0c8')
def S_coat():
    def d(q,c): lamp(q,220,560); chair(q,560,820,1.1); me(q,560,760,.92,(0,0),'worry',.6,h=520)
    return lensview(22,d,punch=(1.7,560,1000,1500))
def S_hold():
    def d(q,c): lamp(q,220,560); chair(q,560,800,1.1); me(q,560,660,.95,(0,12),'worry',.6,arms=False,hands=None,h=640); globe(q,560,1030,110,fl=14); [(q.arm([(560+s*150,900),(560+s*200,1080),(560+s*110,1100)],[100,84,60],SW,lw=9),q.hand(560+s*128,1090,1.0,SK,s*1.2,s)) for s in (-1,1)]
    return lensview(24,d,(1.03,1.15,0,0,0,0),(2.0,560,1010,1480))
def S_wave():
    def d(q,c): lamp(q,220,560); chair(q,560,840,1.1); me(q,560,740,.95,(0,0),'o',1.3,arms=False,hands=None,h=640); q.arm([(690,960),(820,960),(810,760)],[100,84,64],SW,lw=9); q.hand(810,770,1.1,SK,math.pi,1)
    s=lensview(26,d,(1.04,1.18,0,0,0,0),wy=1240); F=Layer(1.3); f=Pen(F.c,28); f.arm([(-120,2200),(60,1800),(160,1500)],[320,260,180],SW,lw=14,hatch=14,rim='#ffb0a0'); f.hand(160,1520,2.9,SK,math.pi,-1); s.L.append(F); return s
def S_phone():
    A=room(29,False); M=Layer(1); q=Pen(M.c,30); q.box(300,200,480,1080,'#3a2a34',lw=16); q.box(345,245,390,1030,RED,lw=13,hatch=20,shade=(20,0)); q.oval(690,760,28,28,GOLD,lw=9); bareback(q,520,1080,1.25,SK,'#5a5048',SW,pattern='knit'); a=Shot([A,M],(1,1.18,0,0,0,0),focus=(540,800),seed=31,sway=15,word_y=960)
    C,p=bg(32,RED,.9); [p.box(x,y,430,620,'#a02a32',lw=13,shade=(14,14),hatch=12) for x in (-120,) for y in (-200,560,1320)]; shadow(C.c,.5); D=Layer(1); q=Pen(D.c,33); q.oval(740,820,120,120,GOLD,lw=15,shade=(22,22)); q.arm([(-200,1700),(200,1300),(520,960)],[280,220,150],SW,lw=13,hatch=14,rim='#ffb0a0'); q.hand(540,950,2.6,SK,-2.0,1); [q.line([(870+k*30,700-k*20),(920+k*34,680-k*24)],10,col='#ffffff') for k in range(3)]; return Swap(a,Shot([C,D],(1.03,1.16,0,0,0,0),focus=(640,820),seed=34,sway=12,word_y=1440))
def winview(seed,mv,glassy=False,dark=False,hand=False,wy=1560,punch=None):
    A,p=bg(seed,NAV,.55); c=A.c; vgrad(c,-B,-B,LW,LH,[(0,'#142440',1),(.6,'#6a96b4',1),(1,'#e4f0f6',1)]) if not dark else vgrad(c,-B,-B,LW,LH,[(0,'#04060c',1),(.6,'#16243a',1),(1,'#5a7486',1)])
    if glassy: [p.line([(540+math.cos(t)*r,1100-math.sin(t)*r*1.15) for t in np.linspace(.12,3.02,20)],w,col='#ffffff',a=a) for r,w,a in ((860,20,.55),(800,8,.4),(620,6,.2))]; p.line([(40,760),(110,440),(300,190)],60,col='#ffffff',a=.4); p.oval(760,520,250,190,'#d9a06a',lw=.1,outline=False,shade=None) if False else None
    if hand:
        for x0,y0,x1,y1,w in ((-260,-100,200,620,190),(120,-300,400,560,200),(480,-300,600,540,205),(860,-300,800,590,195),(1340,420,900,900,185)): p.arm([(x0,y0),((x0+x1)/2+30,(y0+y1)/2),(x1,y1)],[w*1.1,w,w*.72],'#c98f6e',lw=17,shade=(30,10),hatch=20,rim='#ffe0c8'); a=math.atan2(y1-y0,x1-x0); at(p,x1,y1,a-math.pi/2,1,lambda:p.shape([(-44,-70),(44,-70),(46,0),(0,34),(-46,0)],'#ffe4d4',lw=10,shade=(8,0)))
    p.shape([(-260,1130),(200,1060),(640,1110),(1340,1040),(1340,2200),(-260,2200)],'#dcebf4' if not dark else '#7f98a8',lw=13,hatch=30,shade=None); [pine(p,x,1150,h) for x,h in ((90,420),(930,380))]; flakes(p,50,-200,1280,0,1500,1.3); F=Layer(1.2); f=Pen(F.c,seed+1); [f.box(*b,WD,lw=15,hatch=14,rim='#c99a72') for b in ((-260,-260,330,2600),(1010,-260,330,2600),(-260,-260,1700,340),(-260,1440,1700,150),(515,60,50,1400),(60,700,960,44))]; f.box(-260,1590,1700,800,WALL,lw=13,hatch=10); return Shot([A,F],mv,focus=(540,820),seed=seed,word_y=wy,punch=punch)
def S_road(): 
    s=winview(35,(1,1.1,0,0,0,0)); f=Pen(s.L[1].c,37); bareback(f,540,1500,1.2,SK,'#5a5048',SW,pattern='knit'); s.wy=1300; s.pu=(1.5,540,940,1330); return s
def S_wall(): return Swap(winview(38,(1.1,1.2,0,0,0,0)),winview(40,(1.25,1.5,0,0,0,0),True,wy=1300))
def S_dark():
    A=room(42,False); A2=Layer(1); q=Pen(A2.c,43,lw=8); rect(q.c,-B,-B,LW,LH,'#0a1020',.45); glow(q.c,540,1500,800,LIT,.3); me(q,540,860,1.9,(0,-14),'o',1.5,arms=False,hands=None,eye=30); return Shot([A,A2],(1,1.14,0,0,0,0),focus=(540,840),seed=44,word_y=1500)
def S_fing(): return Swap(winview(45,(1,1.08,0,0,0,0),True,True),winview(47,(1.02,1.24,0,0,0,0),True,True,True))
def S_shake():
    A=room(49); M=Layer(1); q=Pen(M.c,50); at(q,150,560,.4,1,lambda:lamp(q,0,0)); at(q,540,840,-.16,1,lambda:me(q,0,0,1.35,(6,-6),'grit',1.4)); [at(q,x,y,a,1,lambda:q.box(-60,-80,120,160,col,lw=10,hatch=6)) for x,y,a,col in ((900,900,.6,GOLD),(180,1180,-.7,'#5a8a7a'),(960,1300,1.1,'#8a6a9a'))]; [q.line([(x,y),(x+60,y-14)],10) for x,y in ((60,800),(1000,700),(80,1420),(960,1500))]; return Shot([A,M],(1.08,1.16,-50,50,14,-14),focus=(540,840),seed=51,sway=46,word_y=1520)
def S_end():
    A=room(52,False); M=Layer(1); q=Pen(M.c,53); lamp(q,130,560); chair(q,600,950,1.5); me(q,600,840,1.35,(0,-13),'o',1.5,arms=False,hands=None,eye=29); flakes(q,70,-200,1280,-200,1900,1.6); a=Shot([A,M],(1,1.08,0,0,0,0),focus=(580,860),seed=54,word_y=1500)
    C,p=bg(55,'#c98f6e',.7); c=C.c; [p.line([(p.r.uniform(-260,1340),y),(p.r.uniform(-200,1300),y+50)],7,a=.4) for y in range(-240,2100,90)]; bige=lambda X:(p.oval(X,360,330,320,'#f6f1e2',lw=20,shade=(26,26),sa=.25),p.oval(X,470,140,140,'#5a7a9a',lw=14,shade=(12,12)),p.oval(X,470,60,60,'#050505',lw=3,shade=None),p.line([(X-340,60),(X,-40),(X+340,60)],60,col='#5a5048')); bige(150); bige(930); p.shape([(-260,900),(0,800),(200,960),(540,900),(880,960),(1080,800),(1340,900),(1340,2200),(-260,2200)],'#6a5c50',lw=18,hatch=200,rim='#b0a090'); shadow(c,.35)
    D=Layer(1); q=Pen(D.c,56); globe(q,540,1230,390,True,True,fl=130); [(q.arm([(540+s*760,1900),(540+s*560,1500),(540+s*400,1380)],[300,260,170],SK,lw=15,shade=(18,10)),[q.arm([(540+s*430,1330+k*76),(540+s*330,1300+k*80),(540+s*250,1330+k*80)],[84,80,56],SK,lw=12,shade=(6,8)) for k in range(4)]) for s in (-1,1)]; return Swap(a,Shot([C,D],(1.0,1.22,0,0,0,0),focus=(540,900),seed=57,sway=16,word_y=770,grade=.78))
if __name__=='__main__': main(globals(),dict(globe=.92,house=.76,mine=.82,light=.78,walk=.76,road=.86,wall=.82,shake=.85,end=.92))
