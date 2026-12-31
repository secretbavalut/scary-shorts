import sys; from ink import *
MINT='#6fa592'; TEAL='#2b5a58'; ORNG='#d8602a'; CREAM='#d9caa0'; NAVY='#34467a'; SKIN='#7d4d36'; INK_='#1b1930'; GLOW='#ffd98a'; PAPER='#ece6d2'; PALE='#a9aebb'
class Swap(Shot):
    """one picture until the punch word, another one after it"""
    def __init__(s,a,b): s.a,s.b=a,b; s.wy=a.wy; s.g=a.g; s.sd=a.sd; s.live=None; s.pu=(1,0,0,b.wy or 1240)
    def frame(s,p,t,close=False): return (s.b if close else s.a).frame(p,t)
def plain(c,s_,x,y,size,col=PAPER,a=1):
    c.save(); c.select_font_face('HorrorWord'); c.set_font_size(size); e=c.text_extents(s_); c.translate(x,y); c.transform(cairo.Matrix(1,0,.21,1,0,0)); c.move_to(-e[2]/2-e[0]+.10*size,0); c.text_path(s_); c.set_source_rgba(*rgb(col,a)); c.fill(); c.restore()
def rot(p,x,y,a,z,f): c=p.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(z,z); f(); c.restore()
# ---------------- people ----------------
def specs(p,x,y,z,col='#1a1416'):
    for i in (-1,1): p.line([(x+i*34*z+math.cos(a)*35*z,y+math.sin(a)*34*z) for a in np.linspace(0,6.2,16)],8*z,col=col,taper=False); p.line([(x+i*68*z,y-4*z),(x+i*92*z,y-8*z)],7*z,col=col,taper=False)
    p.line([(x-4*z,y-4*z),(x+4*z,y-4*z)],8*z,col=col,taper=False)
def me(p,x,y,z,look=(3,3),mouth='worry',brow=1,body=True,glasses=True,eye=24,shut=False,**k):
    """the narrator: photo-booth repairman, grey temples, big moustache, round glasses, navy overalls with an orange collar"""
    if body:
        p.coat(x,y+138*z,z,NAVY,lapel=False,rim='#9fb4ee',neck='#5f3826',hands=k.pop('hands',SKIN),**k); p.line([(x,y+220*z),(x+3*z,y+900*z)],7*z); p.box(x+44*z,y+300*z,86*z,34*z,PAPER,lw=5*z,shade=None); plain(p.c,'REPAIR',x+87*z,y+325*z,21*z,'#2a2030'); p.box(x-124*z,y+300*z,80*z,92*z,'#2c3b68',lw=5*z); p.line([(x-92*z,y+250*z),(x-88*z,y+330*z)],12*z,col=ORNG)
        for i in (-1,1): p.shape([(x+i*4*z,y+196*z),(x+i*34*z,y+134*z),(x+i*92*z,y+160*z),(x+i*72*z,y+236*z)],ORNG,smooth_=False,lw=7*z,shade=(6*z,6*z),hatch=4)
    p.head(x,y,z,SKIN,'#4c4a50','short',look,mouth if mouth in('shout','grit') else None,brow,age=1,eye=.1 if shut else eye)
    if shut:
        for i in (-1,1): p.oval(x+i*33*z,y,27*z,25*z,'#6d4230',lw=5*z,shade=(3*z,3*z)); p.line([(x+(i*33-24)*z,y+4*z),(x+i*33*z,y+15*z),(x+(i*33+24)*z,y+4*z)],8*z)
    p.shape([(x-62*z,y+84*z),(x-46*z,y+62*z),(x,y+56*z),(x+46*z,y+62*z),(x+62*z,y+84*z),(x+30*z,y+78*z),(x,y+72*z),(x-30*z,y+78*z)],'#55525a',lw=6*z,hatch=12)
    if mouth=='worry': p.line([(x-24*z,y+104*z),(x,y+95*z),(x+24*z,y+104*z)],6*z)
    if mouth=='smile': p.line([(x-34*z,y+88*z),(x,y+106*z),(x+34*z,y+88*z)],7*z)
    if mouth=='o': p.oval(x,y+104*z,15*z,17*z,'#1c0a0a',lw=5*z,shade=None)
    if glasses and not shut: specs(p,x,y,z)
def meback(p,x,y,z,h=1200,strip_=False,**k):
    p.coat(x,y+138*z,z,NAVY,lapel=False,rim='#9fb4ee',neck='#5f3826',h=h,hands=SKIN,**k); p.shape([(x-96*z,y+190*z),(x-60*z,y+136*z),(x+60*z,y+136*z),(x+96*z,y+190*z),(x,y+214*z)],ORNG,lw=7*z,hatch=8); p.box(x-84*z,y+300*z,168*z,52*z,PAPER,lw=6*z,shade=None); plain(p.c,'REPAIR',x,y+338*z,40*z,'#2a2030')
    [p.oval(x+i*94*z,y+16*z,18*z,30*z,SKIN,lw=6*z) for i in (-1,1)]; p.shape([(x-92*z,y-20*z),(x-76*z,y-104*z),(x,y-138*z),(x+76*z,y-104*z),(x+92*z,y-20*z),(x+78*z,y+76*z),(x+40*z,y+118*z),(x-40*z,y+118*z),(x-78*z,y+76*z)],SKIN,lw=8*z,shade=(20*z,8*z)); p.shape([(x-94*z,y+6*z),(x-86*z,y-104*z),(x,y-156*z),(x+86*z,y-104*z),(x+94*z,y+6*z),(x+76*z,y+70*z),(x+30*z,y+88*z),(x-30*z,y+88*z),(x-76*z,y+70*z)],'#4c4a50',lw=8*z,hatch=40,rim='#8a8a9a')
def lens(p,x,y,r,open_=.5,refl=None):
    """camera eye: rings, blades, a hole in the middle"""
    c=p.c; p.oval(x,y,r,r,'#3a3d4c',lw=r*.07,shade=(r*.12,r*.12),rim='#c8d0e8'); p.oval(x,y,r*.84,r*.84,'#14141f',lw=r*.05,shade=None); [p.line([(x+math.cos(a)*r*.86,y+math.sin(a)*r*.86),(x+math.cos(a)*r*.97,y+math.sin(a)*r*.97)],r*.03,smooth_=False,taper=False) for a in np.linspace(0,6.1,30)]
    p.oval(x,y,r*.72,r*.72,'#4a2f7a',lw=r*.04,shade=(-r*.1,-r*.1)); q=r*.68; h=q*open_
    for k in range(7): a=k*2*math.pi/7; b=a+2*math.pi/7; p.shape([(x+math.cos(a)*q,y+math.sin(a)*q),(x+math.cos((a+b)/2)*q*1.02,y+math.sin((a+b)/2)*q*1.02),(x+math.cos(b)*q,y+math.sin(b)*q),(x+math.cos(b+.7)*h,y+math.sin(b+.7)*h),(x+math.cos(a+.7)*h,y+math.sin(a+.7)*h)],'#5a5f78' if k%2 else '#6b7090',smooth_=False,lw=r*.03,shade=(r*.02,r*.02))
    p.oval(x,y,h*1.02,h*1.02,'#07060e',lw=r*.035,shade=None)
    if refl: c.save(); c.arc(x,y,h*.98,0,7); c.clip(); c.new_path(); refl(c); c.restore(); c.new_path()
    c.save(); c.translate(x-r*.34,y-r*.40); c.rotate(-.7); c.scale(1,.5); c.arc(0,0,r*.17,0,7); fill(c,'#ffffff',.85); c.restore(); c.arc(x+r*.36,y+r*.36,r*.05,0,7); fill(c,'#ffffff',.6)
def sitter(p,x,y,z,strips=None,open_=.42,arms=True):
    """what walked out of the booth: folded grey skin, one lens for a face, a paper slot for a mouth"""
    if arms: p.shape([(x-60*z,y+110*z),(x-150*z,y+260*z),(x-260*z,y+420*z),(x-290*z,y+1200*z),(x+290*z,y+1200*z),(x+260*z,y+420*z),(x+150*z,y+260*z),(x+60*z,y+110*z)],'#3f4358',lw=10*z,shade=(60*z,10*z),hatch=140,rim='#8a92c0'); [p.line([(x+i*30*z,y+(300+j*70)*z),(x+i*110*z,y+(330+j*74)*z),(x+i*190*z,y+(300+j*80)*z)],7*z) for i in (-1,1) for j in range(5)]
    p.shape([(x-120*z,y-60*z),(x-104*z,y-180*z),(x-40*z,y-236*z),(x+40*z,y-236*z),(x+104*z,y-180*z),(x+120*z,y-60*z),(x+112*z,y+90*z),(x+74*z,y+200*z),(x-74*z,y+200*z),(x-112*z,y+90*z)],'#858aa0',lw=10*z,shade=(44*z,18*z),hatch=70,rim='#e8ecff')
    [p.line([(x-70*z,y+(-150-18*j)*z),(x,y+(-164-20*j)*z),(x+70*z,y+(-150-18*j)*z)],5*z) for j in range(3)]; [p.line([(x+i*106*z,y+(40+j*24)*z),(x+i*84*z,y+(52+j*26)*z),(x+i*70*z,y+(82+j*26)*z)],5*z) for i in (-1,1) for j in range(3)]
    lens(p,x,y-26*z,88*z,open_); p.box(x-62*z,y+112*z,124*z,30*z,'#0b0a12',lw=8*z,shade=None)
    if strips: strip(p,x,y+124*z,92*z,strips,.03)
def longhand(p,x,y,z,ang=0,mir=1):
    """grey hand with fingers that have a joint too many"""
    def f():
        for k in range(4): X=-46+k*30; p.arm([(X,40),(X-10+k*5,170),(X-4+k*6,300-abs(k-1.5)*20),(X+8+k*2,410-abs(k-1.5)*34)],[34,30,26,12],PALE,lw=7,shade=(6,0)); [p.line([(X-14+k*4,Y),(X+10+k*4,Y+4)],5) for Y in (165,290)]
        p.shape([(-40,-60),(40,-60),(66,20),(60,80),(-60,80),(-66,20)],PALE,lw=8,shade=(12,4),hatch=10); p.arm([(-50,10),(-104,90),(-96,210)],[34,28,12],PALE,lw=7)
    c=p.c; c.save(); c.translate(x,y); c.rotate(ang); c.scale(mir*z,z); f(); c.restore()
# ---------------- pictures inside the pictures: 800 x 860, printed in sepia ----------------
PW,PH=800,860; _pc={}
def printed(name):
    if name not in _pc:
        b=np.zeros((PH,PW,4),np.uint8); s=cairo.ImageSurface.create_for_data(memoryview(b.reshape(-1)),cairo.FORMAT_ARGB32,PW,PH,PW*4); c=cairo.Context(s); p=Pen(c,len(name)*7+3,lw=9); c.set_source_rgb(.1,.1,.12); c.paint(); PIC[name](p,c); s.flush()
        g=cv2.cvtColor(b[:,:,:3].copy(),cv2.COLOR_BGR2GRAY).astype(np.float32); g=255*np.clip(g*1.1/255+.02,0,1)**.78; y,x=np.mgrid[0:PH,0:PW]; g*=1-.55*(((x-PW/2)/(PW*.62))**2+((y-PH/2)/(PH*.62))**2)**1.4*.6; g=np.clip(g,0,255); b[:,:,0]=g*.70; b[:,:,1]=g*.87; b[:,:,2]=np.clip(g*1.02,0,255); b[:,:,3]=255; _pc[name]=(s,b)
    return _pc[name][0]
def put_pic(c,name,x,y,w): s=printed(name); c.save(); c.translate(x,y); c.scale(w/PW,w/PW); c.set_source_surface(s,0,0); c.get_source().set_filter(cairo.FILTER_GOOD if hasattr(cairo,'FILTER_GOOD') else 3); c.rectangle(0,0,PW,PH); c.fill(); c.restore()
def strip(p,x,y,w,names,ang=0):
    """paper strip hanging from its top middle (x,y)"""
    def f():
        fh=w*.84*PH/PW; H_=w*.09+(fh+w*.07)*len(names)+w*.10; p.box(-w/2,0,w,H_,PAPER,lw=max(4,w*.026),shade=(w*.03,w*.03))
        for i,nm in enumerate(names): Y=w*.09+i*(fh+w*.07); put_pic(p.c,nm,-w*.42,Y,w*.84); p.box(-w*.42,Y,w*.84,fh,'#000000',lw=max(3,w*.018),shade=None) if False else p.line([(-w*.42,Y),(w*.42,Y),(w*.42,Y+fh),(-w*.42,Y+fh)],max(3,w*.018),smooth_=False,closed=True,taper=False)
    rot(p,x,y,ang,1,f)
def bigpic(p,x,y,w,name,ang=0):
    """one print, centre x,y"""
    h=w*PH/PW; 
    def f(): p.box(-w*.55,-h*.5-w*.05,w*1.1,h+w*.17,PAPER,lw=13,shade=(16,16),hatch=8); put_pic(p.c,name,-w/2,-h/2,w); p.line([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],9,smooth_=False,closed=True,taper=False)
    rot(p,x,y,ang,1,f)
def P_plat(p,c):
    rect(c,0,0,PW,PH,'#5f6f74'); p.shape([(0,0),(0,860),(330,470),(330,330)],'#8fa6a0',smooth_=False,lw=8,shade=None); [p.line([(0,40+k*92),(330,342+k*14)],4,a=.6) for k in range(9)]; [p.line([(330-t*330,330-t*330),(330-t*330,470+t*390)],4,a=.6) for t in (.15,.35,.6,.85)]
    p.shape([(0,860),(330,470),(470,470),(620,860)],'#b7b7a8',smooth_=False,lw=9,shade=None); p.shape([(470,470),(500,470),(700,860),(620,860)],'#e8e0b0',smooth_=False,lw=7,shade=None); p.shape([(500,470),(800,470),(800,860),(700,860)],'#22222c',smooth_=False,lw=9,shade=None); p.shape([(0,0),(330,330),(520,330),(800,60),(800,0)],'#46525a',smooth_=False,lw=8,shade=None); p.shape([(484,472),(486,392),(508,360),(546,352),(588,372),(606,430),(610,474)],'#050509',lw=9,shade=None)
    for X,Y,z in ((210,120,1.2),(320,240,.7),(370,296,.42)): p.line([(X,Y-140*z),(X,Y)],6*z); glow(c,X,Y+20*z,190*z,'#ffffff',.6); p.shape([(X-60*z,Y+30*z),(X-26*z,Y),(X+26*z,Y),(X+60*z,Y+30*z)],'#ffffff',lw=7*z,shade=None)
    p.box(110,560,170,26,'#6a5a48',lw=8); [p.line([(X,586),(X,650)],9,smooth_=False) for X in (126,262)]
def P_stairs(p,c):
    rect(c,0,0,PW,PH,'#4a5558'); glow(c,400,170,420,'#ffffff',.55)
    for k in range(11): t=k/10; y=860-t*600; w=360-t*200; h=62-t*28; p.box(400-w,y-h,2*w,h,('#a4a89c','#8f948a')[k%2],lw=8-3*t,shade=(0,8))
    p.box(300,60,200,210,'#dfe4e4',lw=9,shade=None); p.shape([(0,860),(0,0),(240,150),(240,270),(40,860)],'#7f958f',smooth_=False,lw=9,hatch=20); p.shape([(800,860),(800,0),(560,150),(560,270),(760,860)],'#6a7f7a',smooth_=False,lw=9,hatch=20); [p.line([(400+i*380,640),(400+i*170,200)],17,smooth_=False,taper=False) for i in (-1,1)]; p.box(270,14,260,60,'#22222c',lw=8,shade=None); plain(c,'EXIT',400,62,50)
def P_street(p,c):
    vgrad(c,0,0,PW,PH,[(0,'#20222e',1),(.6,'#5a6068',1),(1,'#33363e',1)])
    for x,y,w,h,k in ((-60,520,240,330,0),(150,500,150,210,1),(520,500,140,220,0),(640,530,260,360,1)): p.box(x,y-h,w,h,('#4d5560','#3d434e')[k],lw=8,shade=(w*.2,0),hatch=10); [p.box(x+w*u,y-h*v,w*.2,h*.14,'#f4efd0' if (u+v)*10%3<1 else '#22242c',lw=5,shade=None) for u in (.2,.6) for v in (.85,.6,.35)]
    p.shape([(300,500),(500,500),(900,880),(-100,880)],'#2c2f38',smooth_=False,lw=9,shade=None); [p.oval(x,y,r*2.6,r*.5,'#9aa4ac',lw=5,shade=None) for x,y,r in ((330,700,34),(520,790,50),(420,600,18),(180,810,36))]
    for X,Y,z in ((190,190,1),(560,300,.6)): glow(c,X,Y,260*z,'#ffffff',.7); p.line([(X,Y),(X,Y+420*z)],15*z,smooth_=False,taper=False); p.shape([(X-36*z,Y+30*z),(X-24*z,Y-40*z),(X+24*z,Y-40*z),(X+36*z,Y+30*z)],'#ffffff',lw=8*z,shade=None)
    [p.line([(X,Y),(X-14,Y+70)],3.5,col='#e8eef2',a=.6,smooth_=False) for X,Y in ((p.r.uniform(0,820),p.r.uniform(0,820)) for _ in range(90))]
def P_door(p,c):
    rect(c,0,0,PW,PH,'#6a6458'); [p.line([(0,y),(800,y)],4,a=.4) for y in range(20,640,60)]; p.box(190,60,420,640,'#3a3430',lw=14); p.box(225,95,350,605,'#8f8a7c',lw=11,shade=(22,0),hatch=24); [p.box(x,y,120,h,'#7d786b',lw=8,shade=(8,8)) for x in (260,420) for y,h in ((130,190),(420,220))]; p.oval(400,350,24,24,'#f4efd0',lw=8); plain(c,'7',400,405,1); p.box(362,218,76,76,PAPER,lw=8,shade=None); plain(c,'7',400,280,72,'#1a1a20'); p.oval(545,410,22,22,'#e8dfb0',lw=8); p.box(0,700,800,200,'#4a453e',lw=11); p.shape([(230,740),(570,740),(620,820),(180,820)],'#a89a78',smooth_=False,lw=9,hatch=30); plain(c,'HOME',400,800,54,'#2a2622')
    p.box(660,130,60,90,'#22242c',lw=8,shade=None); p.shape([(80,700),(90,560),(150,560),(160,700)],'#9a8a70',lw=9,hatch=8); [p.foliage(120+i*40,500+abs(i)*20,44,74,'#5a6a58',lobes=7,leaves=5) for i in (-1,0,1)]
def P_kitchen(p,c):
    rect(c,0,0,PW,PH,'#6f7a7c'); rect(c,0,560,PW,300,'#4a4e50'); [p.line([(x,560),(x*1.6-240,860)],4,a=.5) for x in range(0,900,90)]; p.box(330,130,200,210,'#1a1c28',lw=11,shade=None); p.line([(430,130),(430,340)],8,smooth_=False); p.box(560,150,210,470,'#c9ccc4',lw=11,shade=(24,0)); p.line([(560,320),(770,320)],8); p.line([(590,200),(590,290)],11); p.line([(590,350),(590,450)],11); p.box(140,420,420,60,'#8d8a80',lw=10); p.box(150,480,400,130,'#7a766c',lw=10,hatch=8); p.oval(250,418,54,12,'#22242c',lw=7,shade=None); p.shape([(205,412),(222,336),(292,336),(308,412)],'#b7bab4',lw=8,hatch=4,smooth_=False); p.line([(222,336),(226,296),(288,296),(292,336)],9); p.line([(306,396),(340,350)],15)
    p.line([(400,0),(400,90)],7); glow(c,400,150,360,'#ffffff',.5); p.shape([(310,150),(370,84),(430,84),(490,150)],'#e8e4d0',lw=9); p.oval(410,690,230,62,'#a8967a',lw=10,shade=(0,12)); p.line([(410,740),(410,860)],26,smooth_=False,taper=False); p.box(330,628,54,54,PAPER,lw=7); p.oval(480,676,60,17,PAPER,lw=7); p.shape([(0,0),(110,0),(96,860),(0,860)],'#15151c',smooth_=False,lw=13,shade=None)
def P_bed(p,c):
    rect(c,0,0,PW,PH,'#4d5263'); [p.line([(x,0),(x,420)],4,a=.35) for x in range(30,800,70)]; p.box(560,60,170,230,'#aab4c8',lw=11,shade=None); p.line([(645,60),(645,290)],8,smooth_=False); p.line([(560,175),(730,175)],8,smooth_=False); glow(c,640,180,300,'#ffffff',.35); p.shape([(120,300),(160,200),(400,170),(640,200),(680,300),(680,470),(120,470)],'#5c5046',lw=12,hatch=26,shade=(20,10))
    p.shape([(190,440),(210,330),(400,300),(590,330),(610,440),(560,500),(240,500)],PAPER,lw=11,shade=(16,12)); me(p,400,440,.92,shut=True,mouth='',body=False,brow=0); p.shape([(110,600),(200,560),(400,580),(600,560),(690,600),(740,900),(60,900)],'#8b90a4',lw=12,hatch=60,shade=(30,-10)); p.shape([(110,600),(200,555),(400,572),(600,555),(690,600),(680,650),(400,630),(120,650)],PAPER,lw=9,hatch=8); [p.line([(200+k*110,680),(170+k*120,860)],6,a=.6) for k in range(5)]
def booth_in(p,c,g=1.0): rect(c,0,0,PW,PH,'#8d6a58'); [p.shape([(x,0),(x+70,0),(x+56,860),(x+8,860)],'#a67a62' if k%2 else '#7f5a4a',lw=7,smooth_=False,shade=None) for k,x in enumerate(range(-10,820,70))]; glow(c,400,300,700,'#ffffff',.35*g)
def P_me1(p,c): booth_in(p,c); me(p,400,380,1.45,(0,0),'',0,hands=None,arms=False)
def P_me2(p,c): booth_in(p,c); me(p,430,390,1.5,(3,-3),'smile',.3,hands=None,arms=False)
def P_me3(p,c): booth_in(p,c); me(p,370,380,1.55,(-6,2),'o',.8,hands=None,arms=False)
def girl(p,x,y,z,m,look): p.coat(x,y+138*z,z,'#c9b07a',lapel=False,pattern='stripe',hands=None,arms=False,neck='#d8b49a'); p.head(x,y,z,'#ecc8ac','#2a2028','long',look,None,.1); p.line([(x-34*z,y+82*z),(x,y+(82+m)*z),(x+34*z,y+82*z)],8*z); p.shape([(x-96*z,y-20*z),(x-92*z,y-120*z),(x,y-168*z),(x+92*z,y-120*z),(x+96*z,y-20*z),(x+60*z,y-62*z),(x,y-74*z),(x-60*z,y-62*z)],'#2a2028',lw=7*z,hatch=10)
def P_g1(p,c): booth_in(p,c); girl(p,400,390,1.45,24,(0,0))
def P_g2(p,c): booth_in(p,c); girl(p,350,400,1.55,30,(8,0)); p.arm([(690,860),(680,640),(640,560)],[90,80,60],'#ecc8ac',lw=9); [p.arm([(640+i*18,560),(640+i*44,430)],[34,26],'#ecc8ac',lw=8) for i in (-1,1)]
def P_g3(p,c): booth_in(p,c); girl(p,440,380,1.7,16,(-7,-5))
def back(z,y,sit=0):
    def f(p,c):
        rect(c,0,0,PW,PH,'#4a5558'); [p.line([(0,k*62),(800,k*62)],4,a=.45) for k in range(9)]; rect(c,0,560,PW,300,'#33363e'); p.line([(0,560),(800,560)],9); booth(p,620-(z-.4)*120,720,.62+(z-.35)*.35,shut=True); glow(c,400,300,500,'#ffffff',.18); meback(p,330+z*40,y,z,h=700 if z<.6 else 1200,legs=300 if z<.6 else None)
    return f
def P_blank(p,c): rect(c,0,0,PW,PH,'#1c1a22'); glow(c,420,380,360,'#7a7480',.5); p.shape([(330,860),(300,560),(360,470),(340,330),(410,250),(490,330),(470,470),(540,560),(520,860)],'#16141b',lw=.1,outline=False,shade=None)
PIC=dict(blank=P_blank,plat=P_plat,stairs=P_stairs,street=P_street,door=P_door,kitchen=P_kitchen,bed=P_bed,me1=P_me1,me2=P_me2,me3=P_me3,g1=P_g1,g2=P_g2,g3=P_g3,b1=back(.36,320),b2=back(.62,300),b3=back(1.15,340),b4=back(2.2,500))
# ---------------- places ----------------
def tiles(L,seed,col=MINT,floor=1300,band=True,size=96):
    p=Pen(L.c,seed); c=L.c; rect(c,-B,-B,LW,LH,col)
    for j,y in enumerate(range(-B,floor,size//2)): p.line([(-B,y),(W+B,y+p.r.uniform(-2,2))],4,a=.55,taper=False,smooth_=False); [p.line([(x,y),(x,y+size//2)],4,a=.5,taper=False,smooth_=False) for x in range(-B-(j%2)*size//2,W+B,size)]
    for _ in range(26): X,Y=p.r.integers(-2,13)*size-(0),p.r.integers(0,max(1,floor//48))*48-20; rect(c,X+3,Y+3,size-6,size//2-6,p.r.choice(['#5f9484','#7fb5a2','#4f8074']),.6)
    if band: p.box(-B,floor-190,LW,70,ORNG,lw=9,shade=(0,8))
    p.box(-B,floor,LW,1400,'#39405a',lw=12,shade=(0,18),hatch=40); [p.line([(540+(x-540)*.8,floor+10),(540+(x-540)*2.4,2200)],5,a=.5,smooth_=False) for x in range(-300,1500,170)]; [p.line([(-B,floor+y),(W+B,floor+y)],5,a=.5,smooth_=False) for y in (70,180,340,560)]; vgrad(c,-B,-B,LW,700,[(0,'#07060f',.75),(1,'#07060f',0)]); return p
def booth(p,x,y,z,shut=True,lit=True,strips=None,dark=False):
    """x = middle, y = floor"""
    c=p.c; b=CREAM if not dark else '#6f6a62'
    if lit: glow(c,x,y-760*z,900*z,GLOW,.5)
    p.box(x-330*z,y-840*z,660*z,820*z,b,lw=12*z,shade=(40*z,0),hatch=24,rim='#fff6d8'); p.box(x-350*z,y-960*z,700*z,130*z,ORNG if not dark else '#7a3a24',lw=12*z,shade=(0,16*z)); plain(c,'PHOTOS',x,y-862*z,104*z,'#fff3c8' if lit else '#8a7a70')
    [p.oval(x+(-330+k*60)*z,y-960*z,13*z,13*z,'#fff3c8' if lit else '#4a4650',lw=5*z,shade=None) for k in range(12)]
    p.box(x-20*z,y-790*z,310*z,740*z,'#17131f',lw=11*z,shade=None); p.box(x+90*z,y-250*z,90*z,24*z,'#8a8d9c',lw=7*z); p.line([(x+135*z,y-226*z),(x+135*z,y-60*z)],16*z,smooth_=False,taper=False)
    p.line([(x-26*z,y-774*z),(x+296*z,y-774*z)],13*z,smooth_=False,taper=False); xs=range(6) if shut else range(2)
    for k in xs: p.shape([(x+(-14+k*51)*z,y-770*z),(x+(37+k*51)*z,y-770*z),(x+(42+k*51)*z,y-300*z),(x+(12+k*51)*z,y-284*z),(x+(-16+k*51)*z,y-300*z)],(ORNG,'#b84c20')[k%2],smooth_=False,lw=8*z,shade=(12*z,0),hatch=5)
    strip(p,x-250*z,y-800*z,92*z,('g1','g2','g3','plat'),0) if z>.5 else p.box(x-296*z,y-800*z,92*z,380*z,PAPER,lw=6*z); p.box(x-170*z,y-790*z,120*z,170*z,'#9fc4c8' if lit else '#4a5a60',lw=9*z,shade=None); p.line([(x-150*z,y-650*z),(x-80*z,y-770*z)],6*z,col='#ffffff',a=.6)
    p.box(x-176*z,y-540*z,130*z,170*z,'#8a8d9c',lw=9*z); p.box(x-140*z,y-500*z,58*z,20*z,'#0b0a12',lw=6*z,shade=None); p.box(x-300*z,y-330*z,250*z,240*z,b,lw=8*z,shade=(8*z,8*z)); plain(c,'4 FOR 2',x-175*z,y-190*z,54*z,'#2a2030')
    if strips: strip(p,x-111*z,y-490*z,54*z,strips,0)
def bulb(p,x,y,z=1): p.line([(x,-B),(x,y)],9,smooth_=False,taper=False); glow(p.c,x,y+40*z,800*z,GLOW,.42); p.shape([(x-110*z,y+50*z),(x-60*z,y),(x+60*z,y),(x+110*z,y+50*z)],'#3a3d4c',lw=9*z,rim='#c8d0e8'); p.oval(x,y+58*z,52*z,28*z,'#fff3c8',lw=7*z,shade=None)
def thumb(p,x,y,z,m,sleeve=True):
    if sleeve: p.arm([(x+m*330*z,y+760*z),(x+m*240*z,y+420*z),(x+m*120*z,y+190*z)],[260*z,220*z,170*z],NAVY,lw=13,hatch=12,rim='#9fb4ee')
    p.shape([(x+m*150*z,y+240*z),(x+m*30*z,y+210*z),(x+m*10*z,y+110*z),(x+m*70*z,y+40*z),(x+m*170*z,y+90*z),(x+m*210*z,y+190*z)],SKIN,lw=12,shade=(m*14,12),hatch=6); p.arm([(x+m*110*z,y+120*z),(x+m*30*z,y+50*z),(x-m*50*z,y+10*z)],[86*z,76*z,56*z],SKIN,lw=12,shade=(8,12)); p.shape([(x-m*70*z,y-8*z),(x-m*24*z,y-10*z),(x-m*22*z,y+24*z),(x-m*66*z,y+22*z)],'#c99a86',lw=6,shade=None)
# ---------------- shots ----------------
def S_booth():
    A=Layer(.7); p=tiles(A,1); p.box(400,110,360,100,INK_,lw=11); plain(A.c,'WELLGATE',580,182,62); p.oval(930,300,92,92,PAPER,lw=13,shade=(14,12)); p.line([(930,300),(930,236)],12); p.line([(930,300),(970,316)],12); p.box(-140,1130,330,40,'#7a5a3a',lw=11); [p.box(x,1170,24,150,'#22242c',lw=8) for x in (-60,130)]
    M=Layer(1.0); q=Pen(M.c,2); booth(q,570,1380,1.16); F=Layer(1.4); f=Pen(F.c,3); bulb(f,180,90,.9); f.box(1010,-B,190,LH,'#4a6a68',lw=14,shade=(-40,0),hatch=30); return Shot([A,M,F],(1.0,1.18,30,-20,0,0),focus=(560,840),seed=1,word_y=1530)
def S_three():
    A=Layer(.7); p=tiles(A,4,floor=2100,band=False); vgrad(A.c,-B,-B,LW,LH,[(0,'#120f22',.55),(1,'#120f22',.65)]); M=Layer(1.0); q=Pen(M.c,5); glow(M.c,540,700,800,GLOW,.3); strip(q,560,-20,400,('g1','g2','g3','plat'),.02); thumb(q,730,1330,1.0,1)
    return Shot([A,M],(1.0,1.04,0,0,40,-50),focus=(540,900),seed=2,punch=(2.05,540,1255,1560),word_y=1660)
def S_me():
    A=Layer(.7); p=tiles(A,6); booth(p,840,1400,1.05,shut=False,dark=False); M=Layer(1.0); q=Pen(M.c,7); bulb(q,200,120,.8); me(q,430,760,1.35,(7,2),'smile',-.2,arms=False,hands=None); q.arm([(590,1120),(760,1250),(730,1010)],[140,120,96],NAVY,lw=11,rim='#9fb4ee'); q.box(716,640,34,220,'#aab0c0',lw=9,rim='#ffffff'); q.shape([(700,850),(766,850),(772,1010),(694,1010)],ORNG,lw=9,hatch=6); q.hand(730,1016,1.4,SKIN,math.pi,1)
    q.arm([(270,1120),(150,1300),(180,1480)],[140,120,100],NAVY,lw=11,rim='#9fb4ee'); q.box(20,1500,340,190,'#a83a2a',lw=13,hatch=12,rim='#f08a7a'); q.line([(110,1500),(120,1440),(260,1440),(270,1500)],18,smooth_=False,taper=False); q.hand(186,1420,1.4,SKIN,0,1); return Shot([A,M],(1.0,1.14,18,-18,0,0),focus=(480,800),seed=3,word_y=1400)
def held(seed,name,ang,bg,x=540,y=760,w=800,th=True,mv=(1.0,1.15,0,0,0,0),wy=1500):
    A=Layer(.7); bg(A); M=Layer(1.0); q=Pen(M.c,seed); bigpic(q,x,y,w,name,ang)
    if th: thumb(q,x+w*.46,y+w*.52,.95,1); thumb(q,x-w*.46,y+w*.54,.95,-1)
    return Shot([A,M],mv,focus=(540,780),seed=seed,word_y=wy)
def bg_tile(A): tiles(A,8,floor=1400); vgrad(A.c,-B,-B,LW,LH,[(0,'#120f22',.5),(1,'#120f22',.5)])
def bg_curt(A):
    p=Pen(A.c,9); [p.shape([(x,-B),(x+130,-B),(x+118,2200),(x+14,2200)],(ORNG,'#b04a20')[k%2],smooth_=False,lw=11,shade=(30,0),hatch=16) for k,x in enumerate(range(-280,1400,130))]; vgrad(A.c,-B,-B,LW,LH,[(0,'#120f22',.45),(.5,'#120f22',.15),(1,'#120f22',.6)])
def bg_bench(A):
    p=Pen(A.c,10); rect(A.c,-B,-B,LW,LH,'#2b5a58'); [p.line([(-B,y),(W+B,y+8)],6,a=.6) for y in range(-200,2200,150)]; [(p.oval(x,y,24,24,'#aab0c0',lw=8,shade=(5,5)),p.line([(x-14,y-8),(x+14,y+8)],7)) for x,y in ((60,1500),(170,1600),(940,120),(1010,1480),(830,1620),(90,130))]; p.box(850,1250,40,460,'#aab0c0',lw=9); p.box(836,1560,68,260,ORNG,lw=9,hatch=8)
def S_plat(): return held(11,'plat',-.04,bg_tile)
def S_stairs(): return held(12,'stairs',.07,bg_curt,th=False,mv=(1.06,1.18,-14,14,0,0))
def S_street(): return held(13,'street',-.06,bg_bench,th=False,mv=(1.12,1.26,14,-14,0,0))
def S_boss():
    A=Layer(.7); p=Pen(A.c,14); rect(A.c,-B,-B,LW,LH,'#4b4a78'); [p.box(-B+k*170,900,160,1400,'#38375c',lw=9,shade=(12,0)) for k in range(10)]; p.box(80,170,520,520,PAPER,lw=14)
    for col,P in ((ORNG,[(110,560),(260,420),(400,420),(570,250)]),('#2f8a7a',[(120,250),(300,300),(420,480),(560,640)]),('#4a5ac0',[(110,400),(260,420),(420,300),(560,420)])): p.line(P,20,smooth_=False,col=col,taper=False); [p.oval(a,b,15,15,'#ffffff',lw=7,shade=None) for a,b in P[1:3]]
    M=Layer(1.0); q=Pen(M.c,15); bulb(q,820,110,.9); x,y,z=580,760,1.45; q.coat(x,y+138*z,z,'#e4dcc4',lapel=False,arms=False,hands=None,neck='#d09a80',w=1.4,rim='#ffffff'); q.shape([(x-20*z,y+160*z),(x+20*z,y+160*z),(x+38*z,y+420*z),(x,y+480*z),(x-38*z,y+420*z)],'#2f8a7a',smooth_=False,lw=10,hatch=6,shade=(8,0)); [q.shape([(x+i*4*z,y+170*z),(x+i*40*z,y+130*z),(x+i*84*z,y+160*z),(x+i*50*z,y+216*z)],'#f2ecd8',smooth_=False,lw=9) for i in (-1,1)]
    q.oval(x,y+90*z,104*z,84*z,'#dba48a',lw=10,shade=(16,8)); q.head(x,y,z,'#dba48a','#6a3a22','bald',(-7,3),None,-.5,age=1,lw=1) if False else q.head(x,y,z,'#dba48a','#6a3a22','bald',(-7,3),None,-.5,age=1,eye=20); [q.line([(x+(-70+k*20)*z,y-118*z),(x+(-40+k*20)*z,y-150*z),(x+(10+k*16)*z,y-128*z)],6*z,col='#6a3a22') for k in range(4)]; q.line([(x-30*z,y+92*z),(x,y+84*z),(x+36*z,y+90*z)],8*z)
    q.box(-B,1500,LW,700,'#6a4a34',lw=13,hatch=30,rim='#c99a62'); q.arm([(x-190*z,y+290*z),(x-300*z,y+430*z),(x-230*z,y+270*z)],[130*z,110*z,84*z],'#e4dcc4',lw=11); q.hand(x-228*z,y+270*z,1.6,'#dba48a',math.pi-.1,-1); q.arm([(x+200*z,y+290*z),(x+270*z,y+440*z),(x+130*z,y+500*z)],[130*z,110*z,84*z],'#e4dcc4',lw=11); q.box(x+20*z,y+420*z,90*z,100*z,ORNG,lw=10,hatch=4); q.hand(x+120*z,y+480*z,1.4,'#dba48a',1.4,1)
    return Shot([A,M],(1.0,1.13,-14,14,0,0),focus=(560,820),seed=16,word_y=1610)
def S_open():
    def inside(seed):
        A=Layer(.8); p=Pen(A.c,seed); rect(A.c,-B,-B,LW,LH,'#24304a'); p.box(40,60,1000,1500,'#4a5678',lw=18,hatch=30,shade=(30,20)); M=Layer(1.0); q=Pen(M.c,seed+1); c=M.c; glow(c,300,200,900,GLOW,.35)
        for k in range(12): Y=130+k*60; q.arm([(90,Y),(300+q.r.uniform(-90,90),Y+q.r.uniform(60,260)),(600+q.r.uniform(-90,90),Y+q.r.uniform(-90,160)),(1000,Y+q.r.uniform(-60,200))],[16]*4,(ORNG,'#e0b84a','#2f8a7a','#a83a4a')[k%4],lw=6,shade=(0,4))
        for gx,gy,r in ((220,430,130),(410,560,84),(860,300,104)): n=14; q.shape([(gx+math.cos(a)*r*(1 if i%4<2 else .82),gy+math.sin(a)*r*(1 if i%4<2 else .82)) for i,a in enumerate(np.linspace(0,2*math.pi,4*n+1)[:-1])],'#b8a060',smooth_=False,lw=9,shade=(12,12),hatch=10); q.oval(gx,gy,r*.35,r*.35,'#4a5678',lw=9)
        [q.box(120,1180+k*90,840,56,'#8a8d9c',lw=10,shade=(0,14),rim='#ffffff') for k in range(3)]; strip(q,820,560,120,('g1','g2','g3','plat'),-.1); q.box(330,680,400,400,'#2b2e3e',lw=15,shade=(20,20),hatch=16,rim='#9fb4ee'); lens(q,530,880,165,.5); return A,M,q
    A,M,q=inside(17); q.hand(1010,1230,2.4,SKIN,1.9,1); q.arm([(1330,1500),(1180,1370),(1060,1250)],[250,220,170],NAVY,lw=13,hatch=10,rim='#9fb4ee')
    return Shot([A,M],(1.0,1.08,-10,10,0,0),focus=(530,860),seed=18,punch=(2.1,530,880,1480),word_y=1560)
def face_in(seed,exp,x,z,mouth,brow,look,mv=(1.0,1.08,0,0,0,0),wy=1420,pull=False):
    A=Layer(.75); bg_curt(A); M=Layer(1.0); q=Pen(M.c,seed); glow(M.c,540,500,1000,'#fff6e0',exp); me(q,x,780,z,look,mouth,brow,arms=False,hands=None)
    if pull: q.arm([(x+150*z,1130),(1010,1230),(960,820)],[190,160,120],NAVY,lw=12,hatch=10,rim='#9fb4ee'); [q.arm([(910+k*40,800),(906+k*42,720),(930+k*40,730)],[48,50,42],SKIN,lw=9) for k in range(4)]; q.shape([(900,770),(1060,770),(1050,880),(916,880)],SKIN,lw=10,shade=(14,8))
    return A,M,mv,wy
def S_sit():
    A,M,mv,wy=face_in(19,.12,440,1.5,'',.4,(9,0),pull=True); F=Layer(1.3); f=Pen(F.c,20); f.box(-B,1600,LW,600,'#4a5678',lw=14,hatch=12); f.box(-B,-B,LW,330,'#4a5678',lw=14,hatch=12,shade=(0,-20)); [f.box(x,120,150,90,'#fff3c8',lw=11,shade=None) for x in (190,465,740)]; return Shot([A,M,F],(1.0,1.12,12,-12,0,0),focus=(500,800),seed=21,word_y=1450)
def flash(img,t,p): k=max(0,1-t/.30); return cv2.addWeighted(img,1,np.full_like(img,(225,245,255)),.85*k,0)
def fl(seed,x,z,mouth,brow,look):
    A,M,mv,wy=face_in(seed,.55,x,z,mouth,brow,look); s=Shot([A,M],mv,focus=(540,800),seed=seed,word_y=1480); s.live=flash; return s
def S_f1(): return fl(22,540,1.6,'',0,(0,0))
def S_f2(): return fl(23,600,1.9,'smile',.3,(2,-2))
def S_f3(): return fl(24,500,2.3,'o',1,(0,0))
def slotshot(seed,names,dark=False,hand=True,l=1.0):
    A=Layer(.8); p=Pen(A.c,seed); rect(A.c,-B,-B,LW,LH,CREAM if not dark else '#5a5870'); [p.line([(x,-B),(x,2200)],6,a=.5,smooth_=False) for x in (110,960)]; [p.oval(x,y,15,15,'#8a8d9c',lw=7) for x in (60,1010) for y in range(-200,2100,230)]; p.box(-B,-B,LW,420,ORNG if not dark else '#6a3424',lw=14,shade=(0,24),hatch=16); plain(A.c,'YOUR PICTURES',540,110,92,'#fff3c8' if not dark else '#8a7a88')
    M=Layer(1.0); q=Pen(M.c,seed+1); q.box(230,300,620,1130,'#8a8d9c' if not dark else '#46485e',lw=16,shade=(24,20),hatch=20,rim='#ffffff' if not dark else '#9fb4ee'); q.box(290,360,500,1010,'#1a1824',lw=13,shade=None)
    if dark: glow(M.c,540,470,700,'#ff8a3a',.55)
    c=M.c; c.save(); c.rectangle(290,440,500,1300); c.clip(); c.new_path(); strip(q,540,440-(1-l)*1000,270,names,.0); c.restore(); q.box(320,390,440,60,'#3a3d4c',lw=11,rim='#c8d0e8'); 
    if hand: q.arm([(1100,1980),(960,1700),(790,1470)],[270,230,170],NAVY,lw=13,hatch=12,rim='#9fb4ee'); q.hand(800,1500,2.5,SKIN,math.pi-.55,1)
    return A,M
def S_door():
    A,M=slotshot(25,('me1','me2','me3'),l=.93); a=Shot([A,M],(1.0,1.10,0,0,0,20),focus=(540,900),seed=26,word_y=1600); return Swap(a,held(27,'door',.03,bg_tile,w=860,mv=(1.04,1.24,0,0,0,0)))
def S_kitchen():
    A=Layer(.7); bg_tile(A); M=Layer(1.0); q=Pen(M.c,28); bigpic(q,560,640,740,'kitchen',.05); thumb(q,890,1030,.95,1,True); F=Layer(1.25); f=Pen(F.c,29); meback(f,250,1500,1.3,arms=False); return Shot([A,M,F],(1.0,1.16,-20,20,0,0),focus=(560,760),seed=30,word_y=1240)
def S_bed():
    s=held(31,'bed',-.03,bg_curt,w=900,mv=(1.0,1.08,0,0,0,0),wy=1560); s.pu=(2.25,540,770,1500); return s
def S_know():
    A=Layer(.7); p=tiles(A,32,floor=1500); M=Layer(1.0); q=Pen(M.c,33,lw=8); glow(M.c,180,500,800,GLOW,.4); me(q,540,800,2.0,(0,0),'o',1.5,arms=False,hands=None,eye=27); a=Shot([A,M],(1.0,1.16,0,0,0,0),focus=(540,800),seed=34,word_y=1430)
    C=Layer(.8); p=Pen(C.c,35); rect(C.c,-B,-B,LW,LH,'#4a5678'); [p.oval(x,y,15,15,'#8a8d9c',lw=7) for x in (60,1010) for y in range(-200,2100,230)]; D=Layer(1.0); q=Pen(D.c,36); [q.box(x,150,230,170,'#6a6878',lw=13,shade=(10,10),hatch=8) for x in (130,425,720)]; q.box(210,420,660,560,'#17131f',lw=18,shade=(24,24),hatch=12); lens(q,540,690,190,.06)
    for x0,y0,sx,sy in ((210,420,1,1),(870,980,-1,-1)):                       # nobody has used it for years: cobwebs
        [q.line([(x0,y0),(x0+sx*math.cos(a)*300,y0+sy*math.sin(a)*300)],4,col='#c8d0e8',a=.8) for a in (.1,.5,.9,1.4)]; [q.line([(x0+sx*math.cos(a)*r,y0+sy*math.sin(a)*r) for a in (.1,.3,.5,.7,.9,1.15,1.4)],3.5,col='#c8d0e8',a=.8) for r in (90,160,240)]
    q.box(300,1090,480,150,'#8a8d9c',lw=13,hatch=10); q.oval(400,1165,42,42,'#5a1c1c',lw=10,shade=(6,6)); plain(D.c,'READY',600,1192,74,'#2a2030'); return Swap(a,Shot([C,D],(1.0,1.2,0,0,0,0),focus=(540,700),seed=37,word_y=1430))
def S_eyes():
    A=Layer(.8); p=Pen(A.c,38); rect(A.c,-B,-B,LW,LH,'#3d3a5e'); [p.line([(x,-B),(x,2200)],5,a=.4,smooth_=False) for x in range(-240,1340,120)]; p.box(170,-B,740,LH,'#1d1a30',lw=18,shade=None); p.shape([(210,-B),(870,-B),(870,2200),(210,2200)],'#0a0914',smooth_=False,lw=13,shade=None); M=Layer(1.0); q=Pen(M.c,39); glow(M.c,560,620,460,'#8f9ae0',.35); lens(q,560,600,96,.2); [longhand(q,836,900+k*0,1.0,1.5,1) for k in (0,)]; F=Layer(1.2); f=Pen(F.c,40); f.shape([(860,-B),(W+B,-B),(W+B,2200),(860,2200)],'#7a5a3a',smooth_=False,lw=16,hatch=60,shade=(30,0),rim='#e0a868'); f.oval(930,1130,40,40,'#e0b84a',lw=11)
    a=Shot([A,M,F],(1.0,1.12,0,0,0,0),focus=(560,700),seed=41,word_y=1430)
    C=Layer(.9); p=Pen(C.c,42); rect(C.c,-B,-B,LW,LH,PALE); [p.line([(p.r.uniform(-B,W+B),y),(p.r.uniform(-B,W+B),y+30),(p.r.uniform(-B,W+B),y)],7,a=.6) for y in range(-240,2100,60)]; vgrad(C.c,-B,-B,LW,LH,[(0,'#120f22',.55),(.5,'#120f22',.1),(1,'#120f22',.65)]); D=Layer(1.0); q=Pen(D.c,43)
    def ref(c): put_pic(c,'bed',540-330,760-355,660)
    lens(q,540,760,500,.62,ref); return Swap(a,Shot([C,D],(1.0,1.24,0,0,0,0),focus=(540,760),seed=44,sway=9,word_y=1480))
def S_out():
    A=Layer(.7); p=tiles(A,45,floor=1080); M=Layer(1.0); q=Pen(M.c,46); booth(q,680,1240,1.0,shut=False); c=M.c
    for k,(X,Y,z) in enumerate(((760,1290,.5),(600,1350,.62),(640,1470,.80),(400,1560,1.0),(420,1740,1.25))):          # long wet prints, coming our way
        m=1 if k%2 else -1; q.shape([(X-22*z,Y-70*z),(X,Y-86*z),(X+22*z,Y-70*z),(X+24*z,Y-10*z),(X+42*z,Y+50*z),(X+24*z,Y+72*z),(X-24*z,Y+72*z),(X-42*z,Y+50*z),(X-24*z,Y-10*z)],'#7fa6ba',lw=5*z,shade=None); [q.arm([(X+(-32+j*21)*z,Y+58*z),(X+(-46+j*31)*z,Y+(132-abs(j-1.5)*12)*z)],[24*z,16*z],'#7fa6ba',lw=5*z,shade=None) for j in range(4)]
    F=Layer(1.3); f=Pen(F.c,47); bulb(f,200,150,.9); return Shot([A,M,F],(1.18,1.0,20,-20,-60,20),focus=(620,900),seed=48,word_y=885)
def S_plug():
    A=Layer(.75); p=tiles(A,49,floor=1500,band=False); p.box(120,560,330,420,PAPER,lw=14,shade=(18,18),hatch=8); p.oval(285,770,104,104,'#c9c2ac',lw=11,shade=(-10,-10)); [p.oval(285+i*42,770,15,20,'#0b0a12',lw=6,shade=None) for i in (-1,1)]; M=Layer(1.0); q=Pen(M.c,50); glow(M.c,430,770,360,'#fff3c8',.6); [q.line([(400,770),(400+math.cos(a)*90,770+math.sin(a)*90),(400+math.cos(a+.2)*170,770+math.sin(a+.2)*170)],9,col='#fff3c8',smooth_=False) for a in (-1.2,-.6,.1,.8,1.4)]
    q.arm([(1320,1240),(1100,1160),(960,960),(800,790)],[36]*4,'#1a1824',lw=9,shade=None); [q.box(560,Y,90,22,'#d9c07a',lw=8) for Y in (720,790)]; q.shape([(640,680),(760,690),(830,740),(830,800),(760,846),(640,850)],'#2b2e3e',smooth_=False,lw=12,hatch=10,rim='#9fb4ee'); q.arm([(1300,560),(1080,660),(900,720)],[250,210,150],NAVY,lw=13,hatch=12,rim='#9fb4ee'); q.hand(890,720,2.5,SKIN,1.65,-1); return Shot([A,M],(1.0,1.14,26,-16,0,0),focus=(560,780),seed=51,word_y=1400)
def S_print():
    A,M=slotshot(52,('blank','blank','blank','blank'),dark=True,hand=False,l=.36); return Shot([A,M],(1.05,1.22,0,0,-10,10),focus=(540,620),seed=53,word_y=1520)
def S_all():
    A=Layer(.7); p=Pen(A.c,54); rect(A.c,-B,-B,LW,LH,INK_); glow(A.c,540,700,900,'#4a5ac0',.4); M=Layer(1.0); q=Pen(M.c,55); glow(M.c,540,700,800,GLOW,.25); strip(q,540,40,390,('b1','b2','b3','b4'),-.02); thumb(q,740,1360,1.0,1); thumb(q,340,1390,1.0,-1); return Shot([A,M],(1.0,1.14,0,0,130,-130),focus=(540,860),seed=56,word_y=1690)
def S_end():
    def me_strip(q,x,y,z,look):
        me(q,x,y,z,look,'o',1.5,arms=False,hands=None,eye=27)
    A=Layer(.7); p=tiles(A,57,floor=1500); vgrad(A.c,-B,-B,LW,LH,[(0,'#0a0818',.75),(1,'#0a0818',.6)]); M=Layer(1.0); q=Pen(M.c,58); glow(M.c,300,1100,700,GLOW,.4); me_strip(q,540,780,1.55,(-2,13)); q.arm([(300,1200),(230,1500),(400,1380)],[190,160,120],NAVY,lw=12,rim='#9fb4ee'); q.box(470,1200,150,420,PAPER,lw=10,hatch=16,rim='#ffffff'); q.arm([(780,1200),(860,1500),(690,1380)],[190,160,120],NAVY,lw=12,rim='#9fb4ee'); q.hand(420,1390,1.7,SKIN,-1.4,1); q.hand(670,1390,1.7,SKIN,1.4,-1); a=Shot([A,M],(1.0,1.10,0,0,0,0),focus=(540,800),seed=59,word_y=1700)
    C=Layer(.7); p=tiles(C,60,floor=1700); vgrad(C.c,-B,-B,LW,LH,[(0,'#0a0818',.7),(1,'#0a0818',.6)]); S_=Layer(.9); s=Pen(S_.c,61); glow(S_.c,600,460,800,'#8f9ae0',.5); sitter(s,610,560,1.9,('b4','b4','b3'),open_=.55); s.arm([(1130,1250),(1010,1180),(860,1300),(740,1500)],[190,170,120,100],'#3f4358',lw=12,hatch=30,rim='#8a92c0'); D=Layer(1.1); q=Pen(D.c,62); me_strip(q,400,1200,1.7,(13,-3)); [q.arm([(770-k*46,1470-k*6),(716-k*56,1500-k*4),(672-k*60,1590),(680-k*58,1700-k*8),(690-k*56,1800-k*26)],[50,48,42,36,12],'#858aa0',lw=9,shade=(9,4),rim='#e8ecff') for k in range(4)]; [q.line([(654-k*60,1590),(690-k*60,1596)],6) for k in range(4)]; return Swap(a,Shot([C,S_,D],(1.0,1.36,0,0,0,10),focus=(590,640),seed=63,sway=11,word_y=1010))
DIM=dict(bed=.82,three=.86,end=1.12,booth=.86,me=.84,boss=.60,door=.62,know=.80,plug=.66,out=.74,sit=.95,eyes=1.1,stairs=.92,plat=.92)
def dim(k,f):
    def g():
        s=f(); m=DIM.get(k,1); s.g*=m
        for q in (getattr(s,'a',None),getattr(s,'b',None)):
            if q and q.live: pass
        return s
    return g
SHOTS={k[2:]:dim(k[2:],v) for k,v in list(globals().items()) if k.startswith('S_')}
if __name__=='__main__':
    if sys.argv[1]=='still':
        T=[]
        for i in sys.argv[3:]:
            i,cl=(i[:-1],True) if i.endswith('+') else (i,False); s=SHOTS[i](); im=grade(s.frame(.6,.45 if i[0]=='f' else 1.0,cl),s.g); print(i,cl,'mean %.0f'%im.mean()); im=word(im,i,(s.pu[3] if cl and len(s.pu)>3 else s.wy) or 1240); T.append(cv2.resize(im,(486,864),interpolation=cv2.INTER_AREA))
        T+=[np.zeros_like(T[0])]*(-len(T)%4); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[j:j+4]) for j in range(0,len(T),4)]))
    else: render(SHOTS,'v.mp4')
