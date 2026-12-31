from inkx import *
WLL='#5a6a72'; CAR='#3a4650'; RD='#d8403a'; YL='#f0c040'; CYN='#8ae0e8'; SK='#d8a888'; SHT='#c8d8e8'; TIE='#4a9a5a'; BLK='#14161e'; GR='#a8b0b8'; LIT='#e8f4e0'; WRP='#c84a8a'; WD='#8a6a4a'
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,eye=25,**k):
    """office worker, flat-top black hair, square glasses, pale blue shirt, green tie, badge"""
    if body: p.coat(x,y+138*z,z,SHT,lapel=False,hands=None,arms=False,neck='#b08068',rim='#ffffff'); p.shape([(x-22*z,y+170*z),(x+22*z,y+170*z),(x+34*z,y+560*z),(x,y+620*z),(x-34*z,y+560*z)],TIE,lw=8*z,smooth_=False,hatch=8,shade=(8*z,0)); [p.shape([(x+s*4*z,y+186*z),(x+s*30*z,y+134*z),(x+s*88*z,y+158*z),(x+s*56*z,y+226*z)],'#e4eef8',smooth_=False,lw=7*z) for s in (-1,1)]; p.box(x+50*z,y+330*z,80*z,100*z,'#ffffff',lw=6*z); p.oval(x+90*z,y+362*z,17*z,18*z,SK,lw=4*z)
    p.head(x,y,z,SK,'#1e1a24','bald',look,mouth if mouth in('grit','shout') else None,brow,eye=eye); p.shape([(x-96*z,y-10*z),(x-100*z,y-100*z),(x-106*z,y-190*z),(x+106*z,y-190*z),(x+100*z,y-100*z),(x+96*z,y-10*z),(x+82*z,y-84*z),(x-82*z,y-84*z)],'#1e1a24',smooth_=False,lw=9*z,hatch=22,rim='#7a7aa8')
    if mouth=='worry': p.line([(x-24*z,y+98*z),(x,y+88*z),(x+24*z,y+98*z)],8*z)
    if mouth=='smile': p.teeth(x,y+90*z,96*z,30*z,z,n=8,curve=18*z)
    if mouth=='o': p.oval(x,y+96*z,20*z,22*z,'#1c0a0a',lw=6*z,shade=None)
    [p.line([(x+s*34*z-36*z,y-30*z),(x+s*34*z+36*z,y-30*z),(x+s*34*z+34*z,y+32*z),(x+s*34*z-34*z,y+32*z)],7*z,smooth_=False,closed=True) for s in (-1,1)]
def arm(q,P,w=(150,125,96)): q.arm(P,list(w),SHT,lw=12,rim='#ffffff',hatch=4)
def office(seed,night=False,floor=1330):
    c0=WLL if not night else '#26303c'; A,p=bg(seed,c0); [p.line([(x,-260),(x,floor)],6,a=.35,smooth_=False,taper=False) for x in range(-260,1340,230)]; p.box(-260,-260,1700,330,'#8a949a' if not night else '#1c242e',lw=12,shade=None); [p.line([(540+(x-540)*.7,70),(540+(x-540)*1.6,-260)],6,a=.5) for x in range(-300,1500,190)]
    for x in (170,740): p.box(x,-60,230,80,LIT if not night else '#2c3844',lw=10,shade=None); (not night) and glow(A.c,x+115,40,460,LIT,.3)
    p.box(-260,floor,1700,1000,CAR if not night else '#141a22',lw=12,hatch=40); [p.line([(540+(x-540)*.8,floor),(540+(x-540)*2.2,2200)],5,a=.4) for x in range(-300,1500,180)]; shadow(A.c,.35 if not night else .5); return A
def item(q,kind,x,y,z):
    if kind=='chips': q.shape([(x-50*z,y-70*z),(x+50*z,y-70*z),(x+44*z,y),(x+50*z,y+70*z),(x-50*z,y+70*z),(x-44*z,y)],q.r.choice([RD,YL,'#4a9ae0','#5ab06a']),lw=8*z,hatch=2); q.oval(x,y,24*z,22*z,'#ffffff',lw=5*z,shade=None)
    if kind=='can': q.box(x-34*z,y-56*z,68*z,124*z,q.r.choice([RD,'#4a9ae0','#5ab06a']),lw=8*z,shade=(10*z,0),rim='#ffffff')
    if kind=='bar': q.box(x-54*z,y-24*z,108*z,64*z,q.r.choice([YL,'#8a4a2a','#d86aa0']),lw=8*z)
    if kind=='watch': q.arm([(x,y-80*z),(x+4*z,y),(x,y+80*z)],[34*z,40*z,34*z],'#6a3a28',lw=8*z); q.oval(x,y,42*z,42*z,YL,lw=9*z,rim='#fff6c0'); q.oval(x,y,30*z,30*z,'#ffffff',lw=5*z); q.line([(x,y),(x,y-20*z)],5*z); q.line([(x,y),(x+14*z,y+6*z)],6*z)
    if kind=='specs': [q.line([(x+s*32*z+math.cos(t)*28*z,y+math.sin(t)*26*z) for t in np.linspace(0,6.2,14)],10*z,col='#b03a6a',taper=False) for s in (-1,1)]; q.line([(x-6*z,y),(x+6*z,y)],9*z,col='#b03a6a',taper=False); [q.line([(x+s*58*z,y-6*z),(x+s*76*z,y+30*z)],9*z,col='#b03a6a',taper=False) for s in (-1,1)]
    if kind=='eye': q.oval(x,y,56*z,54*z,'#f6f2e6',lw=9*z,shade=(9*z,9*z)); [q.line([(x+math.cos(a)*54*z,y+math.sin(a)*52*z),(x+math.cos(a+.2)*34*z,y+math.sin(a+.2)*32*z)],4*z,col='#d04a4a') for a in np.linspace(0,5.6,8)]; q.oval(x-6*z,y+2*z,25*z,25*z,'#4a9a7a',lw=6*z,shade=None); q.oval(x-6*z,y+2*z,11*z,11*z,'#050505',lw=2,shade=None); q.oval(x-14*z,y-8*z,6*z,6*z,'#ffffff',lw=.1,outline=False,shade=None); q.arm([(x+50*z,y+10*z),(x+76*z,y+26*z),(x+90*z,y+10*z)],[14*z,10*z,5*z],'#d04a4a',lw=5*z,shade=None)
    if kind=='ear': q.shape([(x-26*z,y-50*z),(x+20*z,y-58*z),(x+42*z,y-20*z),(x+24*z,y+20*z),(x,y+56*z),(x-22*z,y+40*z)],SK,lw=8*z,shade=(6*z,6*z)); q.line([(x-10*z,y-30*z),(x+20*z,y-26*z),(x+4*z,y+20*z)],6*z)
    if kind=='nose': q.shape([(x-12*z,y-54*z),(x+12*z,y-54*z),(x+36*z,y+24*z),(x+10*z,y+44*z),(x-10*z,y+44*z),(x-36*z,y+24*z)],SK,lw=8*z,shade=(8*z,6*z),smooth_=False); [q.oval(x+s*15*z,y+30*z,9*z,7*z,'#5a2a22',lw=3*z,shade=None) for s in (-1,1)]; [q.line([(x+s*27*z,y+6*z),(x+s*40*z,y+22*z),(x+s*28*z,y+38*z)],5*z) for s in (-1,1)]
    if kind=='hand': q.hand(x,y-40*z,1.05*z,SK,0,1)
    if kind=='tooth': q.shape([(x-26*z,y-34*z),(x,y-26*z),(x+26*z,y-34*z),(x+22*z,y+10*z),(x+10*z,y+44*z),(x,y+14*z),(x-10*z,y+44*z),(x-22*z,y+10*z)],'#fbf6e2',lw=7*z)
def machine(q,x,y,z,items=None,dark=False,lit9=False):
    """x middle, y floor; about 1250 tall. items: {slot number: kind}"""
    items=items or {}; (not dark) and glow(q.c,x,y-700*z,900*z,CYN,.35); q.box(x-400*z,y-1250*z,800*z,1230*z,RD if not dark else '#5a2024',lw=17*z,hatch=26,shade=(44*z,10*z),rim='#ffb0a0'); q.box(x-370*z,y-1220*z,740*z,120*z,YL if not dark else '#5a4a24',lw=11*z); plain(q.c,'SNACKS',x,y-1130*z,100*z,RD if not dark else '#2a1a14'); q.box(x-360*z,y-1070*z,520*z,760*z,'#dff4f0' if not dark else '#10161e',lw=13*z,shade=None)
    for j in range(3):
        for i in range(3):
            n=j*3+i+1; X=x+(-270+i*172)*z; Y=y+(-950+j*250)*z; k=items.get(n,('chips','can','bar')[(i+j)%3]); 
            if lit9 and n==9: glow(q.c,X,Y,200*z,LIT,.9); q.box(X-80*z,Y-110*z,160*z,196*z,'#fff8d8',lw=8*z,shade=None)
            (not dark or (lit9 and n==9)) and k and item(q,k,X,Y,.88*z)
            q.box(X-80*z,Y+84*z,160*z,34*z,GR if not dark else '#3a4048',lw=7*z); plain(q.c,str(n),X,Y+112*z,34*z,BLK)
    q.box(x+190*z,y-1060*z,170*z,760*z,'#a8302c' if not dark else '#401a1c',lw=11*z); q.box(x+212*z,y-1020*z,126*z,80*z,'#1a3a2a',lw=8*z,shade=None); [q.box(x+(214+(k%3)*44)*z,y+(-900+(k//3)*50)*z,36*z,38*z,'#e8e4d8' if not dark else '#5a5a58',lw=5*z) for k in range(12)]; q.box(x+250*z,y-660*z,16*z,70*z,BLK,lw=6*z,shade=None); q.box(x-340*z,y-260*z,480*z,150*z,BLK,lw=12*z,shade=None)
def S_machine(): A=office(1); M=Layer(1); q=Pen(M.c,2); machine(q,540,1580,1.08,{2:'eye',4:'watch',6:'hand',8:'ear'}); return Shot([A,M],(1,1.14,14,-14,0,0),focus=(540,900),seed=1,punch=(1.7,430,860,1430),word_y=1700)
def slot(seed,n,kind,mv=(1,1.14,0,0,0,0),price=None,wy=1500,label=None,col='#dff4f0',grade=.82,lit=False):
    A,p=bg(seed,col,.85); [p.box(-260,y,1700,60,GR,lw=12,hatch=6) for y in (-90,)]; shadow(A.c,.45); M=Layer(1); q=Pen(M.c,seed+1); lit and glow(M.c,540,620,700,LIT,.8)
    for k in range(7): [q.line([(540+math.cos(t)*(330-k*8),720-k*26+math.sin(t)*(120-k*5)) for t in np.linspace(0,6.28,30)],15,col=c_,taper=False) for c_ in ((BLK,) if k==0 else ())]
    [q.line([(150+k*0,430+k*70),(540,560+k*70),(930,430+k*70)],20,col='#8a949c',a=.8) for k in range(3)] if kind else [q.line([(540+math.cos(t)*(300),500+t*28+math.sin(t)*90) for t in np.linspace(0,18,90)],24,taper=False),q.line([(540+math.cos(t)*(300),500+t*28+math.sin(t)*90) for t in np.linspace(0,18,90)],12,col='#c8d0d8',taper=False)]
    kind and item(q,kind,540,650,4.2); q.box(-260,1010,1700,240,GR,lw=16,shade=(0,20),hatch=20); q.box(200,1040,250,180,'#ffffff',lw=11); plain(M.c,str(n),325,1180,150,BLK); q.box(500,1040,430,180,YL,lw=11); plain(M.c,label or price or '$2.00',715,1168,(100 if not label or len(label)<7 else 72),RD); return Shot([A,M],mv,focus=(540,760),seed=seed,word_y=wy,grade=grade)
def S_watch(): return slot(3,4,'watch')
def desk(q,x,y,z,name,empty=True):
    q.box(x-330*z,y,660*z,50*z,WD,lw=12*z,rim='#e0c0a0'); [q.box(x+s*290*z-24*z,y+50*z,48*z,330*z,WD,lw=11*z) for s in (-1,1)]; q.box(x-130*z,y-260*z,260*z,190*z,BLK,lw=12*z,rim='#8a90a8'); q.box(x-20*z,y-70*z,40*z,70*z,BLK,lw=9*z); q.box(x-300*z,y-70*z,150*z,60*z,'#ffffff',lw=8*z); plain(q.c,name,x-225*z,y-26*z,36*z,BLK); q.box(x+190*z,y-80*z,60*z,78*z,TIE,lw=8*z); q.shape([(x-130*z,y+330*z),(x-110*z,y+60*z),(x+110*z,y+60*z),(x+130*z,y+330*z)],'#3a4a7a',lw=11*z,hatch=10)
def S_laugh():
    A=office(5); M=Layer(1); q=Pen(M.c,6); x=250; me(q,820,800,1.15,(-6,0),'smile',.1); q.coat(x,800+150,1.1,'#d86aa0',lapel=False,pattern='stripe',arms=False,hands=None,neck='#c89878',rim='#ffc0e0'); q.head(x,800,1.1,'#e8c0a4','#c87a3a','long',(6,0),None,-.1,eye=22); q.shape([(x-104,806),(x-112,700),(x-40,624),(x+56,626),(x+112,700),(x+104,806),(x+70,710),(x-60,710)],'#c87a3a',lw=9,hatch=12); q.teeth(x,896,110,38,1.1,n=8,curve=20); [q.line([(x+s*37+math.cos(t)*30,800+math.sin(t)*28) for t in np.linspace(0,6.2,14)],9,col='#b03a6a',taper=False) for s in (-1,1)]; a=Shot([A,M],(1,1.08,0,0,0,0),focus=(540,840),seed=7,sway=12,word_y=1500)
    A=office(8); M=Layer(1); q=Pen(M.c,9); desk(q,540,1080,1.15,'KEVIN'); return Swap(a,Shot([A,M],(1,1.14,0,0,0,0),focus=(540,1000),seed=10,word_y=1600))
def S_glasses(): return slot(11,5,'specs')
def S_eye(): return Swap(slot(13,5,'specs',(1.1,1.12,0,0,0,0)),slot(13,6,'eye',(1.06,1.3,0,0,0,0)))
def S_boss():
    A=office(15); p=Pen(A.c,16); p.box(120,190,400,360,'#ffffff',lw=13); p.line([(160,240),(270,320),(360,300),(480,500)],20,col=RD,smooth_=False,taper=False); M=Layer(1); q=Pen(M.c,17); x,y,z=580,760,1.45; q.coat(x,y+138*z,z,'#3a3f5a',shirt='#ffffff',tie=RD,arms=False,hands=None,neck='#c09080',w=1.25,rim='#a0b0e0'); q.head(x,y,z,'#e0b0a0','#8a7a70','bald',(-6,2),None,-.6,age=2,eye=20); q.line([(x-40*z,y+90*z),(x,y+84*z),(x+40*z,y+92*z)],9*z); [q.line([(x+(-80+k*26)*z,y-120*z),(x+(-20+k*22)*z,y-150*z),(x+(50+k*14)*z,y-116*z)],7*z,col='#8a7a70') for k in range(3)]; q.arm([(800,1090),(940,1240),(860,1010)],[150,125,96],'#3a3f5a',lw=11); q.box(760,840,170,200,YL,lw=12,shade=(8,8)); q.box(785,865,120,46,'#a8d8b0',lw=8,shade=None); [q.box(785+(k%3)*42,925+(k//3)*36,30,26,'#ffffff',lw=5) for k in range(9)]; q.hand(850,1030,1.4,'#e0b0a0',math.pi,1); return Shot([A,M],(1,1.12,0,0,0,0),focus=(560,820),seed=18,word_y=1500)
def S_price(): 
    s=slot(19,7,'nose',(1,1.12,-20,20,0,0),'$2 - $1' if False else None,label='$1.00'); q=Pen(s.L[1].c,21); plain(s.L[1].c,'$2.00',715,985,86,'#5a6068'); q.line([(590,960),(840,950)],14,col=RD); return s
def S_cheap():
    A,p=bg(22,'#dff4f0',.85); shadow(A.c,.5); M=Layer(1); q=Pen(M.c,23)
    for j,row in enumerate((('ear','hand','tooth'),('eye','nose','watch'))):
        for i,k in enumerate(row): X,Y=190+i*350,440+j*560; item(q,k,X,Y,1.9); q.box(X-150,Y+150,300,110,YL,lw=12); plain(M.c,('50c','40c','5c','30c','20c','10c')[j*3+i],X,Y+232,80,RD)
    return Shot([A,M],(1,1.16,0,0,0,0),focus=(540,760),seed=24,word_y=1500,grade=.8)
def S_night(): A=office(25,True); M=Layer(1); q=Pen(M.c,26); glow(M.c,420,800,700,CYN,.35); desk(q,560,1230,1.3,'ME'); me(q,560,800,1.15,(-9,1),'worry',1,eye=26); q.box(330,1090,460,40,'#2a3038',lw=11) if False else None; desk(q,560,1230,1.3,'ME') if False else None; q.box(130,1230,860,66,WD,lw=14,rim='#e0c0a0'); q.box(250,960,260,250,BLK,lw=14,rim=CYN); q.box(530,1160,170,66,'#ffffff',lw=9); return Shot([A,M],(1,1.13,0,0,0,0),focus=(520,900),seed=27,word_y=1540)
def S_hum():
    A=office(28,True); M=Layer(1); q=Pen(M.c,29); machine(q,540,1580,1.05,{},True); a=Shot([A,M],(1,1.06,0,0,0,0),focus=(540,900),seed=30,sway=13,word_y=1690,grade=1.5); A=office(28,True); M=Layer(1); q=Pen(M.c,29); machine(q,540,1580,1.05,{9:None},True,True); return Swap(a,Shot([A,M],(1.06,1.2,0,0,0,0),focus=(600,1100),seed=30,sway=13,word_y=1640,grade=1.35))
def S_name(): return Swap(slot(31,9,None,(1,1.06,0,0,0,0),label='?',col='#3a4a50',grade=1.0,lit=True),slot(31,9,None,(1.1,1.32,0,0,0,0),label='DAVID',col='#3a4a50',grade=1.0,lit=True))
def S_empty(): return Swap(slot(33,9,None,(1.02,1.1,0,0,0,0),label='DAVID',col='#3a4a50',grade=1.0,lit=True),slot(33,9,None,(1.12,1.3,0,0,0,0),label='SOLD OUT',col='#3a4a50',grade=1.0,lit=True))
def S_who(): A=office(35,True); M=Layer(1); q=Pen(M.c,36,lw=8); glow(M.c,540,1500,900,CYN,.5); me(q,540,800,1.75,(0,0),'worry',1.4,eye=28); return Shot([A,M],(1,1.13,0,0,0,0),focus=(540,800),seed=37,word_y=1540)
def S_dark():
    A=office(38,True); M=Layer(1); q=Pen(M.c,39); [q.line(P,30,col=WRP,taper=False) for P in ()]; [(q.shape([(x,y),(x+60,y+120),(x+20,y+230),(x+90,y+380),(x+30,y+520),(x-30,y+380),(x-10,y+240),(x-50,y+120)],WRP,lw=11,hatch=8,smooth_=False,rim='#ffd0f0')) for x,y in ((40,60),(1010,160))]; me(q,540,900,1.4,(-12,-6),'o',1.6,eye=28); [q.line([(540+s*(230+k*60),560-k*50),(540+s*(270+k*60),500-k*50),(540+s*(250+k*70),440-k*50)],12,col='#ffffff',a=.7) for s in (-1,1) for k in range(3)]; return Shot([A,M],(1,1.13,24,-24,0,0),focus=(540,900),seed=40,sway=14,word_y=1600,grade=1.2)
def torn(q,op): 
    n=17; L_=[(540-op*(.35+.65*math.sin(math.pi*min(1,k/12)))+(24 if k%2 else -24),-200+k*150) for k in range(n)]; R_=[(540+op*(.35+.65*math.sin(math.pi*min(1,k/12)))+(24 if k%2 else -24),-200+k*150) for k in range(n)]
    for P,s in ((L_,-1),(R_,1)): q.shape(P+[(540+s*900,2220),(540+s*900,-260)],WRP,lw=16,smooth_=False,hatch=20,shade=(s*-14,10),rim='#ffd0f0'); [q.line([(a+s*34,b),(a+s*150,b+20)],9,col='#ffffff',a=.5) for a,b in P[1:-1]]; [plain(q.c,'CRUNCHY',540+s*400,300+k*420,92,YL,.8) for k in range(4)]
def S_up():
    a=S_who(); a.L[1]=Layer(1); q=Pen(a.L[1].c,42,lw=8); me(q,540,860,1.75,(0,-15),'worry',1.6,eye=29); a.wy=1560
    A,p=bg(43,'#1a2430'); glow(A.c,540,560,800,LIT,.85); M=Layer(1); q=Pen(M.c,44); torn(q,250); return Swap(a,Shot([A,M],(1,1.22,0,0,0,0),focus=(540,620),seed=45,sway=14,word_y=1520))
def S_end():
    def giant(q,mouth):
        q.shape([(-260,-260),(1340,-260),(1340,1500),(900,1680),(180,1680),(-260,1500)],'#a88a9a',lw=16,hatch=60,shade=(40,20),rim='#ffe0f0'); [(q.oval(540+s*250,360,190,186,'#f6f0dc',lw=17,shade=(20,22)),q.oval(540+s*240,430,56,58,'#d0a030',lw=11),q.oval(540+s*240,434,22,24,'#050505',lw=3,shade=None)) for s in (-1,1)]; [q.line([(540+s*(90),130),(540+s*250,90),(540+s*430,170)],26) for s in (-1,1)]
        if mouth: 
            q.shape([(-20,900),(300,820),(540,800),(780,820),(1100,900),(980,1240),(540,1400),(100,1240)],'#3a0818',lw=17,shade=None); q.shape([(260,1290),(300,1160),(540,1110),(780,1160),(820,1290),(540,1385)],'#d8566a',lw=13,hatch=10,rim='#ffb0c0')
            for k in range(11): t=(k+.5)/11; X=40+1000*t; Y=812+90*(2*t-1)**2; q.shape([(X-42,Y),(X+42,Y),(X+34,Y+120),(X-34,Y+126)],'#f4ecd0',lw=11,smooth_=False,shade=(8,0))
        else: q.line([(240,1010),(540,1050),(840,1010)],24)
    A,p=bg(46,LIT); M=Layer(.9); q=Pen(M.c,47); giant(q,0); F=Layer(1.15); f=Pen(F.c,48); torn(f,430); a=Shot([A,M,F],(1,1.06,0,0,0,0),focus=(540,700),seed=49,word_y=1540,grade=.85)
    A,p=bg(50,LIT); M=Layer(.95); q=Pen(M.c,51); giant(q,1); F=Layer(1.15); f=Pen(F.c,52); me(f,540,1420,.95,(0,-14),'shout',1.7,eye=30); [f.arm([(540+s*620,1500),(540+s*430,1330),(540+s*230,1560)],[190,170,120],'#a88a9a',lw=15,hatch=12,rim='#ffe0f0') for s in (-1,1)]; return Swap(a,Shot([A,M,F],(1,1.26,0,0,0,0),focus=(540,860),seed=53,sway=14,word_y=690,grade=.85))
if __name__=='__main__': main(globals(),dict(machine=.84,watch=.8,glasses=.78,eye=.78,price=.8,cheap=.8,hum=1.15,laugh=.92))
