from inkx import *
KR='#b8864e'; KR2='#8f6234'; KRL='#dcae72'; BONE='#f0e6c8'; RED='#d23a36'; AIR='#3a62a8'; CRM='#f2e8d0'; SK='#dcae8c'; OX='#8a2f3e'; MNT='#8ae0c4'; NGT='#171c38'; LIT='#ffd98a'; HAIR='#3a2822'; WALL='#4a5a86'; STR='#e8d8b0'
# ---------------- people ----------------
def part(p,x,y,z): p.shape([(x-96*z,y-4*z),(x-106*z,y-80*z),(x-74*z,y-150*z),(x-6*z,y-176*z),(x+70*z,y-158*z),(x+106*z,y-90*z),(x+96*z,y-4*z),(x+82*z,y-70*z),(x+20*z,y-92*z),(x-44*z,y-118*z),(x-70*z,y-76*z)],HAIR,lw=8*z,hatch=16,rim='#a08070'); p.line([(x-44*z,y-118*z),(x-36*z,y-150*z),(x-16*z,y-172*z)],6*z)
def specs(p,x,y,z,col='#1a1a20'): [p.line([(x+i*36*z+math.cos(a)*36*z,y+math.sin(a)*36*z) for a in np.linspace(0,6.28,15)[:-1]],9*z,closed=True,col=col) for i in (-1,1)]; [p.line([(x+i*72*z,y-4*z),(x+i*92*z,y-8*z)],7*z,col=col) for i in (-1,1)]
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,eye=25,**k):
    """quiet man, round glasses, side parting, oxblood cardigan"""
    if body: p.coat(x,y+138*z,z,OX,shirt=CRM,tie='#3a5a8a',hands=k.pop('hands',SK),neck='#b0806a',rim='#f09aa0',**k); [p.oval(x+16*z,y+(430+j*90)*z,10*z,10*z,KRL,lw=5*z) for j in range(3)]
    p.head(x,y,z,SK,HAIR,'bare',look,None,brow,eye=eye); part(p,x,y,z); specs(p,x,y,z)
    if mouth=='worry': p.line([(x-28*z,y+98*z),(x-8*z,y+88*z),(x+12*z,y+89*z),(x+30*z,y+99*z)],8*z)
    elif mouth=='o': p.oval(x,y+98*z,19*z,22*z,'#1c0a0a',lw=6*z,shade=None)
    elif mouth=='grit': p.teeth(x,y+96*z,84*z,30*z,z,curve=-8*z)
    elif mouth=='shout': p.teeth(x,y+96*z,78*z,60*z,z,open_=1,curve=-6*z,n=6)
def packer(p,x,y,z,look=(0,0),open_=1.0,body=True):
    """the one who sends the parcels: a head wrapped in brown paper and string, jaw like a tape cutter"""
    if body:
        p.shape([(x-70*z,y+190*z),(x-210*z,y+240*z),(x-250*z,y+420*z),(x-230*z,y+1300*z),(x+230*z,y+1300*z),(x+250*z,y+420*z),(x+210*z,y+240*z),(x+70*z,y+190*z)],KR2,lw=11*z,hatch=50,shade=(40*z,10*z),rim=KRL); [p.line(P,9*z,col=STR,taper=False) for P in ([(x-230*z,y+360*z),(x,y+420*z),(x+240*z,y+350*z)],[(x-10*z,y+200*z),(x+6*z,y+700*z),(x,y+1290*z)],[(x-236*z,y+660*z),(x,y+700*z),(x+236*z,y+650*z)])]
    def inn(c): [p.line(P,5*z,a=.7) for P in ([(x-110*z,y-130*z),(x-40*z,y-60*z),(x-120*z,y+30*z)],[(x+120*z,y-120*z),(x+60*z,y-90*z),(x+112*z,y-10*z)],[(x-20*z,y-170*z),(x+10*z,y-90*z)],[(x-90*z,y+60*z),(x-60*z,y+110*z)],[(x+96*z,y+50*z),(x+70*z,y+90*z)])]
    p.shape([(x-118*z,y-120*z),(x-60*z,y-186*z),(x+20*z,y-176*z),(x+90*z,y-190*z),(x+126*z,y-110*z),(x+112*z,y+10*z),(x+124*z,y+110*z),(x+70*z,y+226*z),(x-60*z,y+230*z),(x-122*z,y+120*z),(x-106*z,y+10*z)],KR,lw=12*z,hatch=26,shade=(30*z,14*z),rim=KRL,inner=inn)
    p.line([(x-116*z,y-76*z),(x,y-60*z),(x+120*z,y-80*z)],11*z,col=STR,taper=False); p.line([(x+4*z,y-178*z),(x-2*z,y-60*z)],11*z,col=STR,taper=False); [p.oval(x+a*z,y-196*z,34*z,16*z,STR,rot=b,lw=7*z,shade=None) for a,b in ((-30,.4),(40,-.4))]
    for s in (-1,1): p.shape([(x+s*52*z-44*z,y-6*z),(x+s*52*z-20*z,y-42*z),(x+s*52*z+16*z,y-38*z),(x+s*52*z+46*z,y-4*z),(x+s*52*z+18*z,y+36*z),(x+s*52*z-26*z,y+38*z)],'#0c0808',smooth_=False,lw=8*z,shade=None)
    p.eyes(x,y,z,look,r=29,pr=4,gap=52); h=70*open_
    p.shape([(x-92*z,y+100*z),(x+92*z,y+96*z),(x+84*z,y+(128+h)*z),(x-84*z,y+(130+h)*z)],'#0c0808',smooth_=False,lw=10*z,shade=None)
    for q,s in ((y+94*z,1),(y+(138+h)*z,-1)): p.shape([(x-96*z,q-s*16*z)]+[(x+(-96+i*12)*z,q+(s*(34 if i%2 else 4))*z) for i in range(17)]+[(x+96*z,q-s*16*z)],'#c8d2d8',smooth_=False,lw=6*z,rim='#ffffff',shade=None)
def pfing(p,x,y,z,ang,mir):
    """its hand: paper palm, bone fingers"""
    at(p,x,y,ang,z,lambda:([(p.arm([(a*.5,-30),(a*.9,-110),(a*.8+mir*10,-190)],[24,18,20],BONE,lw=7,shade=(4,3)),p.oval(a*.9,-110,15,13,BONE,lw=6)) for a in (-60,-22,20,58)],p.shape([(-44,40),(-52,-20),(-30,-50),(36,-50),(54,-16),(44,40)],KR,lw=9,hatch=8,rim=KRL),p.line([(-50,10),(0,20),(50,8)],8,col=STR,taper=False)))
# ---------------- things ----------------
def bone(p,x0,y0,x1,y1,w,crack=None):
    a=math.atan2(y1-y0,x1-x0); L=math.hypot(x1-x0,y1-y0)
    def f():
        h=w/2; p.shape([(h*.6,-h*.6),(h*.2,-h*1.35),(-h*.9,-h*1.1),(-h*.55,0),(-h*.9,h*1.1),(h*.2,h*1.35),(h*.6,h*.6),(L*.3,h*.46),(L/2,h*.42),(L*.7,h*.46),(L-h*.6,h*.6),(L-h*.2,h*1.35),(L+h*.9,h*1.1),(L+h*.55,0),(L+h*.9,-h*1.1),(L-h*.2,-h*1.35),(L-h*.6,-h*.6),(L*.7,-h*.46),(L/2,-h*.42),(L*.3,-h*.46)],BONE,lw=max(5,w*.10),hatch=6,shade=(w*.06,w*.16),rim='#ffffff')
        if crack: u=L*crack; p.line([(u-h*.16,-h*.5),(u+h*.12,-h*.16),(u-h*.14,h*.08),(u+h*.1,h*.5)],max(5,w*.12),smooth_=False,taper=False)
    at(p,x0,y0,a,1,f)
def rib(p,x,y,z,s=1): p.arm([(x,y),(x+s*130*z,y-60*z),(x+s*190*z,y+70*z),(x+s*130*z,y+190*z)],[30*z,30*z,26*z,14*z],BONE,lw=8*z,hatch=4,shade=(4*z,6*z),rim='#ffffff')
def skull(p,x,y,z): p.shape([(x-100*z,y-20*z),(x-80*z,y-120*z),(x,y-160*z),(x+80*z,y-120*z),(x+100*z,y-20*z),(x+70*z,y+50*z),(x+56*z,y+130*z),(x-56*z,y+130*z),(x-70*z,y+50*z)],BONE,lw=10*z,hatch=10,shade=(18*z,10*z),rim='#ffffff'); [p.oval(x+s*42*z,y,30*z,34*z,'#120c10',lw=7*z,shade=None) for s in (-1,1)]; p.shape([(x-12*z,y+66*z),(x,y+40*z),(x+12*z,y+66*z)],'#120c10',lw=5*z,shade=None); [p.line([(x+a*z,y+92*z),(x+a*z,y+124*z)],6*z) for a in (-36,-18,0,18,36)]
def stamp(p,x,y,z,face=False,col=RED):
    def f():
        P=[(-50+i*14.3,-62+(5 if i%2 else -5)) for i in range(8)]+[(50+(5 if i%2 else -5),-62+i*15.5) for i in range(1,8)]+[(50-i*14.3,62+(5 if i%2 else -5)) for i in range(8)]+[(-50+(5 if i%2 else -5),62-i*15.5) for i in range(1,8)]
        p.shape(P,CRM,smooth_=False,lw=5,shade=None); p.box(-38,-50,76,100,col,lw=5,shade=None)
        if face=='bone': skull(p,0,2,.27)
        elif face: me(p,0,6,.30,(0,0),'o',1,body=False)
        else: p.oval(0,0,24,28,KRL,lw=5)
    at(p,x,y,0,z,f)
def parcel(p,x,y,w,h,d=.3,tag=True,st=RED,open_=False,seed=0,c_=KR):
    """front bottom-left corner at x,y"""
    t=w*d*.5; p.shape([(x,y-h),(x+t,y-h-t),(x+w+t,y-h-t),(x+w,y-h)],KRL if not open_ else '#2a1810',smooth_=False,lw=11,shade=None); p.shape([(x+w,y-h),(x+w+t,y-h-t),(x+w+t,y-t),(x+w,y)],KR2,smooth_=False,lw=11,hatch=6,shade=None); p.box(x,y-h,w,h,c_,lw=12,hatch=int(8+w/40),shade=(w*.08,h*.04),rim=KRL)
    if open_: p.shape([(x,y-h),(x+w,y-h),(x+w*.94,y-h+h*.28),(x-w*.05,y-h+h*.30)],KRL,smooth_=False,lw=11,shade=(0,8))
    else: [p.line(P,max(8,w*.022),col=STR,taper=False) for P in ([(x+w*.36,y),(x+w*.36,y-h),(x+w*.36+t,y-h-t)],[(x,y-h*.5),(x+w,y-h*.5),(x+w+t,y-h*.5-t)])]; [p.oval(x+w*.36+s*w*.05,y-h*.5-6,w*.06,w*.03,STR,rot=s*.5,lw=6,shade=None) for s in (-1,1)]
    if tag: q=min(w,h*1.6); stamp(p,x+w-q*.15,y-h+q*.19 if not open_ else y-q*.16,q*.0019,False,st); p.box(x+w*.44,y-h*.38,w*.40,h*.28,CRM,lw=7,shade=None); [p.line([(x+w*.47,y-h*(.31-k*.07)),(x+w*(.80-k*.06),y-h*(.31-k*.07))],max(4,w*.011)) for k in range(3)]
def tag(p,x,y,z,a,l1,l2=None,hole=True,s1=76):
    def f():
        p.line([(0,-150),(-10,-250),(6,-420)],10,col=STR,taper=False); p.shape([(-60,-190),(60,-190),(150,-110),(150,200),(-150,200),(-150,-110)],CRM,smooth_=False,lw=12,hatch=4,shade=(14,10)); p.oval(0,-140,18,18,RED,lw=7,shade=None); plain(p.c,l1,0,10,s1,'#1a1a24')
        if l2: plain(p.c,l2,0,130,66,RED)
    at(p,x,y,a,z,f)
def lampc(p,x,y,z=1,a=.5): p.line([(x,-B),(x,y-80*z)],9,smooth_=False); glow(p.c,x,y+20,800*z,LIT,a); p.shape([(x-120*z,y+10*z),(x-46*z,y-90*z),(x+46*z,y-90*z),(x+120*z,y+10*z)],'#3a7a6a',smooth_=False,lw=11*z,rim=MNT); p.oval(x,y+18*z,32*z,26*z,'#fff4c8',lw=7*z,shade=None)
def kitchen(seed,y=1180,lamp=True):
    L,p=bg(seed,WALL); [p.line([(x,-B),(x+5,y)],30,col='#5a6c9a',a=.55,taper=False,wob=.4) for x in range(-220,1340,130)]; p.box(-B,y,LW,1100,'#3a3048',lw=11,hatch=24); p.box(690,190,300,420,NGT,lw=16,shade=None); p.line([(840,190),(840,610)],10); p.line([(690,400),(990,400)],10); p.oval(780,290,34,34,'#f4e8c0',lw=6)
    if lamp: lampc(p,300,230,1)
    shadow(L.c,.4); return L
def topdown(p,x,y,w,h,r=.02):
    """open box from above"""
    def f(): [p.shape(P,KRL,smooth_=False,lw=12,hatch=8,shade=(8,8)) for P in ([(-w/2,-h/2),(-w/2+40,-h/2-150),(w/2-40,-h/2-140),(w/2,-h/2)],[(-w/2,h/2),(-w/2+30,h/2+150),(w/2-50,h/2+160),(w/2,h/2)],[(-w/2,-h/2),(-w/2-140,-h/2+40),(-w/2-130,h/2-40),(-w/2,h/2)],[(w/2,-h/2),(w/2+130,-h/2+50),(w/2+140,h/2-40),(w/2,h/2)])]; p.box(-w/2,-h/2,w,h,'#5a3a20',lw=14,shade=(-24,-24)); [p.shape([(a-90,b),(a-20,b-70),(a+90,b-20),(a+60,b+70),(a-50,b+60)],'#f6f2ea',lw=7,smooth_=False,shade=(8,8)) for a,b in [(p.r.uniform(-w/2+90,w/2-90),p.r.uniform(-h/2+80,h/2-80)) for _ in range(int(w*h/40000))]]
    at(p,x,y,r,1,f)
def desk(seed): A,p=bg(seed,'#6a4030',.9); [p.line([(-B,y),(W+B,y+8)],9) for y in range(-200,2200,230)]; [p.line([(X,Y),(X+160,Y+6),(X+330,Y-4)],5,a=.6) for X,Y in [(p.r.uniform(-B,900),p.r.uniform(-200,2100)) for _ in range(26)]]; glow(A.c,540,640,900,LIT,.35); shadow(A.c,.5); return A
# ---------------- shots ----------------
def S_mail():
    A=kitchen(1); M=Layer(1); q=Pen(M.c,2); me(q,540,640,1.25,(-1,12),'worry',1.4,arms=False,hands=None); q.box(-B,1420,LW,900,'#8a5440',lw=14,hatch=40,rim='#e0a080'); [bone(q,*P,w) for P,w in (((380,1180,190,800),92),((760,1180,930,790),96),((600,1180,640,960),74))]; rib(q,420,1060,.95); [bone(q,440+k*26,1160,400+k*34,1010-(k%2)*30,30) for k in range(3)]; parcel(q,230,1520,560,400,open_=True); F=Layer(1.15); f=Pen(F.c,3); [(f.arm([(540+s*300,1060),(540+s*430,1300),(540+s*300,1440)],[140,120,90],OX,lw=12,rim='#f09aa0'),f.hand(540+s*290,1440,1.5,SK,s*1.3,s)) for s in (-1,1)]; return Shot([A,M,F],(1,1.12,0,0,0,0),focus=(540,960),seed=4,punch=(1.5,540,1060,1560),word_y=1690)
def S_finger():
    A=desk(5); M=Layer(1); q=Pen(M.c,6); topdown(q,540,820,560,640); bone(q,430,1020,520,800,64); bone(q,532,770,580,640,54); bone(q,590,612,620,540,44); [(q.arm([(540+s*640,2000),(540+s*520,1560),(540+s*390,1300)],[220,180,120],OX,lw=13,rim='#f09aa0'),q.hand(540+s*380,1290,2.0,SK,math.pi+s*.5,-s)) for s in (-1,1)]; a=Shot([A,M],(1,1.14,0,0,0,0),focus=(540,800),seed=7,word_y=1500)
    A,p=bg(8,'#e8e0d4',.8); [p.line([(x,y),(x+190,y+p.r.uniform(-90,90)),(x+360,y+40)],8,a=.35) for x in range(-200,1100,260) for y in range(-100,2000,300)]; shadow(A.c,.55); M=Layer(1); q=Pen(M.c,9); bone(q,230,1180,850,500,300,.52); return Swap(a,Shot([A,M],(1,1.16,0,0,0,0),focus=(540,840),seed=10,word_y=1500))
def S_door():
    A,p=bg(11,NGT,.6); p.sky(NGT,'#5a4a7a',hor=900,clouds=5,tint='#2a3052'); [p.house(x,500,w,420,c_,roof='#2a2038',lit=LIT) for x,w,c_ in ((-180,330,'#5a6a9a'),(250,300,'#9a5a4a'),(660,320,'#4a7a6a'))]; p.box(-B,900,LW,1400,'#3c4258',lw=11,hatch=30); p.lamp(960,300,620,1.1)
    M=Layer(1); q=Pen(M.c,12); k=dict(smooth_=False); O='#c8762e'
    q.shape([(-260,1480),(-260,520),(250,520),(470,790),(900,830),(960,960),(960,1480)],O,lw=15,hatch=20,rim='#ffc080',**k); q.oval(760,1480,135,135,'#14141c',lw=14); q.oval(760,1480,60,60,'#c8d2d8',lw=10)
    q.shape([(-260,500),(236,500),(440,790),(440,1440),(-260,1440)],'#dc8a3c',lw=17,hatch=16,rim='#ffd0a0',**k); q.shape([(-260,570),(206,570),(352,790),(-260,790)],'#141c2a',lw=12,shade=None,**k); q.line([(-60,760),(60,600)],12,col='#ffffff',a=.35); q.box(230,900,130,34,'#c8d2d8',lw=9); q.line([(-260,1180),(430,1186)],8)
    me(q,800,640,1.3,(-13,9),'shout',1.6,arms=False,hands=None); q.arm([(650,960),(690,1160),(560,1080)],[150,130,92],OX,lw=12,rim='#f09aa0',hatch=8)
    [q.shape([(450+math.cos(t)*90,1050+math.sin(t)*90),(450+math.cos(t+.16)*250,1050+math.sin(t+.16)*250),(450+math.cos(t+.34)*92,1050+math.sin(t+.34)*92)],'#ffe060',lw=8,shade=None,**k) for t in np.arange(.1,6.2,.63)]; q.hand(560,1070,1.9,SK,1.65,1); q.shape([(392,940),(440,940),(440,1180),(392,1180)],'#f0a860',lw=11,shade=None,**k); return Shot([A,M],(1.02,1.14,0,0,0,0),focus=(500,880),seed=13,sway=13,word_y=1420)
def xray(q,x,y,z,crack=True):
    """a hand in an X-ray, palm up"""
    q.box(x-300*z,y-420*z,600*z,840*z,'#0c2a30',lw=14,shade=None); glow(q.c,x,y,420*z,MNT,.35); k=dict(shade=None,lw=5*z)
    for i,(a,l) in enumerate(((-150,.82),(-52,1.0),(50,1.0),(146,.84))):
        P=[(x+a*.55*z,y+190*z),(x+a*.8*z,y-10*z),(x+a*1.0*z,y-(40+120*l)*z),(x+a*1.1*z,y-(60+220*l)*z),(x+a*1.16*z,y-(66+300*l)*z)]; [q.arm([A_,((A_[0]+B_[0])/2,(A_[1]+B_[1])/2),B_],[36*z,20*z,32*z],'#c8fff0',**k) for A_,B_ in zip(P,[(b[0]-(b[0]-a_[0])*.12,b[1]-(b[1]-a_[1])*.12) for a_,b in zip(P,P[1:])])]
        if crack and i==1: q.line([(P[1][0]-16*z+((P[2][0]-P[1][0])*.5),y-82*z),(P[1][0]-24*z,y-100*z),(P[1][0]+4*z,y-88*z),(P[1][0]+18*z,y-110*z)],10*z,col='#0c2a30',smooth_=False,taper=False)
    [q.arm([A_,((A_[0]+B_[0])/2,(A_[1]+B_[1])/2),B_],[34*z,22*z,30*z],'#c8fff0',**k) for A_,B_ in (((x-100*z,y+210*z),(x-190*z,y+110*z)),((x-200*z,y+92*z),(x-238*z,y-10*z)))]; [q.oval(x+a*z,y+b*z,26*z,22*z,'#a8e8d8',**k) for a,b in ((-66,240),(-20,250),(28,246),(70,234),(-40,288),(10,294),(54,284))]; [q.box(x+a*z,y+318*z,40*z,90*z,'#a8e8d8',**k) for a in (-50,14)]
def S_xray():
    A,p=bg(14,'#3a6a72'); p.box(-B,1260,LW,900,'#28404a',lw=11,hatch=20); shadow(A.c,.45); M=Layer(1); q=Pen(M.c,15); glow(M.c,760,600,700,MNT,.45); q.box(500,180,520,720,'#d8fff0',lw=15,shade=None); xray(q,760,540,.78); x,y,z=290,760,1.3; q.coat(x,y+138*z,z,'#eef0ea',shirt=MNT,arms=False,hands=None,neck='#a8785c',rim='#ffffff'); q.head(x,y,z,'#d0a080','#c8c8cc','short',(11,-5),None,1.2,age=2); q.line([(x-20*z,y+96*z),(x+24*z,y+94*z)],8*z); q.oval(x,y-150*z,30*z,30*z,'#d8e0e4',lw=8*z); q.arm([(430,1120),(560,1180),(640,960)],[140,120,90],'#eef0ea',lw=12); q.hand(646,940,1.5,'#d0a080',math.pi+.2,1); a=Shot([A,M],(1,1.12,0,0,0,0),focus=(560,760),seed=16,word_y=1500)
    A,p=bg(17,'#0c2a30',.9); M=Layer(1); q=Pen(M.c,18); xray(q,660,980,1.9); q.arm([(40,2100),(90,1760),(150,1560)],[260,220,150],OX,lw=14); bone(q,180,1340,290,680,130,.55); [q.arm([(150+i*6,1560-i*64),(240+i*8,1530-i*66),(310-i*4,1480-i*64)],[78,70,54],SK,lw=10,shade=(6,8)) for i in range(3)]; return Swap(a,Shot([A,M],(1,1.16,0,0,0,0),focus=(480,860),seed=19,word_y=1620))
def S_rib():
    A=desk(20); M=Layer(1); q=Pen(M.c,21); topdown(q,540,840,720,760,-.05); q.arm([(290,800),(360,640),(500,600)],[40,48,46],BONE,lw=11,hatch=6,shade=(6,8),rim='#ffffff'); q.shape([(486,578),(520,566),(508,590),(538,600),(508,616),(516,634),(490,624)],BONE,lw=8,smooth_=False,shade=None); q.arm([(620,700),(740,800),(740,980),(640,1110)],[46,48,42,22],BONE,lw=11,hatch=6,shade=(6,8),rim='#ffffff'); q.shape([(634,690),(600,672),(612,700),(588,716),(616,728),(618,748),(640,722)],BONE,lw=8,smooth_=False,shade=None); F=Layer(1.2); f=Pen(F.c,22); f.arm([(1240,1900),(1080,1560),(930,1330)],[230,190,130],OX,lw=13,rim='#f09aa0'); f.hand(920,1320,2.0,'#f2efe6',math.pi-.5,-1); [f.line([(868+k*16,1180+k*34),(960+k*10,1160+k*38)],9) for k in range(5)]; return Shot([A,M,F],(1,1.16,0,0,0,0),focus=(560,840),seed=23,word_y=1560)
def S_stairs():
    A,p=bg(24,WALL,.7); [p.line([(x,-B),(x+5,2200)],30,col='#5a6c9a',a=.55,taper=False,wob=.4) for x in range(-220,1340,130)]; [(p.box(x,y,190,240,KR2,lw=12,shade=(8,8)),p.oval(x+95,y+120,64,84,c_,lw=8,shade=(8,8)),skull(p,x+95,y+118,.34)) for x,y,c_ in ((620,60,MNT),(900,260,'#d8a0a0'))]; M=Layer(1); q=Pen(M.c,25); [q.box(-B,560+k*190,360+k*200+40,1600,('#8a5440','#7a4838')[k%2],lw=13,hatch=14,rim='#e0a080') for k in range(7)]; [q.line([(60+k*200,560+k*190-10),(66+k*200,200+k*190)],20,col='#d8c8a8',taper=False) for k in range(6)]; q.arm([(-200,-20),(400,540),(1300,1390)],[44,44,44],OX,lw=12); shadow(A.c,.4)
    def f(): q.arm([(-60,600),(-210,760),(-120,930)],[130,110,80],'#2a3048',lw=12); q.arm([(60,600),(230,700),(330,560)],[130,110,80],'#2a3048',lw=12); q.shape([(300,540),(330,500),(440,520),(430,580)],'#14141c',lw=10); q.shape([(-150,900),(-90,900),(-60,1000),(-170,1000)],'#14141c',lw=10); q.arm([(-130,260),(-320,160),(-360,-20)],[110,96,72],OX,lw=12,rim='#f09aa0'); q.hand(-362,-26,1.2,'#f2efe6',math.pi,1); q.arm([(130,260),(300,330),(380,200)],[110,96,72],OX,lw=12,rim='#f09aa0'); q.hand(384,196,1.2,SK,math.pi+.3,-1); me(q,0,0,1.05,(6,6),'shout',1.6,arms=False,hands=None,h=560)
    at(q,600,1180,2.35,.86,f); [q.line([(120+k*70,300+k*50),(190+k*70,400+k*50)],12,col='#ffffff',a=.6) for k in range(4)]; return Shot([A,M],(1,1.14,-40,40,-40,40),focus=(540,900),seed=26,sway=22,word_y=1600)
def S_cops():
    A,p=bg(27,NGT,.6); p.sky(NGT,'#4a4a7a',hor=1000,clouds=4,tint='#2a3052'); glow(A.c,120,620,420,'#ff5a5a',.6); glow(A.c,960,620,420,'#5a8aff',.6); p.box(-B,1000,LW,1200,'#3c4258',lw=11,hatch=20); p.shape([(40,1000),(60,820),(240,800),(330,680),(740,680),(840,800),(1040,820),(1060,1000)],'#dfe4ea',lw=12,hatch=10); p.box(400,630,130,50,RED,lw=9); p.box(540,630,130,50,AIR,lw=9)
    M=Layer(1); q=Pen(M.c,28); x,y,z=500,720,1.45; q.coat(x,y+138*z,z,'#2c3c6a',shirt='#8aa0c8',tie='#141a30',arms=False,hands=None,neck='#8a5a40',rim='#8aa8f0'); q.oval(x+84*z,y+270*z,24*z,28*z,'#e0b04a',lw=7*z); q.head(x,y,z,'#a87050','#2c3c6a','cap',(9,0),'smirk',-.3); [q.oval(x+s*100*z,y+90*z,34*z,60*z,'#1c1418',lw=8*z,hatch=6) for s in (-1,1)]; q.arm([(700,1130),(880,1260),(880,1030)],[150,130,100],'#2c3c6a',lw=12,rim='#8aa8f0'); bone(q,800,760,990,880,70,.5); q.hand(890,1020,1.6,'#a87050',math.pi,1); return Shot([A,M],(1,1.12,14,-14,0,0),focus=(540,800),seed=29,word_y=1480)
def skeleton(q,x,y,z,head=False):
    """lying on a table, seen from above, head up"""
    for s in (-1,1): bone(q,x+s*120*z,y+30*z,x+s*190*z,y+250*z,40*z); bone(q,x+s*196*z,y+280*z,x+s*210*z,y+470*z,34*z); bone(q,x+s*64*z,y+500*z,x+s*80*z,y+790*z,50*z); bone(q,x+s*82*z,y+826*z,x+s*78*z,y+1080*z,42*z); [bone(q,x+s*(196+i*12)*z,y+510*z,x+s*(186+i*22)*z,y+580*z,14*z) for i in range(4)]; bone(q,x+s*16*z,y-2*z,x+s*116*z,y-16*z,26*z)
    for k in range(6): [q.arm([(x+s*14*z,y+(30+k*46)*z),(x+s*(96-abs(k-2)*6)*z,y+(20+k*46)*z),(x+s*(104-abs(k-2)*8)*z,y+(64+k*46)*z),(x+s*40*z,y+(80+k*44)*z)],[22*z,22*z,20*z,12*z],BONE,lw=5*z,shade=(2*z,4*z)) for s in (-1,1)]
    [q.box(x-17*z,y+(-20+k*34)*z,34*z,27*z,BONE,lw=5*z,shade=(4*z,3*z)) for k in range(14)]; q.shape([(x,y+470*z),(x-90*z,y+410*z),(x-116*z,y+480*z),(x-50*z,y+550*z),(x,y+520*z),(x+50*z,y+550*z),(x+116*z,y+480*z),(x+90*z,y+410*z)],BONE,lw=9*z,hatch=6,shade=(8*z,8*z))
    if head: skull(q,x,y-130*z,.8*z)
def S_lab():
    A,p=bg(30,'#4a6a80'); p.box(-B,1200,LW,900,'#2c3c50',lw=11,hatch=20); [p.box(x,160,200,300,'#6a8aa0',lw=11,shade=(10,8)) for x in (-60,180,760,1000)]; [p.oval(x+150,320,12,12,KRL,lw=6) for x in (-60,180,760)]; shadow(A.c,.4); M=Layer(1); q=Pen(M.c,31); lampc(q,540,150,1.1,.4); x,y,z=540,680,1.3; q.coat(x,y+138*z,z,'#eef0ea',shirt='#d8a050',arms=False,hands=None,neck='#c09a80',rim='#ffffff'); q.head(x,y,z,'#e8c4a4','#1c1a22','long',(0,8),None,1.3,eye=27); q.shape([(x-104*z,y-30*z),(x-90*z,y-130*z),(x,y-172*z),(x+90*z,y-130*z),(x+104*z,y-30*z),(x+80*z,y-80*z),(x-80*z,y-80*z)],'#1c1a22',lw=8*z,hatch=10,rim='#6a6a90'); q.shape([(x-70*z,y+56*z),(x,y+44*z),(x+70*z,y+56*z),(x+56*z,y+128*z),(x,y+144*z),(x-56*z,y+128*z)],MNT,lw=8*z,shade=(8*z,6*z)); [q.line([(x-54*z,y+k*z),(x,y+(k-6)*z),(x+54*z,y+k*z)],5*z,a=.6) for k in (76,98,118)]
    q.box(-B,1290,LW,900,'#a8b8c4',lw=14,hatch=20,rim='#ffffff'); [bone(q,*P,w,c_) for P,w,c_ in (((120,1440,420,1400),64,.5),((520,1480,780,1410),58,None),((840,1390,960,1500),50,None))]; rib(q,620,1230,.6); a=Shot([A,M],(1,1.1,0,0,0,0),focus=(540,760),seed=32,word_y=1640)
    A,p=bg(33,'#a8b8c4',.9); glow(A.c,540,700,900,'#ffffff',.35); [p.line([(x,-B),(x+4,2200)],9) for x in (40,1040)]; shadow(A.c,.5); M=Layer(1); q=Pen(M.c,34); skeleton(q,540,500,1.28); q.c.set_dash([26,20]); q.c.new_path(); q.c.save(); q.c.translate(540,300); q.c.scale(1,1.25); q.c.arc(0,0,118,0,6.3); q.c.restore(); q.c.set_source_rgba(*rgb(RED)); q.c.set_line_width(13); q.c.stroke(); q.c.set_dash([]); return Swap(a,Shot([A,M],(1,1.14,0,0,0,0),focus=(540,820),seed=35,word_y=1660))
def S_stop():
    A=kitchen(36,lamp=False); glow(A.c,500,300,800,LIT,.4); M=Layer(1); q=Pen(M.c,37); me(q,540,620,1.3,(0,12),'grit',1.4,arms=False,hands=None); [parcel(q,x,y,w,h,st=s_) for x,y,w,h,s_ in ((60,1700,480,380,AIR),(520,1720,460,420,RED),(150,1330,360,250,RED),(540,1300,330,230,AIR))]; F=Layer(1.1); f=Pen(F.c,38); [(f.arm([(540+s*270,1030),(540+s*460,1190),(540+s*290,1130)],[130,118,86],OX,lw=12,rim='#f09aa0'),f.hand(540+s*270,1124,1.5,('#f2efe6' if s<0 else SK),s*1.2,s)) for s in (-1,1)]; return Shot([A,M,F],(1,1.12,0,0,0,0),focus=(540,900),seed=39,word_y=1450)
def porch(seed): 
    A,p=bg(seed,'#5a6a9a',.7); [p.line([(-B,y),(W+B,y+4)],7,a=.6) for y in range(-240,1400,64)]; p.box(290,60,500,1180,'#2a2440',lw=17); p.box(340,110,400,1130,RED,lw=14,hatch=20,shade=(20,0),rim='#ff9a90'); [p.box(x,y,140,w,'#a82c2c',lw=9,shade=(8,8)) for x in (380,560) for y,w in ((420,330),(820,330))]; p.box(400,170,280,180,LIT,lw=11,shade=None); glow(A.c,540,260,500,LIT,.5); p.oval(690,790,24,24,KRL,lw=8); lampx=930; glow(A.c,lampx,330,420,LIT,.5); p.box(lampx-40,260,80,130,LIT,lw=11,shade=None); p.shape([(lampx-60,260),(lampx,200),(lampx+60,260)],'#2a2440',lw=10,smooth_=False); p.box(-B,1240,LW,1100,'#4a4058',lw=13,hatch=26); [p.line([(-B,1240+k*120),(W+B,1246+k*120)],8) for k in range(1,7)]; shadow(A.c,.45); return A
def S_pile():
    A=porch(40); M=Layer(1); q=Pen(M.c,41); [parcel(q,x,y,w,h,st=s_) for x,y,w,h,s_ in ((330,1430,360,260,RED),(130,1600,300,210,AIR),(600,1620,340,240,RED))]; a=Shot([A,M],(1,1.1,0,0,0,0),focus=(540,1100),seed=42,word_y=1740)
    A=porch(43); M=Layer(1); q=Pen(M.c,44); [parcel(q,x,y,w,h,st=s_) for x,y,w,h,s_ in ((-120,1350,420,560,AIR),(700,1330,440,640,RED),(740,690,300,240,AIR),(-60,790,280,230,RED),(300,1400,330,1060,RED),(-60,1700,420,330,RED),(620,1720,420,360,AIR),(280,1760,340,260,AIR))]; return Swap(a,Shot([A,M],(1,1.16,0,0,0,0),focus=(540,900),seed=45,word_y=1560))
def S_address():
    A=porch(46); M=Layer(1); q=Pen(M.c,47); me(q,520,660,1.45,(2,14),'worry',1.5,arms=False,hands=None); parcel(q,190,1640,640,470); [(q.arm([(540+s*270,1100),(540+s*470,1330),(540+s*370,1500)],[150,130,96],OX,lw=12,rim='#f09aa0'),q.hand(540+s*350,1490,1.6,('#f2efe6' if s<0 else SK),s*1.1,s)) for s in (-1,1)]; a=Shot([A,M],(1,1.12,0,0,0,0),focus=(520,860),seed=48,word_y=1740)
    A,p=bg(49,KR,.9); [p.line([(X,Y),(X+40,Y+p.r.uniform(-20,20)),(X+90,Y)],5,a=.4) for X,Y in [(p.r.uniform(-B,W+B),p.r.uniform(-B,2100)) for _ in range(40)]]; [p.line(P,40,col=STR,taper=False) for P in ([(-B,1500),(540,1510),(W+B,1496)],[(130,-B),(140,900),(132,2200)])]; shadow(A.c,.45); M=Layer(1); q=Pen(M.c,50)
    def f():
        q.box(-400,-420,800,800,CRM,lw=15,shade=(16,16)); [q.shape([(-400+k*80,-420),(-360+k*80,-420),(-376+k*80,-376),(-416+k*80,-376)],(RED,AIR)[k%2],smooth_=False,lw=4,shade=None) for k in range(1,10)]; [q.shape([(-400+k*80,336),(-360+k*80,336),(-376+k*80,380),(-416+k*80,380)],(RED,AIR)[k%2],smooth_=False,lw=4,shade=None) for k in range(1,10)]
        plain(q.c,'TO',-320,-280,58,AIR); plain(q.c,'9 MILL LANE',0,-170,104,'#1a1a24'); q.line([(-340,-90),(340,-94)],8); plain(q.c,'FROM',-280,0,58,RED); plain(q.c,'9 MILL LANE',0,110,104,'#1a1a24'); plain(q.c,'BASEMENT',0,240,104,RED)
    at(q,560,800,-.05,1.0,f); return Swap(a,Shot([A,M],(1,1.18,0,0,0,0),focus=(560,840),seed=51,word_y=1400))
def base(seed):
    A,p=bg(seed,'#3a3a4a'); [p.box(x+(j%2)*70,y,140,80,('#4a4a5c','#444458')[(j+i)%2],lw=6,shade=(4,5)) for j,y in enumerate(range(-240,1200,80)) for i,x in enumerate(range(-300,1340,140))]; p.box(-B,1200,LW,1000,'#2c2a36',lw=12,hatch=30); [p.arm([(-B,y),(540,y+6),(W+B,y)],[44]*3,'#6a7a80',lw=10) for y in (40,)]; shadow(A.c,.5); return A
def S_base():
    A=base(52); M=Layer(1); q=Pen(M.c,53); lampc(q,560,420,1.2,.75); q.shape([(330,960),(830,960),(1150,1420),(10,1420)],'#9a6444',smooth_=False,lw=15,hatch=40,rim='#f0b890',shade=None); q.box(10,1420,1140,70,'#6a4030',lw=14); [q.box(x,1490,70,500,'#6a4030',lw=12) for x in (60,1020)]
    at(q,420,1010,0,.55,lambda:parcel(q,-100,60,280,200)); q.box(560,930,250,70,KRL,lw=10,shade=(0,10)); q.oval(810,965,24,35,KR2,lw=9); q.shape([(560,1000),(760,1000),(800,1330),(440,1330)],KR,lw=10,smooth_=False,hatch=8); q.oval(300,1250,70,56,STR,lw=10,hatch=14); q.oval(930,1290,64,60,'#c8a040',lw=11); q.oval(930,1290,28,26,'#2a1810',lw=8,shade=None)
    F=Layer(1.3); f=Pen(F.c,54); [f.box(-B,1560+k*150,700-k*60,140,'#4a3038',lw=13,hatch=10,rim='#c08a8a') for k in range(4)]; f.shape([(-B,-B),(130,-B),(90,1560),(-B,1560)],'#1c1a26',smooth_=False,lw=14,hatch=20); return Shot([A,M,F],(1,1.16,0,0,0,0),focus=(560,1000),seed=55,word_y=1640)
def S_paper():
    A=desk(56); M=Layer(1); q=Pen(M.c,57); q.shape([(160,760),(920,760),(1010,1700),(70,1700)],KR,lw=14,smooth_=False,hatch=30); [q.line(P,8,a=.6) for P in ([(300,900),(420,1100),(330,1400)],[(760,980),(690,1200),(800,1500)])]; q.box(110,520,860,270,KRL,lw=15,hatch=26,shade=(0,40),rim='#fff0d0'); q.oval(970,655,70,135,KR2,lw=14); [q.oval(970,655,70*k,135*k,KRL,lw=7,shade=None) for k in (.7,.42)]; q.oval(970,655,14,28,'#140c08',lw=6,shade=None); return Shot([A,M],(1.02,1.14,0,0,0,0),focus=(540,800),seed=58,word_y=1420)
def S_string():
    A=desk(59); M=Layer(1); q=Pen(M.c,60); q.oval(500,820,330,300,STR,lw=16,hatch=10,shade=(40,36),rim='#ffffff'); [q.line([(500+math.cos(a)*310,820+math.sin(a)*280),(500+b*120,820+c_*110),(500-math.cos(a+.5)*310,820-math.sin(a+.5)*280)],9) for a,b,c_ in ((.2,.5,-.6),(.5,.3,-.2),(.9,0,.2),(1.3,-.4,.3),(1.8,-.6,.2),(2.3,-.5,-.4),(2.7,-.2,-.7),(0,.7,-.1),(3,.1,.6))]; q.line([(760,1000),(900,1180),(700,1320),(400,1290),(160,1420),(-200,1380)],22,col=STR,taper=False); at(q,880,520,.5,1,lambda:([q.shape([(s*10,0),(s*40,-60),(s*16,-380),(s*-6,-60)],'#c8d2d8',lw=10,rim='#ffffff') for s in (-1,1)],[q.oval(s*60,90,54,76,RED,lw=13,rot=-s*.3) for s in (-1,1)],[q.oval(s*60,90,28,46,'#4a2c24',lw=8,rot=-s*.3,shade=None) for s in (-1,1)])); return Shot([A,M],(1.02,1.14,0,0,0,0),focus=(520,820),seed=61,word_y=1540)
def S_stamps():
    A=desk(62); M=Layer(1); q=Pen(M.c,63); at(q,540,800,.05,1,lambda:[stamp(q,-280+i*280,-340+j*350,2.5,True,(AIR,'#c8762e','#3a7a6a')[(i+j)%3]) for j in range(3) for i in range(3)]); return Shot([A,M],(1.02,1.16,0,0,0,0),focus=(540,800),seed=64,word_y=1540)
def S_labels():
    A=base(65); M=Layer(1); q=Pen(M.c,66); glow(M.c,540,500,800,LIT,.45); q.line([(-B,330),(300,390),(780,386),(W+B,320)],16,col=STR,taper=False); [tag(q,x,y,z,a,t,s1=s_) for x,y,z,a,t,s_ in ((140,720,.82,.06,'HAND',78),(420,770,.82,-.05,'RIBS',80),(700,760,.82,.04,'KNEE',78),(970,720,.82,-.06,'JAW',84))]; [tag(q,x,1240,.74,a,t,s1=64) for x,a,t in ((60,-.05,'FOOT'),(330,.04,'HIP'),(610,-.03,'SPINE'),(890,.05,'ELBOW'))]; a=Shot([A,M],(1.0,1.08,70,-70,0,0),focus=(540,900),seed=67,word_y=1600)
    A=base(68); M=Layer(1); q=Pen(M.c,69); glow(M.c,540,300,800,LIT,.45); me(q,540,800,1.75,(0,-6),'o',1.6,arms=False,hands=None,eye=28); F=Layer(1.25); f=Pen(F.c,70); [tag(f,x,y,.8,a,t,s1=78) for x,y,a,t in ((110,430,.10,'HAND'),(960,470,-.12,'RIBS'))]; return Swap(a,Shot([A,M,F],(1,1.12,0,0,0,0),focus=(540,820),seed=71,word_y=1560))
def S_dates(): A=base(72); M=Layer(1); q=Pen(M.c,73); glow(M.c,540,600,900,LIT,.45); q.line([(-B,160),(540,210),(W+B,150)],18,col=STR,taper=False); tag(q,300,720,1.25,.05,'HAND','TUES'); tag(q,800,800,1.25,-.06,'RIBS','THURS'); [q.line([(x-130,y),(x-60,y+60),(x+130,y-110)],22,col='#3a7a6a',taper=False) for x,y in ((300,1130),(800,1210))]; return Shot([A,M],(1,1.14,0,0,0,0),focus=(540,860),seed=74,word_y=1480)
def skl(l2):
    A=base(75); M=Layer(1); q=Pen(M.c,76); glow(M.c,540,600,900,LIT,.5); q.box(-B,1360,LW,900,'#9a6444',lw=14,hatch=40,rim='#f0b890'); parcel(q,250,1560,560,420,open_=True,tag=False); tag(q,540,700,1.75,-.04,'SKULL',l2,s1=66); return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,760),seed=77,word_y=1690) if not l2 else Shot([A,M],(1.5,1.72,0,0,0,0),focus=(540,760),seed=77,word_y=1560)
def S_skull(): return Swap(skl(None),skl('TODAY'))
def S_end():
    A=base(78); p=Pen(A.c,79); rect(A.c,-B,-B,LW,LH,'#07060f',.55); M=Layer(.8); q=Pen(M.c,80); packer(q,800,560,1.0,(-10,4),.5); rect(M.c,-B,-B,1,1,'#000000'); F=Layer(1.1); f=Pen(F.c,81); me(f,400,960,1.75,(13,-2),'worry',1.6,arms=False,hands=None,eye=28); a=Shot([A,M,F],(1,1.1,0,0,0,0),focus=(480,860),seed=82,word_y=1620)
    A=base(83); rect(A.c,-B,-B,LW,LH,'#07060f',.45); M=Layer(1); q=Pen(M.c,84,lw=9); glow(M.c,540,500,900,LIT,.4); packer(q,540,700,2.3,(0,0),1.15); F=Layer(1.3); f=Pen(F.c,85)
    f.shape([(150,1300),(540,1330),(930,1290),(940,1420),(540,1460),(140,1430)],'#e8c878',lw=14,hatch=10,shade=(0,14),rim='#fff8d8'); [f.line([(240+k*130,1330),(300+k*130,1322)],7,col='#ffffff',a=.7) for k in range(5)]; f.oval(950,1360,130,130,'#c8a040',lw=15,hatch=14,rim='#fff0b0'); f.oval(950,1360,62,62,'#2a1810',lw=11,shade=None)
    for s in (-1,1): f.arm([(540+s*620,2050),(540+s*560,1750),(540+s*430,1530)],[230,190,130],KR2,lw=14,hatch=14,rim=KRL); pfing(f,540+s*420,1520,1.55,-s*.12,s)
    return Swap(a,Shot([A,M,F],(1,1.22,0,0,0,0),focus=(540,780),seed=86,word_y=1650,sway=10))
if __name__=='__main__': main(globals(),dict(mail=.95,finger=.92,door=1.05,xray=.95,rib=.85,cops=1.05,lab=.62,stop=.9,pile=.85,address=.72,paper=.8,stamps=1.1,labels=.9,skull=.72,end=1.1))
