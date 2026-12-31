from inkx import *
STO='#7c7f8e'; ROSE='#a8586e'; NAV='#241c3c'; TUR='#4fd0c0'; COAT='#c08a2e'; GR='#3c5548'; SK='#dba585'; DOG='#a8703c'; LIT='#ffe0a0'; WD='#6a4630'
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,eye=26,**k):
    """long pale hair tied back, goatee, mustard duffel coat with toggles, turquoise scarf"""
    if body: p.coat(x,y+138*z,z,COAT,lapel=False,hands=k.pop('hands',SK),rim='#ffe0a0',**k); p.line([(x,y+220*z),(x+3*z,y+900*z)],7*z); [(p.line([(x-44*z,y+(310+j*120)*z),(x+44*z,y+(310+j*120)*z)],7*z,taper=False),p.oval(x+30*z,y+(310+j*120)*z,20*z,10*z,'#efe2c0',lw=5*z)) for j in range(4)]
    if body: p.shape([(x-96*z,y+150*z),(x,y+176*z),(x+96*z,y+150*z),(x+104*z,y+212*z),(x,y+244*z),(x-104*z,y+212*z)],'#2f8a84',lw=8*z,hatch=14,rim='#a0f0e4')
    p.head(x,y,z,SK,'#c9b88a','short',look,None,brow,eye=eye)
    if mouth=='worry': p.line([(x-28*z,y+92*z),(x,y+82*z),(x+28*z,y+92*z)],7*z)
    if mouth=='smile': p.line([(x-34*z,y+80*z),(x,y+96*z),(x+34*z,y+80*z)],7*z)
    if mouth=='shout': p.teeth(x,y+88*z,76*z,64*z,z,open_=1,n=6)
    if mouth=='many': p.teeth(x,y+84*z,150*z,30*z,z,col='#fbf6e2',n=17,curve=26*z); [p.line([(x+s*78*z,y+44*z),(x+s*92*z,y+64*z),(x+s*88*z,y+90*z)],5*z) for s in (-1,1)]
    p.shape([(x-24*z,y+116*z),(x+24*z,y+116*z),(x+18*z,y+160*z),(x,y+186*z),(x-18*z,y+160*z)],'#b0a070',lw=6*z,hatch=8)
def tooth(p,x,y,w,h,col='#fbf6e2',lw=5): p.shape([(x-w/2,y),(x+w/2,y),(x+w*.2,y+h*.8),(x,y+h),(x-w*.2,y+h*.8)],col,lw=lw,shade=(w*.15,0),smooth_=False)
def dog(p,x,y,z,young=True,mouth='shut',look=(0,0),wag=False,body=True):
    """sitting dog from the front; y = eye line"""
    col=DOG if young else '#8f8274'; dk='#7a4a26' if young else '#6e6458'
    if body:
        p.arm([(x+110*z,y+520*z),(x+240*z,y+470*z),(x+270*z,y+330*z)],[60*z,46*z,18*z],col,lw=9*z,rim='#ffd0a0')
        if wag: [p.line([(x+(300+k*24)*z,y+(330-k*10)*z),(x+(320+k*26)*z,y+(400-k*8)*z)],7*z) for k in range(2)]
        p.shape([(x-90*z,y+120*z),(x-150*z,y+330*z),(x-170*z,y+580*z),(x+170*z,y+580*z),(x+150*z,y+330*z),(x+90*z,y+120*z)],col,lw=10*z,hatch=34,shade=(34*z,8*z),rim='#ffd0a0'); p.shape([(x-56*z,y+160*z),(x+56*z,y+160*z),(x+50*z,y+440*z),(x,y+490*z),(x-50*z,y+440*z)],'#ecdcc0',lw=7*z,hatch=14)
        for s in (-1,1): p.arm([(x+s*70*z,y+300*z),(x+s*76*z,y+450*z),(x+s*80*z,y+570*z)],[80*z,64*z,60*z],col,lw=9*z,shade=(12*z,0)); p.oval(x+s*86*z,y+590*z,52*z,28*z,'#ecdcc0',lw=8*z); [p.line([(x+s*86*z+a*z,y+586*z),(x+s*86*z+a*z,y+606*z)],5*z) for a in (-14,14)]
    for s in (-1,1): p.shape([(x+s*70*z,y-110*z),(x+s*130*z,y-120*z),(x+s*178*z,y-20*z),(x+s*168*z,y+90*z),(x+s*120*z,y+70*z),(x+s*96*z,y-20*z)],dk,lw=9*z,hatch=12,rim='#ffd0a0')
    p.shape([(x-104*z,y-40*z),(x-84*z,y-116*z),(x,y-146*z),(x+84*z,y-116*z),(x+104*z,y-40*z),(x+92*z,y+60*z),(x+60*z,y+140*z),(x-60*z,y+140*z),(x-92*z,y+60*z)],col,lw=10*z,hatch=20,shade=(26*z,8*z),rim='#ffd0a0'); p.shape([(x-18*z,y-140*z),(x+18*z,y-140*z),(x+22*z,y-20*z),(x+70*z,y+60*z),(x+64*z,y+140*z),(x-64*z,y+140*z),(x-70*z,y+60*z),(x-22*z,y-20*z)],'#ecdcc0' if young else '#cfc8ba',lw=7*z,shade=None)
    p.eyes(x,y-10*z,z,look,r=27 if young else 22,gap=50,pr=5,lid=0 if young else .35); p.shape([(x-34*z,y+42*z),(x+34*z,y+42*z),(x+14*z,y+74*z),(x-14*z,y+74*z)],'#1a1218',lw=7*z)
    if mouth=='shut': p.line([(x,y+74*z),(x,y+96*z),(x-40*z,y+116*z)],7*z); p.line([(x,y+96*z),(x+40*z,y+116*z)],7*z)
    if mouth=='teeth':
        p.shape([(x-96*z,y+84*z),(x,y+98*z),(x+96*z,y+84*z),(x+84*z,y+160*z),(x,y+196*z),(x-84*z,y+160*z)],'#3a0c14',lw=9*z,shade=None); [tooth(p,x+a*z,y+(90+4*(1-abs(a)/90))*z,14*z,34*z,lw=3.4*z) for a in range(-84,90,14)]; [tooth(p,x+a*z,y+(180-abs(a)*.2)*z,13*z,-32*z,lw=3.4*z) for a in range(-70,76,14)]; [tooth(p,x+a*z,y+128*z,10*z,20*z,lw=3*z) for a in range(-56,60,14)]
    if mouth=='bark': p.oval(x,y+120*z,38*z,36*z,'#3a0c14',lw=8*z,shade=None); p.oval(x,y+138*z,22*z,16*z,'#c85a6a',lw=5*z)
def garden(seed,hor=1000,moon=(850,200)):
    L=Layer(.6); p=Pen(L.c,seed); c=L.c; p.sky(NAV,ROSE,hor=hor,clouds=7,tint='#5a3452',stars=30)
    if moon: glow(c,*moon,330,'#ffe6d0',.4); p.oval(*moon,74,74,'#f6dcc4',lw=8,shade=(20,8))
    baretree(p,60,hor+40,900,.1,'#2a1c2c'); p.house(690,hor-190,280,210,'#6a4a62','#2a1c30'); [p.box(x,hor-110,40,150,'#4a3440',lw=8) for x in range(-240,660,64)]; vgrad(c,-B,hor,LW,LH,[(0,GR,1),(.4,'#28382f',1),(1,'#151d1a',1)]); p.line([(-B,hor),(W+B,hor+4)],9); [p.grass(-B,W+B,hor+50+k*90,34,34+k*8) for k in range(7)]; return L
def well(p,x,y,z,g=.5,roof=True):
    """x middle, y rim"""
    c=p.c; g and glow(c,x,y-60*z,560*z,TUR,g)
    if roof: [p.box(x+s*190*z-18*z,y-520*z,36*z,520*z,WD,lw=9*z,hatch=8) for s in (-1,1)]; p.box(x-210*z,y-330*z,420*z,34*z,WD,lw=9*z); p.shape([(x-290*z,y-490*z),(x-60*z,y-680*z),(x+60*z,y-680*z),(x+290*z,y-490*z)],'#4a2c34',smooth_=False,lw=11*z,hatch=26,rim='#d08a9a'); p.line([(x,y-300*z),(x,y-150*z)],10*z,col='#c9a56a',taper=False); p.shape([(x-50*z,y-150*z),(x+50*z,y-150*z),(x+38*z,y-60*z),(x-38*z,y-60*z)],WD,smooth_=False,lw=9*z,hatch=6)
    p.box(x-230*z,y,460*z,300*z,STO,lw=12*z,shade=(50*z,0))
    for j in range(4):
        for i in range(5): X=x+(-230+i*98-(j%2)*46)*z; a=max(X,x-226*z); b=min(X+92*z,x+226*z); b-a>14*z and p.shape([(a,y+(12+j*72)*z),(b,y+(12+j*72)*z),(b,y+(74+j*72)*z),(a,y+(74+j*72)*z)],('#868a9a','#6e7182','#9498a6')[(i+j)%3],smooth_=False,lw=7*z,hatch=4,shade=(8*z,8*z))
    p.oval(x,y,250*z,64*z,'#9a9eae',lw=12*z,shade=(0,10*z),hatch=10); p.oval(x,y,196*z,42*z,'#0c1a20',lw=9*z,shade=None); g and glow(c,x,y,170*z,TUR,g*.9)
def grassbg(seed): L,p=bg(seed,GR,.85); [p.grass(-B,W+B,-150+k*170,50,90) for k in range(14)]; shadow(L.c,.55); return L
def S_well(): A=garden(1); M=Layer(1); p=Pen(M.c,2); well(p,540,1050,1.25,.7); F=Layer(1.35); f=Pen(F.c,3); f.grass(-200,1300,1980,60,200,'#0e1614'); return Shot([A,M,F],(1,1.14,16,-16,0,0),focus=(540,900),seed=1,punch=(1.7,540,1010,1480),word_y=1540)
def S_coin():
    A=grassbg(4); M=Layer(1); q=Pen(M.c,5); q.shape([(-260,1050),(300,960),(800,970),(1340,1060),(1340,2200),(-260,2200)],STO,lw=15,hatch=70,shade=(0,-30)); glow(M.c,540,780,520,TUR,.4)
    for x,y,a in ((370,780,-.1),(700,760,.12)): at(q,x,y,a,1,lambda:(q.oval(0,0,180,180,'#e0ac3a',lw=14,shade=(18,18),rim='#fff2b0'),q.oval(0,0,140,140,'#c9922a',lw=7,shade=(-8,-8)),plain(M.c,'1',0,56,170,'#7a4a10')))
    [q.shape([(x,y),(x+14,y+34),(x,y+50),(x-14,y+34)],TUR,lw=6,shade=None) for x,y in ((300,970),(420,1000),(660,970),(770,980))]; return Shot([A,M],(1,1.13,0,0,0,0),focus=(540,800),seed=6,word_y=1430)
def clock(q,x,y,z,back=False):
    q.shape([(x-250*z,y+330*z),(x-230*z,y-100*z),(x-130*z,y-270*z),(x,y-310*z),(x+130*z,y-270*z),(x+230*z,y-100*z),(x+250*z,y+330*z)],WD,lw=14*z,hatch=26,shade=(34*z,8*z),rim='#d9a06a'); q.oval(x,y,190*z,190*z,'#efe6cc',lw=12*z,shade=(14*z,14*z))
    for k in range(12): a=k*math.pi/6; q.line([(x+math.sin(a)*150*z,y-math.cos(a)*150*z),(x+math.sin(a)*176*z,y-math.cos(a)*176*z)],(13 if k%3==0 else 7)*z,smooth_=False,taper=False)
    for a,l,w in ((-.9,95,18),(.5,140,11)): q.line([(x,y),(x+math.sin(a)*l*z,y-math.cos(a)*l*z)],w*z,smooth_=False,taper=False)
    q.oval(x,y,14*z,14*z,ROSE,lw=5*z)
    if back: q.line([(x+math.sin(a)*235*z,y-math.cos(a)*235*z) for a in np.linspace(1.3,-1.2,12)],18*z,col=TUR,taper=False); a=-1.2; X,Y=x+math.sin(a)*235*z,y-math.cos(a)*235*z; q.shape([(X-50*z,Y-24*z),(X+44*z,Y-34*z),(X-14*z,Y+56*z)],TUR,lw=8*z,smooth_=False,shade=None)
def S_clock(): A=garden(7,960); M=Layer(1); q=Pen(M.c,8); q.oval(540,1330,460,110,'#9a9eae',lw=14,hatch=20); glow(M.c,540,900,600,TUR,.3); clock(q,540,940,1.15); [q.shape([(x,y),(x+14,y+34),(x,y+50),(x-14,y+34)],TUR,lw=6,shade=None) for x,y in ((300,1290),(420,1330),(690,1300),(800,1260))]; return Shot([A,M],(1,1.13,0,0,0,0),focus=(540,920),seed=9,word_y=1540)
def S_ticks():
    A,p=bg(10,NAV); shadow(A.c,.5); M=Layer(1); q=Pen(M.c,11); glow(M.c,540,760,800,TUR,.3); clock(q,540,780,2.0,True); return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,780),seed=12,punch=(1.5,470,640,1450),word_y=1540)
def S_friend():
    A=garden(13,1050,(180,220)); M=Layer(1); q=Pen(M.c,14); well(q,960,1050,.9,.5); x,y,z=440,760,1.5; q.coat(x,y+138*z,z,'#6a3a7a',lapel=False,pattern='stripe',arms=False,hands=None,neck='#5a3826',rim='#e0a0f0'); q.head(x,y,z,'#7a4e34','#1a1216','short',(6,1),None,-.2,eye=24); q.teeth(x,y+86*z,104*z,40*z,z,n=8,curve=26*z); [(q.arm([(x+s*150*z,1130),(x+s*230*z,1230),(x+s*200*z,960)],[140,120,92],'#6a3a7a',lw=11,rim='#e0a0f0'),q.hand(x+s*200*z,970,1.5,'#7a4e34',math.pi+s*.3,-s)) for s in (-1,1)]; return Shot([A,M],(1,1.13,0,0,0,0),focus=(460,800),seed=15,word_y=1440)
def S_dog():
    A=garden(16); M=Layer(1); q=Pen(M.c,17); well(q,540,1150,1.3,.6); at(q,540,960,math.pi-.25,1.0,lambda:dog(q,0,0,.62,False,'bark',body=True)) if False else at(q,520,900,.5,1,lambda:dog(q,0,0,.8,False,'bark',(0,8))); q.shape([(230,1150),(330,1190),(540,1204),(750,1190),(850,1150),(850,1230),(230,1230)],'#9a9eae',lw=11,shade=None,hatch=6); [q.box(x,1210,98,80,c_,lw=9,hatch=4) for x,c_ in ((236,'#868a9a'),(338,'#6e7182'),(440,'#9498a6'),(542,'#868a9a'),(644,'#6e7182'),(746,'#9498a6'))]; [q.line([(x,y),(x+dx,y-90)],11) for x,y,dx in ((330,760,-16),(760,800,16),(420,680,-6))]; return Shot([A,M],(1,1.14,0,0,-20,20),focus=(540,960),seed=18,word_y=1560)
def S_back(): A=garden(19); M=Layer(1); q=Pen(M.c,20); well(q,900,1000,.75,.6); q.oval(450,1420,320,50,'#1a2820',lw=6,shade=None,outline=False); dog(q,440,830,1.0,True,'shut',(2,0),True); return Shot([A,M],(1,1.14,14,-14,0,0),focus=(460,940),seed=21,word_y=1590)
def S_teeth():
    A=garden(22,1100); M=Layer(1); q=Pen(M.c,23); dog(q,540,780,1.25,True,'shut',(0,0),True); a=Shot([A,M],(1,1.08,0,0,0,0),focus=(540,860),seed=24,sway=12,word_y=1690)
    A=garden(22,1300); M=Layer(1); q=Pen(M.c,25); dog(q,540,700,3.1,True,'teeth',(0,0),body=False); return Swap(a,Shot([A,M],(1,1.2,0,0,0,0),focus=(540,900),seed=26,word_y=1500))
def S_eat():
    A,p=bg(27,'#5a3c58'); [p.line([(x,-260),(x,1150)],24,a=.2,smooth_=False,taper=False) for x in range(-240,1340,110)]; p.box(640,180,300,400,NAV,lw=15,shade=None); p.oval(820,300,44,44,'#f6dcc4',lw=7); p.line([(790,180),(790,580)],10); p.box(-260,1150,1700,1100,WD,lw=12,hatch=30); shadow(A.c,.4); M=Layer(1); q=Pen(M.c,28); dog(q,460,760,1.1,True,'shut',(0,0)); q.shape([(660,1380),(960,1380),(1000,1500),(620,1500)],ROSE,smooth_=False,lw=13,hatch=10); q.oval(810,1380,150,34,'#7a4a26',lw=10,hatch=16); [q.oval(810+a,1366+b,26,20,'#a8703c',lw=6) for a,b in ((-80,6),(-30,-10),(30,-6),(80,6),(0,-22))]; plain(M.c,'BISCUIT',810,1466,54); [q.line(P,3,col='#f4f4f0',a=.8) for P in ([(700,1390),(740,1320),(660,1300)],[(920,1390),(890,1310),(970,1290)])]; return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,900),seed=29,word_y=1640)
def S_stare(): A=garden(30,960,(540,200)); M=Layer(1); q=Pen(M.c,31); well(q,640,1060,1.15,.9); x,y=270,1010; q.shape([(170,1010),(130,1220),(120,1420),(420,1420),(400,1200),(350,1020)],DOG,lw=11,hatch=40,shade=(24,8),rim=TUR); q.arm([(140,1400),(40,1390),(10,1290)],[50,40,16],DOG,lw=9); q.oval(270,960,104,96,DOG,lw=11,hatch=20,rim=TUR); [q.shape([(270+s*60,890),(270+s*120,880),(270+s*140,1000),(270+s*96,1040)],'#7a4a26',lw=9,hatch=8) for s in (-1,1)]; return Shot([A,M],(1,1.16,0,0,0,0),focus=(480,980),seed=32,word_y=1600)
def S_bark():
    A,p=bg(33,'#3a2c54'); p.box(150,140,780,860,NAV,lw=20,shade=None); vgrad(A.c,160,150,760,840,[(0,NAV,1),(1,ROSE,1)]); q=p; q.box(160,820,760,170,GR,lw=9,shade=None); well(q,560,820,.62,.95); p.line([(540,140),(540,1000)],16) if False else None; p.box(110,980,860,60,WD,lw=13); shadow(A.c,.4); M=Layer(1); q=Pen(M.c,34); q.shape([(-260,1230),(200,1140),(540,1170),(880,1140),(1340,1230),(1340,2200),(-260,2200)],'#2f8a84',lw=14,hatch=80,rim='#a0f0e4',shade=(0,-20)); bareback(q,300,1130,1.05,SK,'#c9b88a','#8a6a9a',arms=False); return Shot([A,M],(1,1.1,0,0,0,0),focus=(540,820),seed=35,punch=(1.9,560,760,1430),word_y=1560)
def S_light():
    A,p=bg(36,NAV); p.sky(NAV,ROSE,hor=1500,clouds=5,tint='#5a3452'); M=Layer(1); q=Pen(M.c,37); glow(M.c,540,1300,900,TUR,.5); me(q,540,680,1.6,(0,14),'worry',1.2,arms=False,hands=None,eye=28); q.shape([(-260,1330),(100,1220),(540,1190),(980,1220),(1340,1330),(1340,2200),(-260,2200)],'#0c1a20',lw=16,shade=None); [q.shape([(x,1200+abs(x-540)*.12),(x+150,1195+abs(x-390)*.12),(x+150,1330+abs(x-390)*.12),(x,1335+abs(x-540)*.12)],c_,smooth_=False,lw=12,hatch=8,shade=(10,12)) for x,c_ in zip(range(-210,1290,152),['#868a9a','#6e7182','#9498a6']*4)]; q.arm([(760,1130),(900,1200),(800,1250)],[150,130,100],COAT,lw=12,rim='#ffe0a0'); q.box(700,1180,86,230,'#3a3d4c',lw=12,rim='#ffffff'); q.shape([(684,1410),(802,1410),(830,1490),(656,1490)],'#3a3d4c',lw=12,smooth_=False); q.hand(800,1240,1.7,SK,1.4,1); M.c.move_to(660,1490); M.c.line_to(826,1490); M.c.line_to(1160,2200); M.c.line_to(320,2200); fill(M.c,LIT,.45); return Shot([A,M],(1,1.13,0,0,0,0),focus=(540,820),seed=38,word_y=1060)
def shaft(seed,who,mv,z=1.0,punch=None,wy=1640):
    A=Layer(.8); p=Pen(A.c,seed); rect(A.c,-B,-B,LW,LH,'#3a3d4e')
    for j,r in enumerate((1250,1080,930,800,690,595)):
        p.oval(540,900,r,r,('#565a6c','#484c5e','#3c4052','#323646','#282c3a','#1e222e')[j],lw=12,shade=(-20,-20)); n=18; [p.line([(540+math.cos(a)*r,900+math.sin(a)*r),(540+math.cos(a)*r*.87,900+math.sin(a)*r*.87)],8,smooth_=False) for a in np.linspace(0,6.283,n+1)[:-1]+(j%2)*.17]
    p.oval(540,900,520,520,'#1f7a78',lw=14,shade=None); glow(A.c,540,900,560,LIT,.45); [p.line([(540+math.cos(a)*r,900+math.sin(a)*r*.96) for a in np.linspace(a0,a0+1.5,8)],7,col='#a0f0e4') for r,a0 in ((470,.3),(430,2.4),(480,4.1),(380,5.2),(330,1.2))]; M=Layer(1); q=Pen(M.c,seed+1)
    if 'dog' in who: at(q,350 if 'man' in who else 540,900 if 'man' in who else 860,0,z,lambda:dog(q,0,0,.95 if 'man' in who else 1.25,False,'shut',(0,-9),body=False))
    if 'man' in who: M.c.save(); M.c.new_path(); M.c.arc(540,900,508,0,6.2832); M.c.clip(); me(q,720 if 'dog' in who else 540,860 if 'dog' in who else 820,1.0 if 'dog' in who else 1.7,(0,-13),'shout' if 'x' in who else 'worry',1.5,arms=False,hands=None,eye=29); M.c.restore()
    yw=1130 if 'dog' in who and 'man' not in who else 1110 if 'dog' in who else 1190
    R_=512; a0=math.asin((yw-900)/R_); W_=[(540+math.cos(k)*R_,900+math.sin(k)*R_) for k in np.linspace(a0,math.pi-a0,16)]; X0=W_[-1][0]; X1=W_[0][0]; q.shape(W_+[(X0+(X1-X0)*k/8,yw+(12 if k%2 else -12)) for k in range(1,8)],'#1f7a78',lw=10,shade=None,hatch=8); [q.line([(X0+60+k*110,yw+60+(k%3)*50),(X0+110+k*110,yw+48+(k%3)*50),(X0+160+k*110,yw+60+(k%3)*50)],7,col='#a0f0e4') for k in range(6)]
    return Shot([A,M],mv,focus=(540,900),seed=seed,punch=punch,word_y=wy)
def S_old(): return shaft(39,'dog',(1,1.16,0,0,0,0),wy=1350)
def S_man(): return Swap(shaft(41,'dog',(1.12,1.16,0,0,0,0),wy=1350),shaft(43,'dog man',(1.0,1.2,0,0,0,0),wy=1420))
def S_coat():
    A,p=bg(45,'#1f7a78',.8); shadow(A.c,.55); M=Layer(1); q=Pen(M.c,46); glow(M.c,540,760,700,LIT,.35); q.arm([(540,2100),(540,1500),(530,1130)],[420,360,280],COAT,lw=15,hatch=20,rim='#ffe0a0'); q.box(390,1090,290,110,'#9a6a1e',lw=13,hatch=8); q.hand(530,1110,4.4,SK,math.pi,1); q.arm([(544,742),(580,752),(616,742)],[30,34,30],'#ffd23a',lw=9,rim='#ffffff'); glow(M.c,580,740,120,'#fff2b0',.6); [q.shape([(x,y),(x+16,y+40),(x,y+58),(x-16,y+40)],TUR,lw=6,shade=None) for x,y in ((420,960),(660,1000),(500,1230))]; return Shot([A,M],(1,1.18,0,0,0,0),focus=(560,800),seed=47,word_y=1480)
def S_scream(): return shaft(48,'man x',(1,1.14,0,0,0,0),punch=(1.6,540,850,1500),wy=1560)
def S_think():
    A=garden(51,1250,(200,200)); M=Layer(1); q=Pen(M.c,52,lw=8); glow(M.c,540,1500,900,TUR,.45); me(q,540,800,1.95,(0,0),'worry',.9,arms=False,hands=None,eye=28); return Shot([A,M],(1,1.14,0,0,0,0),focus=(540,800),seed=53,word_y=1500)
def S_end():
    def b(seed,z,y,m,look):
        A,p=bg(seed,'#5a3c58'); [p.line([(x,-260),(x,2200)],24,a=.2,smooth_=False,taper=False) for x in range(-240,1340,110)]; shadow(A.c,.45); M=Layer(1); q=Pen(M.c,seed+1); q.oval(540,820,500,760,'#c9a45a',lw=16,hatch=30,shade=(20,20),rim='#fff0b0'); q.oval(540,820,430,690,'#2c5a68',lw=14,shade=None,inner=lambda c:(glow(c,540,700,700,TUR,.35),me(q,540,y,z,look,m,.2 if m=='many' else 1,arms=False,hands=None,eye=28)))
        q.line([(180,640),(230,430),(330,270)],26,col='#ffffff',a=.5); return A,M
    return Swap(Shot(b(54,1.3,720,'worry',(0,0)),(1,1.08,0,0,0,0),focus=(540,800),seed=54,word_y=1500),Shot(b(56,2.3,720,'many',(0,0)),(1.05,1.5,0,0,0,0),focus=(540,830),seed=55,sway=10,word_y=1430))
if __name__=='__main__': main(globals(),dict(ticks=.72,coin=.85,think=.88,scream=.84))
