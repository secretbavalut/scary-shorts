import sys; from ink import *
SUIT='#2f6b4a'; PLUM='#4a2f4e'; BONE='#d9cfb0'; LEM='#ffd84a'; WAX='#c9b89a'; SKIN='#c4936e'; HAIR='#b5562a'
# ---------------- people ----------------
def parted(p,x,y,z,col=HAIR):
    """my hair: ginger, combed hard to one side"""
    p.shape([(x-98*z,y-10*z),(x-108*z,y-92*z),(x-78*z,y-158*z),(x-10*z,y-190*z),(x+62*z,y-176*z),(x+104*z,y-112*z),(x+98*z,y-8*z),(x+82*z,y-66*z),(x+30*z,y-92*z),(x-40*z,y-118*z),(x-62*z,y-112*z),(x-82*z,y-60*z)],col,lw=7*z,hatch=12,rim='#f0a066',shade=(12*z,8*z))
    for j in range(5): p.line([(x-56*z,y+(-120-10*j)*z),(x+10*z,y+(-122-12*j)*z),(x+(84-j*8)*z,y+(-78-22*j)*z)],4*z)
def specs(p,x,y,z,r=34):
    for i in (-1,1): p.line([(x+i*33*z+math.cos(a)*r*z,y+math.sin(a)*r*1.05*z) for a in np.linspace(0,6.28,15)[:-1]],7*z,closed=True,col='#1a1416')
    p.line([(x-6*z,y-4*z),(x,y-9*z),(x+6*z,y-4*z)],6*z)
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,turn=0,**k):
    if body: p.coat(x,y+138*z,z,'#8a7a4a',shirt='#6b6f78',lapel=True,hands=SKIN,rim='#d9c67e',**k)
    p.head(x,y,z,SKIN,HAIR,'bare',look,mouth,brow,turn=turn); parted(p,x,y,z)
    p.shape([(x-26*z,y+66*z),(x,y+60*z),(x+26*z,y+66*z),(x+30*z,y+76*z),(x,y+72*z),(x-30*z,y+76*z)],HAIR,lw=4*z,shade=None)
def meback(p,x,y,z,h=1200,**k):
    p.coat(x,y+138*z,z,'#8a7a4a',lapel=False,hands=SKIN,rim='#d9c67e',h=h,**k); p.shape([(x-70*z,y+130*z),(x+70*z,y+130*z),(x+100*z,y+190*z),(x-100*z,y+190*z)],'#75663a',lw=7*z)
    [p.oval(x+i*98*z,y+20*z,18*z,30*z,SKIN,lw=5*z) for i in (-1,1)]; p.oval(x,y+8*z,96*z,124*z,SKIN,lw=7*z); p.shape([(x-100*z,y+60*z),(x-108*z,y-60*z),(x-64*z,y-150*z),(x,y-172*z),(x+64*z,y-150*z),(x+108*z,y-60*z),(x+100*z,y+60*z),(x+50*z,y+92*z),(x-50*z,y+92*z)],HAIR,lw=7*z,hatch=26,rim='#f0a066')
    for j in range(5): p.line([(x+(-20+j*10)*z,y-160*z),(x+(-60+j*30)*z,y-60*z),(x+(-54+j*27)*z,y+70*z)],4*z)
def it(p,x,y,z,look=(0,0),body=True,teeth=True,wig=True,eyes=True,face=1,h=1200,**k):
    """the customer: unfinished wax face, basting stitches, my wig, my teeth, my suit"""
    if body: p.coat(x,y+150*z,z,SUIT,shirt=BONE,tie='#7a2f5a',neck=WAX,hands=WAX,rim='#86c79a',hatch=30,buttons=2,h=h,**k); [p.line([(x+(-104+j*0)*z,y+(270+j*34)*z),(x-88*z,y+(276+j*34)*z)],5*z,col=BONE) for j in range(9)]
    p.shape([(x-88*z,y-50*z),(x-74*z,y-120*z),(x,y-150*z),(x+74*z,y-120*z),(x+88*z,y-50*z),(x+86*z,y+40*z),(x+66*z,y+112*z),(x+24*z,y+152*z),(x-24*z,y+152*z),(x-66*z,y+112*z),(x-86*z,y+40*z)],WAX,lw=8*z,shade=(24*z,8*z),hatch=10,rim='#f2e6c8')
    if eyes:
        for i in (-1,1): p.oval(x+i*36*z,y+2*z,35*z,38*z,'#3a2a3a',lw=5*z,shade=None,hatch=6); glow(p.c,x+i*36*z,y,46*z,'#0a0509',.9)
        p.eyes(x,y,z,look,r=24,pr=3.4,gap=36)
    if teeth: smile(p,x,y+92*z,z,1.0)
    # one long seam down the face
    P=[(x+52*z,y-128*z),(x+62*z,y-60*z),(x+70*z,y+20*z),(x+56*z,y+86*z),(x+30*z,y+140*z)]; p.line(P,5*z); Q=p.curve(P,False,3); [p.line([(q[0]-13*z,q[1]-4*z),(q[0]+13*z,q[1]+5*z)],5*z,smooth_=False) for q in Q[1:-1]]
    if wig: parted(p,x,y-4*z,z*1.02)
def smile(p,x,y,z,g=1.0):
    """neat human teeth, far too many, in a mouth cut too wide"""
    w=150*g*z; f=lambda t:y-30*g*z*(2*t-1)**2; h=lambda t:(6+20*(1-(2*t-1)**2))*z; X=lambda t:x-w/2+w*t; U=np.linspace(0,1,9)
    def inn(c):
        c.set_source_rgba(*rgb('#1a070c')); c.paint(); n=13
        for i in range(n):
            t=(i+.5)/n; b=w/n*.47
            for sg in (-1,1): p.shape([(X(t)-b,f(t)+sg*h(t)*1.1),(X(t)+b,f(t)+sg*h(t)*1.1),(X(t)+b*.9,f(t)+sg*1.5*z),(X(t)-b*.9,f(t)+sg*1.5*z)],'#e8a92c' if (sg<0 and i==8) else '#f3ead0',smooth_=False,lw=2.6*z,shade=(1.5*z,0),sa=.25)
    p.shape([(X(t),f(t)-h(t)) for t in U]+[(X(t),f(t)+h(t)) for t in U[::-1]],'#1a070c',inner=inn,shade=None,lw=7*z)
    for i in (-1,1): p.line([(x+i*(w/2+4*z),y-44*g*z),(x+i*(w/2+16*z),y-24*z),(x+i*(w/2+8*z),y+2*z)],5*z)
def tailor(p,x,y,z,look=(4,3),mouth='smirk',body=True,**k):
    """tiny old man, half-moon glasses, tape measure"""
    if body:
        p.coat(x,y+138*z,z,'#5a3a5e',shirt=BONE,tie='#1d1420',rim='#b98ac0',hands='#d6b394',**k)
        for i in (-1,1): p.arm([(x+i*52*z,y+140*z),(x+i*74*z,y+260*z),(x+i*66*z,y+430*z)],[20*z,20*z,20*z],LEM,lw=5*z,shade=(4*z,0)); [p.line([(x+i*(62 if j<3 else 68)*z-9*z,y+(190+j*32)*z),(x+i*(62 if j<3 else 68)*z+4*z,y+(191+j*32)*z)],3*z,smooth_=False) for j in range(8)]
    p.head(x,y,z,'#d6b394','#d9d6cf','bald',look,mouth,.3,age=2); specs(p,x,y+4*z,z)
    for i in (-1,1): p.foliage(x+i*92*z,y-34*z,34*z,46*z,'#cfccc4',lobes=6,leaves=2,shade=(6*z,6*z))
# ---------------- places ----------------
def wall(seed,col='#4a2f4e',stripe='#553859',dado='#2f3f34'):
    L=Layer(.65); p=Pen(L.c,seed); c=L.c; rect(c,-B,-B,LW,LH,col)
    for i in range(18): x=-B+i*92; rect(c,x,-B,44,LH,stripe); p.line([(x,-B),(x,2200)],3,a=.45,smooth_=False,taper=False)
    p.box(-B,1180,LW,1000,dado,lw=9,shade=(0,16)); p.box(-B,1160,LW,34,'#6b4a34',lw=8); vgrad(c,-B,-B,LW,760,[(0,'#07040a',.8),(1,'#07040a',0)]); return L,p
def bulb(p,x,y,z=1,col=LEM): c=p.c; p.line([(x,-B),(x,y-90*z)],8,smooth_=False); glow(c,x,y,760*z,col,.5); p.shape([(x-110*z,y),(x-46*z,y-96*z),(x+46*z,y-96*z),(x+110*z,y)],'#2f5a48',smooth_=False,lw=9*z,rim='#86c79a'); p.oval(x,y+8*z,34*z,30*z,'#fff3b0',lw=6*z,shade=None)
def town(seed,hor=1240,shops=True):
    """crooked street of tall narrow houses under a violet sky"""
    L=Layer(.55); p=Pen(L.c,seed); c=L.c; p.sky('#150f28','#5b3c5c',hor=hor,clouds=7,tint='#4e3558',stars=26); glow(c,820,230,330,'#e8d9a0',.35); p.oval(820,230,74,74,'#e8dba8',lw=7,shade=(18,8)); [p.oval(820+a,230+b,r,r*.8,'#c9b983',lw=3,shade=None) for a,b,r in ((-20,-18,14),(24,20,10),(-6,34,8))]
    x=-240; i=0
    while x<1300:
        w=p.r.uniform(170,250); h=p.r.uniform(430,720); col=('#3b4a52','#54364a','#3f5244','#5a4636')[i%4]; y=hor-h; l=p.r.uniform(-14,14)
        p.shape([(x-14+l,y),(x+w*.5+l,y-w*.75),(x+w+14+l,y)],'#241a2c',smooth_=False,lw=8,shade=(w*.2,0),hatch=8,rim='#6b4f74'); p.shape([(x+l,y),(x+w+l,y),(x+w,hor),(x,hor)],col,smooth_=False,lw=8,shade=(w*.2,0),hatch=12); p.box(x+w*.7+l,y-w*.6,26,90,'#3a2a2c',lw=6)
        for a in range(int(h/170)):
            for b in (.2,.6):
                on=p.r.uniform(0,1)<.4; X,Y=x+w*b,y+50+a*165
                if on: glow(c,X+22,Y+34,130,LEM,.3)
                p.box(X,Y,46,72,LEM if on else '#1a1624',lw=6,shade=None); p.line([(X+23,Y),(X+23,Y+72)],4,smooth_=False); p.line([(X,Y+34),(X+46,Y+34)],4,smooth_=False)
        x+=w+6; i+=1
    rect(c,-B,hor,LW,1200,'#3a3440'); p.line([(-B,hor),(W+B,hor)],8); cobbles(p,hor+20,2150); return L
def cobbles(p,y0,y1,col='#4a4350'):
    y=y0; j=0
    while y<y1:
        z=.5+1.1*(y-y0)/(y1-y0); x=-B-(j%2)*50*z
        while x<W+B:
            if p.r.uniform(0,1)<.55: p.line([(x,y+30*z),(x+10*z,y+4*z),(x+50*z,y),(x+88*z,y+6*z),(x+96*z,y+30*z)],4*z,a=.6)
            x+=104*z
        y+=40*z; j+=1
def shopfront(p,x,y,w,h,inn,name="TAILOR",col='#3a5240'):
    """x,y top left of the glass"""
    p.box(x-60,y-190,w+120,h+470,col,lw=12,shade=(24,0),hatch=16,rim='#86a88a'); p.box(x-90,y-200,w+180,130,'#5a2f4a',lw=11,shade=(0,16)); text(p.c,name,x+w/2,y-104,92,'HorrorWord',LEM); glow(p.c,x+w/2,y+h/2,w*1.1,LEM,.4); p.box(x,y,w,h,LEM,lw=14,shade=None,inner=inn)
    for i in range(3): p.box(x+i*w/3+14,y+h+44,w/3-28,170,'#2f4434',lw=8,shade=(8,8))
    P=[(x-90,y-66)]; n=9; [P.append((x-90+(w+180)*(i+.5)/n,y-20)) or P.append((x-90+(w+180)*(i+1)/n,y-60)) for i in range(n)]; p.shape(P,'#8a6a2a',lw=9,shade=(0,10),smooth_=False)
def roomlit(c,p,x,y,w,h,hot='#ffdf7a',low='#7a4a3a'):
    vgrad(c,x,y,w,h,[(0,hot,1),(1,low,1)]); [p.line([(x+k*w/7,y),(x+k*w/7,y+h)],4,a=.25,smooth_=False) for k in range(1,7)]
def dummy(p,x,y,z,col=BONE):
    p.box(x-9*z,y+300*z,18*z,260*z,'#5a3a22',lw=6*z); p.shape([(x-90*z,y+590*z),(x,y+540*z),(x+90*z,y+590*z)],'#5a3a22',smooth_=False,lw=7*z); p.shape([(x-34*z,y-30*z),(x+34*z,y-30*z),(x+50*z,y+20*z),(x+130*z,y+50*z),(x+112*z,y+200*z),(x+96*z,y+320*z),(x-96*z,y+320*z),(x-112*z,y+200*z),(x-130*z,y+50*z),(x-50*z,y+20*z)],col,lw=8*z,shade=(26*z,4*z),hatch=14); p.oval(x,y-40*z,22*z,16*z,'#5a3a22',lw=6*z); p.line([(x,y+20*z),(x,y+320*z)],4*z)
# ---------------- shots ----------------
def S_suit():
    A,p=wall(1); [p.box(x,420,150,190,('#3f5244','#5a4636')[i%2],lw=9) for i,x in enumerate((60,860))]; M=Layer(1.0); q=Pen(M.c,2); bulb(q,540,250,1.2); [(q.line([(500,440),(520,404),(556,410),(560,446),(540,474),(540,540)],w,col=k,taper=False),q.arm([(350,670),(540,540),(730,670)],[34,40,34],'#b87b4a',lw=9)) for w,k in ((20,'#07090c'),(10,'#aab4b4'))]
    q.coat(540,560,1.55,SUIT,shirt=BONE,tie='#7a2f5a',neck=None,hands=None,rim='#86c79a',h=560,buttons=2,hatch=40); q.oval(540,592,60,20,'#120c14',lw=7,shade=None); [q.line([(330,800+j*46),(362,808+j*46)],7,col=BONE) for j in range(11)]
    q.line([(700,960),(760,980),(770,1010)],6); q.shape([(700,980),(860,970),(874,1110),(712,1120)],BONE,smooth_=False,lw=8,shade=(8,8)); [q.line([(724,1004+j*28),(846,998+j*28)],5,smooth_=False) for j in range(4)]
    F=Layer(1.35); f=Pen(F.c,3); meback(f,120,1350,1.25); return Shot([A,M,F],(1.0,1.18,16,-16,0,0),focus=(540,840),seed=1,punch=(1.7,680,900),word_y=1390)
def S_tailor():
    A,p=wall(4); p.box(640,360,420,560,'#5a3a22',lw=11); [(p.box(660,390+j*130,380,16,'#3a2416',lw=6),[p.oval(700+k*62,366+j*130,26,22,('#7a2f5a','#2f6b4a','#c9962e','#54607a','#8e3a30')[(k+j)%5],lw=6) for k in range(6)]) for j in range(1,5)]
    M=Layer(1.0); q=Pen(M.c,5); bulb(q,280,260,1.0); tailor(q,560,810,1.45,look=(-6,3)); q.shape([(-B,1420),(W+B,1390),(W+B,2200),(-B,2200)],'#6b4630',smooth_=False,lw=12,hatch=26,shade=(0,-30),rim='#c08a5a')
    for k in range(9): a=k*.7; q.oval(250+math.cos(a)*(60+k*4),1560+math.sin(a)*24,20,20,'#e0b83a',lw=5,shade=(4,4))
    F=Layer(1.3); f=Pen(F.c,6); f.arm([(1250,2000),(1080,1660),(900,1560)],[230,170,110],'#5a3a5e',lw=10,rim='#b98ac0'); f.hand(880,1560,1.7,'#d6b394',1.75,1); return Shot([A,M,F],(1.02,1.12,-16,16,0,0),focus=(560,840),seed=2)
def S_wig():
    A,p=wall(7,'#33504e','#3b5c59','#4a2f3a'); p.box(150,300,780,760,'#7a5230',lw=13,rim='#c08a5a'); p.box(190,340,700,680,'#23383c',lw=9,shade=None); [p.line([(260+i*150,990),(420+i*150,360)],12,col='#5f8a8c',a=.35) for i in range(3)]
    M=Layer(1.0); q=Pen(M.c,8); [ (glow(q.c,x,240,170,LEM,.4),q.oval(x,240,34,34,'#fff0a0',lw=7,shade=None)) for x in (190,365,540,715,890)]
    q.box(480,1010,120,150,'#5a3a22',lw=9); q.shape([(400,1160),(680,1160),(720,1200),(360,1200)],'#5a3a22',lw=9,smooth_=False); q.shape([(420,700),(440,560),(540,510),(640,560),(660,700),(650,860),(590,990),(490,990),(430,860)],BONE,lw=11,shade=(34,8),hatch=12); parted(q,540,760,1.42)
    q.shape([(-B,1200),(W+B,1200),(W+B,1290),(-B,1290)],'#7a5230',smooth_=False,lw=10); [q.box(x,1060,56,140,col,lw=8) for x,col in ((110,'#8e3a30'),(190,'#c9962e'),(850,'#54607a'),(930,'#2f6b4a'))]
    F=Layer(1.35); f=Pen(F.c,9); f.arm([(1300,1500),(1080,1180),(880,860)],[220,160,90],'#c9c3b4',lw=10,hatch=14); f.hand(860,870,1.6,'#8a5a3c',2.4,1); return Shot([A,M,F],(1.0,1.18,0,0,0,0),focus=(540,740),seed=3,word_y=1420)
def S_teeth():
    A,p=wall(10,'#5a5236','#645b3c','#3b2a44'); M=Layer(1.0); q=Pen(M.c,11); glow(M.c,540,760,900,LEM,.4)
    # plaster model on a tray, held up
    for sg,yy in ((-1,640),(1,960)):
        q.shape([(230,yy+sg*-10),(250,yy-sg*-150),(400,yy-sg*-210),(680,yy-sg*-210),(830,yy-sg*-150),(850,yy+sg*-10),(540,yy+sg*46)] if False else [(210,yy),(240,yy+sg*130),(400,yy+sg*190),(680,yy+sg*190),(840,yy+sg*130),(870,yy),(700,yy-sg*34),(540,yy-sg*46),(380,yy-sg*34)],'#a9505a',lw=12,shade=(20,14),hatch=16,rim='#e08a90')
        for i in range(10):
            t=(i+.5)/10; X=lerp(236,844,t); e=abs(2*t-1); w=62-16*e; Y=yy-sg*(44-40*e*e); q.shape([(X-w/2,Y+sg*24),(X-w/2+2,Y-sg*(70-14*e)),(X,Y-sg*(84-14*e)),(X+w/2-2,Y-sg*(70-14*e)),(X+w/2,Y+sg*24)],'#e8a92c' if (sg<0 and i==6) else '#f3ead0',lw=8,shade=(8,0),sa=.3)
    for i in (-1,1): q.oval(540+i*350,800,30,70,'#9aa0a0',lw=9); 
    F=Layer(1.3); f=Pen(F.c,12); [(f.arm([(540+i*760,2000),(540+i*560,1560),(540+i*330,1220)],[300,220,130],'#dcd8cc',lw=11,hatch=16),f.hand(540+i*300,1200,2.3,'#5f8f8c',math.pi-i*.35,i)) for i in (-1,1)]
    return Shot([A,M,F],(1.0,1.2,0,0,0,0),focus=(540,800),seed=4,punch=(1.55,540,800),word_y=1400)
def S_police():
    A,p=wall(13,'#34465a','#3b4e63','#2c2a34'); p.box(80,300,380,300,'#6b4a34',lw=10); [p.shape([(x,y),(x+100,y+p.r.uniform(-8,8)),(x+104,y+110),(x+4,y+112)],BONE,smooth_=False,lw=6,shade=(6,6)) for x in (105,220,335) for y in (325,455)]; p.oval(860,430,110,110,BONE,lw=10,shade=(12,10)); p.line([(860,430),(860,350)],9); p.line([(860,430),(910,460)],11)
    M=Layer(1.0); q=Pen(M.c,14); x,y,z=560,810,1.4; bulb(q,560,190,1.0); q.coat(x,y+138*z,z,'#2c3f66',shirt='#a9b4c4',tie='#141a28',rim='#7f9ad0',buttons=3,hands='#8a5a3c'); q.head(x,y,z,'#8a5a3c','#1b1518','short',(-8,-6),'shout',-.2,age=1); q.shape([(x+62*z,y+280*z),(x+82*z,y+264*z),(x+102*z,y+280*z),(x+98*z,y+318*z),(x+82*z,y+334*z),(x+66*z,y+318*z)],LEM,smooth_=False,lw=7)
    q.shape([(-B,1440),(W+B,1410),(W+B,2200),(-B,2200)],'#5a4030',smooth_=False,lw=12,hatch=24,shade=(0,-26)); q.oval(300,1500,130,44,BONE,lw=9); q.oval(300,1470,84,54,'#c98a3a',lw=9); q.oval(300,1462,26,14,'#5a4030',lw=6,shade=None); q.box(770,1370,110,130,'#8e3a30',lw=9); q.oval(825,1372,55,15,'#1a1014',lw=6,shade=None)
    F=Layer(1.4); f=Pen(F.c,15); meback(f,980,1330,1.35); return Shot([A,M,F],(1.02,1.10,14,-24,0,0),focus=(560,840),seed=5,word_y=1330)
def S_receipt():
    A=Layer(.9); p=Pen(A.c,16); rect(A.c,-B,-B,LW,LH,'#33212f'); [p.box(-B+i*200,-B,196,LH,('#4a2f3e','#412937')[i%2],lw=7,hatch=8) for i in range(8)]
    M=Layer(1.0); q=Pen(M.c,17); c=M.c
    for (x,y,r,t,it_) in ((300,480,-.16,'BARBER','one wig, red'),(790,560,.13,'DENTIST','teeth, full set'),(520,960,-.04,'TAILOR','one suit, green')):
        c.save(); c.translate(x,y); c.rotate(r); P=[(-250,-300),(250,-300)]+[(250-i*50,(300 if i%2 else 270)) for i in range(11)]; q.shape(P,BONE,smooth_=False,lw=9,shade=(12,14)); text(c,t,0,-210,66,'HorrorWord','#2b2026'); q.line([(-200,-180),(200,-184)],5,smooth_=False); text(c,it_,0,-100,66,'HorrorHand','#3a2c34'); text(c,'PAID',0,-20,52,'HorrorWord','#8e3a30'); q.line([(-200,170),(200,166)],4,smooth_=False,a=.6)
        q.line([(-150,120),(-120,50),(-90,130),(-60,70),(-30,130),(0,90),(30,130),(70,60),(80,130),(130,100),(180,80)],8,col='#2f3f8a'); c.restore()
    F=Layer(1.3); f=Pen(F.c,18); f.arm([(1240,2100),(1060,1760),(880,1500)],[300,220,130],'#8a7a4a',lw=11,hatch=18,rim='#d9c67e'); f.hand(860,1490,2.1,SKIN,2.6,1); glow(F.c,300,200,900,LEM,.22); return Shot([A,M,F],(1.0,1.14,-10,10,0,-30),focus=(540,900),seed=6,punch=(1.75,540,1050,1420),word_y=1420)
def S_street():
    A=town(19); M=Layer(1.0); p=Pen(M.c,20); 
    def inn(c): roomlit(c,p,470,680,470,440); dummy(p,560,820,.62); dummy(p,860,820,.62,'#8a7a94'); p.coat(705,993,.62,SUIT,lapel=False,neck=WAX,hands=WAX,rim='#86c79a',h=400); p.shape([(645,905),(650,870),(705,850),(760,870),(765,905),(750,960),(705,985),(660,960)],HAIR,lw=5,hatch=10)
    shopfront(p,470,680,470,440,inn); rect(M.c,-B,1500,LW,800,'#3a3440'); p.line([(-B,1500),(W+B,1500)],9); cobbles(p,1520,2150); F=Layer(1.35); f=Pen(F.c,21); meback(f,160,1080,1.1); return Shot([A,M,F],(1.0,1.18,40,-40,0,0),focus=(640,950),seed=7,word_y=1330)
def S_walk():
    A=Layer(.8); p=Pen(A.c,22); c=A.c; roomlit(c,p,-B,-B,LW,LH,'#d99a4a','#5a3040'); p.box(-B,1500,LW,700,'#5a3a22',lw=11,hatch=12); dummy(p,110,620,1.3); dummy(p,980,640,1.3,'#8a7a94')
    M=Layer(1.0); q=Pen(M.c,23); bulb(q,540,170,1.1); x,y,z=520,620,1.12
    # one stiff leg lifted
    q.arm([(560,1250),(690,1330),(720,1500)],[130,110,86],SUIT,lw=10,rim='#86c79a',shade=(16,0)); q.shape([(680,1490),(760,1490),(860,1540),(850,1580),(676,1580)],'#1d1518',lw=9); q.arm([(460,1240),(440,1440),(440,1660)],[130,112,90],SUIT,lw=10,rim='#86c79a',shade=(16,0)); q.shape([(396,1650),(484,1650),(560,1700),(550,1740),(392,1740)],'#1d1518',lw=9)
    q.arm([(400,870),(230,900),(90,760)],[116,96,78],SUIT,lw=10,rim='#86c79a'); q.hand(86,770,1.5,WAX,2.7,-1,long=1.3); q.arm([(640,870),(810,880),(960,760)],[116,96,78],SUIT,lw=10,rim='#86c79a'); q.hand(966,770,1.5,WAX,-2.7,1,long=1.3); it(q,x,y,z,(0,8),h=600,arms=False)
    F=Layer(1.3); f=Pen(F.c,24); cc=F.c
    for a,w in ((160,80),(280,24),(800,60)): cc.move_to(a,-B); cc.line_to(a+w,-B); cc.line_to(a+w-520,2180); cc.line_to(a-520,2180); fill(cc,'#e8d9f0',.09)
    tailor(f,170,1330,.95,look=(10,-10)); return Shot([A,M,F],(1.0,1.14,-20,20,0,0),focus=(540,900),seed=8,sway=11,punch=(1.7,540,720),word_y=1320)
def S_limp():
    A=Layer(.8); p=Pen(A.c,25); c=A.c; roomlit(c,p,-B,-B,LW,LH,'#8a5a3a','#d99a4a'); p.box(-B,1130,LW,1100,'#6b4630',lw=11,hatch=12); [p.line([(540+i*200,1130),(540+i*560,2200)],6,smooth_=False) for i in range(-4,5)]
    M=Layer(1.0); q=Pen(M.c,26); q.arm([(330,-B),(350,300),(400,900)],[260,230,170],SUIT,lw=12,hatch=24,rim='#86c79a',shade=(34,0)); q.shape([(310,880),(486,880),(640,960),(650,1040),(300,1040)],'#1d1518',lw=12,rim='#6b5a60')
    q.arm([(760,-B),(900,280),(830,850)],[260,230,170],SUIT,lw=12,hatch=24,rim='#86c79a',shade=(34,0)); c=M.c; c.save(); c.translate(830,850); c.rotate(.75); q.shape([(-88,-10),(88,-10),(230,70),(240,150),(-96,150)],'#1d1518',lw=12,rim='#6b5a60'); c.restore()
    for k in range(3): q.line([(240+k*30,1150+k*26),(470+k*30,1140+k*26)],8,a=.5)
    q.line([(700,1160),(820,1150),(930,1156)],8,a=.5); [q.line([(a,300+j*60),(a+30,306+j*60)],8,col=BONE) for a in (238,) for j in range(9)]
    return Shot([A,M],(1.0,1.2,-60,40,0,0),focus=(560,900),seed=9,sway=13,word_y=1350)
def S_run():
    A=town(27,1080); M=Layer(1.0); p=Pen(M.c,28); p.lamp(900,480,900,1.2); x,y,z=500,760,.95
    p.arm([(450,1310),(330,1400),(180,1390)],[120,100,76],'#23262e',lw=10,rim='#5f6a80'); p.shape([(190,1340),(130,1330),(110,1450),(160,1470),(200,1440)],'#17131a',lw=9); p.arm([(560,1310),(690,1420),(650,1640)],[120,100,76],'#23262e',lw=10,rim='#5f6a80'); p.shape([(610,1630),(690,1630),(780,1680),(770,1716),(606,1716)],'#17131a',lw=9)
    p.arm([(610,960),(770,1060),(850,900)],[104,86,66],'#8a7a4a',lw=9,rim='#d9c67e'); p.hand(850,900,1.1,SKIN,2.9,1); me(p,x,y,z,(6,2),'shout',1,h=560,arms=False); p.arm([(390,960),(260,1080),(370,1190)],[104,86,66],'#8a7a4a',lw=9,rim='#d9c67e'); p.hand(380,1190,1.1,SKIN,-1.4,1)
    for k in range(9): Y=520+k*130; p.line([(-B,Y),(p.r.uniform(-60,150),Y+6)],7,a=.6,smooth_=False,col='#d9c6e0')
    return Shot([A,M],(1.04,1.12,120,-90,0,0),focus=(540,900),seed=10,sway=18,word_y=1480)
def S_key():
    A=Layer(.9); p=Pen(A.c,29); rect(A.c,-B,-B,LW,LH,'#6b2f3a'); p.boards(-B,W+B,-B,2200,'#6b2f3a',190); [p.box(x,y,360,560,'#5c2832',lw=11,shade=(16,18),hatch=10) for x,y in ((-120,-60),(620,-60))]
    M=Layer(1.0); q=Pen(M.c,30); glow(M.c,300,300,900,LEM,.3); q.shape([(380,560),(600,560),(620,600),(620,1080),(600,1120),(380,1120),(360,1080),(360,600)],'#b98a3a',lw=12,smooth_=False,shade=(16,18),hatch=14,rim='#ffe08a'); q.oval(490,720,74,74,'#d9ab4a',lw=11,shade=(16,14),rim='#fff0a8'); q.oval(490,920,30,30,'#120a0c',lw=8,shade=None); q.shape([(474,930),(506,930),(520,1010),(460,1010)],'#120a0c',lw=6,smooth_=False,shade=None)
    q.box(560,896,150,30,'#9aa0a0',lw=9); [q.box(580+i*34,926,20,30,'#9aa0a0',lw=7) for i in range(3)]; q.oval(780,912,84,78,'#9aa0a0',lw=11,rim='#e6ecec'); q.oval(800,912,34,30,'#5c2832',lw=8,shade=None)
    F=Layer(1.25); f=Pen(F.c,31); f.arm([(1300,1700),(1160,1350),(980,1020)],[280,200,130],'#8a7a4a',lw=11,hatch=18,rim='#d9c67e'); [f.arm([(960+i*4,960+i*44),(860,900+i*36),(800-i*6,930+i*22)],[60,54,36],SKIN,lw=9,shade=(4,8)) for i in range(3)]; f.arm([(960,900),(880,840),(790,880)],[64,58,40],SKIN,lw=9,shade=(4,8)); return Shot([A,M,F],(1.0,1.18,12,-12,0,0),focus=(560,900),seed=11,sway=14,word_y=1350)
def dining(p,c,x,y,w,h): roomlit(c,p,x,y,w,h,'#f0b85a','#8a4a40')
def wife(p,x,y,z,look=(8,0),mouth='laugh',**k):
    p.coat(x,y+138*z,z,'#3a6f86',lapel=False,rim='#8ad0e6',pattern='knit',hands='#e0b08e',neck='#d6a482',**k); p.head(x,y,z,'#e0b08e','#2a1a20','long',look,'worry' if mouth=='worry' else ('shout' if mouth=='shout' else None),.2)
    if mouth=='laugh': p.teeth(x,y+90*z,70*z,36*z,z,open_=1,curve=14*z,n=7)
def table(p,y,x0=-B,x1=W+B):
    p.shape([(x0,y),(x1,y),(x1,y+420),(x0,y+420)],'#d9cfb8',smooth_=False,lw=11,hatch=0,shade=(0,24)); [p.line([(x0+i*90,y+16),(x0+20+i*90,y+400)],4,a=.35) for i in range(1,int((x1-x0)/90))]
def candle(p,x,y,z=1): p.box(x-16*z,y-150*z,32*z,150*z,BONE,lw=7*z); glow(p.c,x,y-200*z,360*z,LEM,.6); p.shape([(x,y-240*z),(x+18*z,y-184*z),(x,y-158*z),(x-18*z,y-184*z)],'#fff0a0',lw=5*z,shade=None)
def S_wife():
    A=Layer(.7); p=Pen(A.c,32); rect(A.c,-B,-B,LW,LH,'#2f2a3e'); [p.line([(-B,-B+j*70),(W+B,-B+j*70)],6,smooth_=False) for j in range(32)]; [p.line([(-B+i*170+(j%2)*85,-B+j*70),(-B+i*170+(j%2)*85,-B+j*70+70)],6,smooth_=False) for j in range(32) for i in range(10)]
    M=Layer(1.0); q=Pen(M.c,33); c=M.c; glow(c,540,740,900,LEM,.4)
    def inn(c): dining(q,c,150,340,780,820); q.box(640,440,190,230,'#5a3a4a',lw=9); q.oval(735,555,54,66,'#c9b98a',lw=6); wife(q,400,740,.95,(8,2)); table(q,1010,100,960); candle(q,640,1040,.9); q.oval(410,1050,110,26,BONE,lw=7); q.oval(840,1056,90,24,BONE,lw=7)
    q.box(150,340,780,820,LEM,lw=20,shade=None,inner=inn); q.line([(540,340),(540,1160)],16,smooth_=False,taper=False); q.box(110,1160,860,56,'#7a5230',lw=11)
    F=Layer(1.4); f=Pen(F.c,34); [f.foliage(x,1880,260,230,'#2a4a3a',rim='#5f8a6a') for x in (-20,300,1080)]; meback(f,760,1560,1.2); return Shot([A,M,F],(1.0,1.16,14,-14,0,0),focus=(480,800),seed=12,word_y=1290)
def S_me():
    A,p=wall(35,'#8a4a40','#965546','#3b2a34'); glow(A.c,540,700,900,LEM,.4); p.box(120,330,240,290,'#5a3a22',lw=10); p.box(150,360,180,230,'#c9b98a',lw=6); M=Layer(1.0); q=Pen(M.c,36); q.box(330,560,420,900,'#4a2c1e',lw=11,hatch=14,rim='#a8704a'); it(q,540,790,1.3,(0,4)); F=Layer(1.2); f=Pen(F.c,37); table(f,1450); candle(f,200,1500,1.4); candle(f,900,1500,1.4); f.oval(540,1560,230,50,BONE,lw=11); [f.line([(250,1500),(262,1640)],14,taper=False),f.line([(830,1500),(820,1640)],14,taper=False)]
    return Shot([A,M,F],(1.0,1.3,0,0,0,10),focus=(540,840),seed=13,word_y=1370)
def S_smile():
    A,p=wall(38,'#5a2f3a','#64363f','#3b2a34'); M=Layer(1.0); q=Pen(M.c,39,lw=9); glow(M.c,120,1300,900,LEM,.5); it(q,540,760,3.0,(-7,3)); return Shot([A,M],(1.0,1.26,0,0,20,-20),focus=(540,960),seed=14,sway=10,word_y=1400)
def S_bang():
    A=town(40,1100); M=Layer(1.0); p=Pen(M.c,41); me(p,540,800,1.5,(0,2),'shout',1,arms=False)
    [(p.arm([(540+i*190,1100),(540+i*330,1230),(540+i*400,1120),(540+i*345,940)],[130,116,100,84],'#8a7a4a',lw=10,rim='#d9c67e',hatch=10),p.hand(540+i*330,900,2.0,SKIN,math.pi-i*.15,i)) for i in (-1,1)]
    F=Layer(1.15); f=Pen(F.c,42); c=F.c; [ (c.move_to(a,-B),c.line_to(a+w,-B),c.line_to(a+w-560,2180),c.line_to(a-560,2180),fill(c,'#ffe9b0',.10)) for a,w in ((240,100),(400,30),(1000,120))]; f.box(-B,-B,B+36,LH,'#7a5230',lw=12); f.box(1044,-B,B+36,LH,'#7a5230',lw=12); f.box(-B,1560,LW,90,'#7a5230',lw=12); f.box(-B,1650,LW,600,'#5a2f3a',lw=12)
    return Shot([A,M,F],(1.0,1.12,0,0,0,0),focus=(540,840),seed=15,sway=20,word_y=1330,punch=(1.7,540,830,1330))
def S_ask():
    A,p=wall(43,'#8a4a40','#965546','#3b2a34'); p.box(60,240,360,470,'#17131f',lw=14,shade=None); c=A.c; p.shape([(150,710),(160,560),(240,520),(320,560),(330,710)],'#8a7a4a',lw=8); p.oval(240,490,56,68,SKIN,lw=7); parted(p,240,494,.6); p.eyes(240,490,.6,(0,0)); p.oval(240,540,16,22,'#1a070c',lw=4,shade=None); p.line([(240,240),(240,330)],10,smooth_=False)
    M=Layer(1.0); q=Pen(M.c,44); glow(M.c,560,900,900,LEM,.3); wife(q,360,930,1.35,(-6,-10),'worry'); it(q,830,850,1.25,(-10,3)); F=Layer(1.25); f=Pen(F.c,45); table(f,1600); candle(f,590,1660,1.5); return Shot([A,M,F],(1.0,1.14,-20,24,0,0),focus=(560,900),seed=16,word_y=1430)
def cart(p,x,y,z):
    """handcart with a covered long shape"""
    p.box(x-330*z,y-190*z,660*z,40*z,'#6b4630',lw=9*z,rim='#c08a5a'); p.arm([(x+320*z,y-175*z),(x+460*z,y-240*z),(x+540*z,y-300*z)],[22*z,20*z,18*z],'#6b4630',lw=7*z)
    for i in (-1,1):
        X=x+i*190*z; Y=y-88*z; p.oval(X,Y,92*z,92*z,'#3a2416',lw=9*z,shade=None); p.oval(X,Y,68*z,68*z,'#5a4a5e',lw=6*z,shade=None); [p.line([(X,Y),(X+math.cos(a)*80*z,Y+math.sin(a)*80*z)],9*z,smooth_=False,taper=False,col='#3a2416') for a in np.linspace(0,6.28,9)[:-1]]; p.oval(X,Y,16*z,16*z,'#c9962e',lw=5*z)
def S_cart():
    A=town(46,1100); M=Layer(1.0); p=Pen(M.c,47); p.lamp(160,470,800,1.2); cart(p,470,1560,1.05); tailor(p,900,960,.80,look=(-8,4),h=480,legs=230); p.shape([(130,1360),(150,1220),(240,1170),(400,1200),(560,1180),(740,1200),(820,1250),(830,1360),(760,1420),(640,1370),(500,1430),(340,1370),(210,1430)],'#6b5a78',lw=11,hatch=30,shade=(16,20),rim='#b9a3c9')
    F=Layer(1.4); f=Pen(F.c,48); f.foliage(-40,1900,330,220,'#2a4a3a',rim='#5f8a6a'); f.foliage(1120,1920,300,200,'#2a4a3a',rim='#5f8a6a'); return Shot([A,M,F],(1.02,1.16,90,-30,0,0),focus=(560,1150),seed=17,word_y=1720)
def S_box():
    A=town(49,1000); M=Layer(1.0); p=Pen(M.c,50); tailor(p,540,560,1.15,look=(0,8),mouth='smirk',h=700); glow(M.c,540,1100,800,LEM,.25)
    p.shape([(190,1010),(890,1010),(960,1080),(900,1640),(180,1640),(120,1080)],'#7a5230',smooth_=False,lw=14,hatch=40,shade=(26,26),rim='#d9a05f'); p.shape([(230,1050),(850,1050),(900,1096),(850,1590),(230,1590),(180,1096)],'#5a2f4a',smooth_=False,lw=10,shade=(24,26)); [p.line([(210+k*110,1080),(190+k*118,1560)],5,a=.6) for k in range(1,6)]; p.shape([(380,1100),(700,1100),(720,1200),(540,1220),(360,1200)],BONE,lw=10,hatch=12)
    p.box(420,1430,240,90,'#c9962e',lw=8); text(M.c,'YOU',540,1500,70,'HorrorWord','#2b1a10'); [p.hand(x,1000,1.4,'#d6b394',a,m) for x,a,m in ((250,.1,1),(830,-.1,-1))]
    return Shot([A,M],(1.0,1.14,0,0,10,-20),focus=(540,1000),seed=18,punch=(1.45,540,1230,1500),word_y=900)
def S_end():
    """from inside the box, looking up at both of them"""
    A=Layer(.7); p=Pen(A.c,51); p.sky('#150f28','#5b3c5c',hor=1700,clouds=7,tint='#4e3558',stars=50); glow(A.c,540,300,500,'#e8d9a0',.3); p.oval(540,250,90,90,'#e8dba8',lw=8,shade=(20,8))
    M=Layer(1.0); q=Pen(M.c,52); glow(M.c,540,900,900,LEM,.22); it(q,750,700,1.85,(-5,9)); tailor(q,250,830,1.45,look=(7,9)); 
    F=Layer(1.3); f=Pen(F.c,53); t='#7a5230'; f.shape([(-B,-B),(70,-B),(110,300),(130,1500),(60,2200),(-B,2200)],t,smooth_=False,lw=14,hatch=30,shade=(-24,0),rim='#d9a05f'); f.shape([(W+B,-B),(1010,-B),(970,300),(950,1500),(1020,2200),(W+B,2200)],t,smooth_=False,lw=14,hatch=30,shade=(24,0),rim='#d9a05f'); f.shape([(-B,1560),(540,1520),(W+B,1560),(W+B,2200),(-B,2200)],t,smooth_=False,lw=14,hatch=30,rim='#d9a05f'); f.oval(540,1700,34,34,'#1a1014',lw=8)
    return Shot([A,M,F],(1.0,1.2,0,0,0,10),focus=(560,800),seed=19,sway=9,punch=(1.55,740,790,1410),word_y=1410)
def dim(f):
    def g(): s=f(); s.g*=1.03; return s
    return g
SHOTS={k[2:]:dim(v) for k,v in list(globals().items()) if k.startswith('S_')}
if __name__=='__main__':
    if sys.argv[1]=='still':
        T=[]
        for i in sys.argv[3:]: s=SHOTS[i](); T.append(cv2.resize(grade(s.frame(.6,1.0),s.g),(405,720),interpolation=cv2.INTER_AREA))
        T+=[np.zeros_like(T[0])]*(-len(T)%5); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[j:j+5]) for j in range(0,len(T),5)]))
    else: render(SHOTS,'v.mp4')
