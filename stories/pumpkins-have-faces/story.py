from inkx import *
PUM='#e07a22'; PUL='#ffb04e'; PUD='#a84a14'; VINE='#3f7a4a'; EAR='#3a2a40'; SKY='#141a3c'; LOW='#5a4a86'; SK='#c98f6a'; SHIRT='#c9a23a'; LIT='#ffd070'
def leaf(p,x,y,z,a=0,col=VINE): at(p,x,y,a,z,lambda:(p.shape([(0,0),(-50,-20),(-90,-70),(-44,-76),(-30,-130),(4,-96),(40,-134),(50,-78),(92,-70),(52,-18)],col,lw=8,shade=(10,10),hatch=8,rim='#9ad8a0'),p.line([(0,0),(2,-90)],5),p.line([(0,-20),(-50,-60)],4),p.line([(0,-20),(50,-60)],4)))
def vine(p,pts,w=26,col=VINE,lv=1):
    p.arm(pts,[w]*len(pts),col,lw=max(5,w*.25),shade=(0,w*.22),hatch=8,rim='#9ad8a0'); Q=p.curve(pts,False,5)
    for i,(x,y) in enumerate(Q[3::7]):
        if lv: leaf(p,x,y,w/38,p.r.uniform(-1.2,1.2)+(0 if i%2 else 3.1))
def pump(p,x,y,z,k=None,open_=0,mouth=None,look=(0,0),rot=0,stem=True):
    """x,y = middle; k = face: father, sister, gran, uncle, aunt"""
    c=p.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z)
    if stem: p.arm([(0,-150),(-8,-215),(34,-262)],[64,44,52],VINE,lw=9,shade=(12,0),hatch=8,rim='#9ad8a0')
    for i in (-2,2,-1,1,0): p.oval(i*74,0,96 if i else 104,172-abs(i)*13,PUM,lw=9,shade=(22,18),hatch=7,rim=PUL)
    if k:
        q=dict(lw=8,shade=(8,9),rim=PUL); 
        nose={'father':[(-14,-54),(20,-50),(44,-14),(20,10),(48,40),(16,58),(-34,52),(-40,30),(-10,14),(-24,-16)],'sister':[(-8,-30),(8,-30),(22,22),(0,36),(-22,22)],'gran':[(-10,-40),(10,-40),(40,26),(4,50),(-40,26)]}.get(k,[(-12,-40),(12,-40),(34,30),(0,44),(-34,30)])
        for i in (-1,1):
            if open_: p.oval(i*78,-44,48,46,'#4a1c08',lw=7,shade=None); p.oval(i*78,-44,40,39,'#f8f2dc',lw=5,shade=(6,6),sa=.25); c.arc(i*78+look[0],-44+look[1],8,0,7); fill(c,'#050505')
            else: p.oval(i*78,-40,50,38,PUL if k!='gran' else PUM,**q); p.line([(i*78-48,-34),(i*78,-12),(i*78+48,-34)],10); [p.line([(i*78+t*18,-14-abs(t)*5),(i*78+t*22,6-abs(t)*6)],5) for t in (-2,-1,0,1,2)]
            p.line([(i*130,-92+(14 if k=='gran' else 0)),(i*80,-108),(i*30,-90)],15 if k in('father','uncle') else 8,col=PUD if k!='father' else '#5a2408')
        p.shape(nose,PUM,**q)
        m=mouth or {'sister':'smile','father':'flat','gran':'o'}.get(k,'flat')
        if m=='smile': p.teeth(0,92,190,44,1.5,col='#fff0c8',n=9,curve=-0) if False else p.teeth(0,104,190,40,1.5,col='#fff0c8',n=9,curve=34)
        elif m=='o': p.oval(0,98,36,22 if not open_ else 40,'#2a0c06',lw=8,shade=None); [p.line([(i*52,70),(i*66,96),(i*54,122)],6) for i in (-1,1)]
        elif m=='shout': p.teeth(0,100,150,84,1.6,col='#fff0c8',n=7,open_=1)
        else: p.shape([(-60,96),(-20,84),(0,90),(20,84),(60,96),(20,116),(-20,116)],PUD,**q); p.line([(-62,97),(0,102),(62,97)],7)
        if k=='gran': [p.line([(s*(110+j*14),-20+j*22),(s*(80+j*10),6+j*24),(s*(96+j*8),30+j*24)],6) for s in (-1,1) for j in range(3)]; [p.line([(-90,-134+j*16),(0,-146+j*16),(90,-134+j*16)],5) for j in range(2)]
        if k=='father': p.shape([(-74,84),(-40,60),(0,68),(40,60),(74,84),(30,82),(0,78),(-30,82)],PUD,lw=7,hatch=10)
    c.restore()
def field(seed,hor=1000,moon=(820,230),house=True,rows=True):
    L=Layer(.6); p=Pen(L.c,seed); c=L.c; p.sky(SKY,LOW,hor=hor,clouds=6,tint='#3a3a76',stars=50)
    if moon: glow(c,*moon,360,'#ffe8c0',.45); p.oval(*moon,86,86,'#f4e2b8',lw=8,shade=(24,10))
    [p.foliage(x,hor-10,150,90+p.r.uniform(0,60),'#26304e',rim='#5a6aa0') for x in range(-200,1300,190)]
    if house: p.house(130,hor-120,190,130,'#5a4a72','#241c34')
    p.box(-B,hor,LW,1500,EAR,lw=11,hatch=70,shade=None); [p.line([(540+(x-540)*.25,hor+6),(540+(x-540)*2.2,2200)],10,a=.7) for x in range(-500,1700,170)]; vgrad(c,-B,hor,LW,1200,[(0,'#5a4a86',.35),(1,'#07060f',.45)]); return L
def me(p,x,y,z,look=(3,2),mouth='worry',brow=1,body=True,**k):
    if body: p.coat(x,y+138*z,z,SHIRT,lapel=False,pattern='plaid',hands=k.pop('hands',SK),rim='#ffe0a0',**k)
    p.head(x,y,z,SK,'#6a2f5a','beanie',look,mouth,brow); [p.line([(x+a*z,y+(60+b)*z),(x+(a+3)*z,y+(70+b)*z)],3.5*z,smooth_=False,a=.7) for a in range(-60,64,9) for b in (0,22,44) if abs(a)<66-b*.5 and not(abs(a)<34 and b<44)]
FAM=('father','sister','gran','uncle','aunt')
def S_field():
    A=field(1,900); M=Layer(1); p=Pen(M.c,2); glow(M.c,540,900,760,PUL,.3); [pump(p,x,y,z,k) for x,y,z,k in ((90,1010,.55,'uncle'),(1000,1000,.6,'aunt'),(360,1000,.5,'gran'))]; vine(p,[(-200,1350),(200,1290),(560,1380),(1300,1270)]); pump(p,540,1000,1.65,'father'); leaf(p,250,1260,1.2,-.4); leaf(p,860,1270,1.3,.5); F=Layer(1.35); f=Pen(F.c,3); [leaf(f,x,1940,2.2,a,'#1e3a30') for x,a in ((60,.3),(980,-.3))]
    return Shot([A,M,F],(1,1.14,16,-16,0,0),focus=(540,960),seed=1,punch=(1.55,540,980,1480),word_y=1480)
def macro(seed,k,open_=0,z=3.1,x=540,y=800,mv=(1,1.2,0,0,0,0),mouth=None,look=(0,0),wy=1420,rot=0,face=None):
    A,p=bg(seed,EAR,.8); [leaf(p,p.r.uniform(-200,1280),p.r.uniform(0,2100),p.r.uniform(1.4,2.6),p.r.uniform(0,6),p.r.choice(['#2a5438','#346444'])) for _ in range(26)]; shadow(A.c,.5); M=Layer(1); q=Pen(M.c,seed+1); glow(M.c,540,760,800,PUL,.3); pump(q,x,y,z,k,open_,mouth,look,rot); return Shot([A,M],mv,focus=(x,y),seed=seed,word_y=wy)
def S_mole():
    s=macro(5,'father',z=2.5,mv=(1,1.12,0,0,0,0)); q=Pen(s.L[1].c,55); q.arm([(1200,1700),(960,1330),(760,960)],[240,190,120],SHIRT,lw=12,hatch=14,rim='#ffe0a0'); q.hand(760,980,2.2,SK,math.pi-.6,1); return s
def S_smile(): return macro(7,'sister',z=2.7,rot=-.12,mv=(1.05,1.25,-16,16,0,0),wy=1440)
def S_gran():
    A=field(9,860,(200,220)); M=Layer(1); p=Pen(M.c,10); vine(p,[(-200,1300),(300,1360),(800,1290),(1300,1360)]); pump(p,560,1000,1.9,'gran'); [p.line([(560+i*60+a*30,1230+a*20),(560+i*90+a*46,1180-abs(a)*10),(560+i*70+a*70,1130)],7,col='#dfe6f4',a=.55) for i in (-1,1) for a in (0,1)]; 
    return Shot([A,M],(1,1.1,0,0,0,0),focus=(560,1000),seed=11,punch=(1.7,560,1080,1500),word_y=1520)
def neighbor(p,x,y,z,arms=True):
    p.coat(x,y+138*z,z,'#4a6a9a',lapel=False,arms=False,hands=None,w=1.25,rim='#b0d0ff',neck='#dba890'); p.shape([(x-90*z,y+230*z),(x+90*z,y+230*z),(x+110*z,y+900*z),(x-110*z,y+900*z)],'#7a5a3a',smooth_=False,lw=9*z,hatch=20); [p.line([(x+i*80*z,y+240*z),(x+i*100*z,y+150*z)],22*z,col='#7a5a3a',taper=False) for i in (-1,1)]
    p.head(x,y,z,'#e0ac90','#c9c0b0','bald',(5,0),None,-.3,age=1,eye=21); p.teeth(x,y+90*z,96*z,44*z,z,open_=1,curve=14*z,n=6); p.shape([(x-110*z,y-76*z),(x-96*z,y-150*z),(x,y-186*z),(x+96*z,y-150*z),(x+110*z,y-76*z),(x,y-96*z)],'#3a5a4a',lw=8*z,hatch=14,rim='#9ad8a0'); p.shape([(x-110*z,y-74*z),(x-20*z,y-100*z),(x+170*z,y-70*z),(x+60*z,y-60*z)],'#2a4438',lw=7*z)
def S_neigh():
    A=field(12,1100,(180,200)); M=Layer(1); p=Pen(M.c,13); [(p.box(x,900,44,420,'#8a6a48',lw=9,hatch=8)) for x in (-60,240,820,1060)]; [p.box(-260,y,1600,40,'#8a6a48',lw=9,hatch=20,rim='#d9b080') for y in (980,1150)]; neighbor(p,560,720,1.5); p.arm([(740,1100),(900,1240),(840,900)],[150,130,96],'#4a6a9a',lw=11,rim='#b0d0ff'); p.hand(842,910,1.5,'#e0ac90',math.pi,1); return Shot([A,M],(1,1.13,14,-14,0,0),focus=(560,800),seed=14,word_y=1430)
def S_knife():
    A,p=bg(15,'#4a3a66'); [p.box(-B,y,LW,150,'#6a4a34',lw=10,hatch=12,shade=(0,10)) for y in range(1150,2200,150)]; shadow(A.c,.4); M=Layer(1); q=Pen(M.c,16); glow(M.c,540,500,800,LIT,.35); pump(q,480,1000,1.7,'uncle'); q.shape([(560,300),(640,300),(650,820),(600,900),(556,820)],'#b8c4d8',smooth_=False,lw=11,shade=(16,0),rim='#ffffff',hatch=6); q.box(552,110,96,200,'#5a3424',lw=11); q.arm([(1300,-120),(1000,60),(760,190)],[260,210,140],'#4a6a9a',lw=12,hatch=12,rim='#b0d0ff'); q.hand(740,190,2.0,'#e0ac90',1.6,1); return Shot([A,M],(1,1.15,0,0,0,24),focus=(560,860),seed=17,word_y=1480)
def S_teeth():
    def half(seed,full):
        A,p=bg(seed,'#6a4a34',.8); [p.line([(-B,y),(W+B,y+10)],8) for y in range(-200,2200,170)]; shadow(A.c,.5); M=Layer(1); q=Pen(M.c,seed+1); glow(M.c,540,760,800,LIT,.3); q.shape([(120,800),(170,480),(360,350),(540,390),(720,350),(910,480),(960,800),(890,1090),(700,1220),(540,1190),(380,1220),(190,1090)],PUM,lw=15,shade=(30,30),rim=PUL,hatch=14); q.oval(540,790,350,350,'#f0a848',lw=11,shade=(-14,-14)); q.oval(540,790,300,300,'#4a1608',lw=11,shade=(-30,-30),hatch=10)
        if full:
            for r,n in ((265,24),(205,19),(145,14),(86,8)):
                for i in range(n): a=6.283*i/n+r; X,Y=540+math.cos(a)*r,790+math.sin(a)*r; at(q,X,Y,a+math.pi/2,1,lambda:q.shape([(-26,-26),(0,-32),(26,-26),(23,14),(10,36),(0,20),(-10,36),(-23,14)],'#f6ecd0',lw=6,shade=(6,5),sa=.3))
        return A,M
    return Swap(Shot(half(18,0),(1,1.06,0,0,0,0),focus=(540,790),seed=19,word_y=1430),Shot(half(18,1),(1.12,1.36,0,0,0,0),focus=(540,790),seed=19,word_y=1430))
def S_phone():
    A,p=bg(21,'#4a3a66'); [p.shape([(x,-B),(x+34,-B),(x+34,1200),(x,1200)],'#5a4a7a',lw=.1,outline=False,shade=None) for x in range(-240,1340,90)]; p.box(620,250,330,430,SKY,lw=15,shade=None,inner=lambda c:(vgrad(c,620,250,330,430,[(0,SKY,1),(1,LOW,1)]),[pump(p,x,640,.26,'gran') for x in (690,800,900)])); p.line([(785,250),(785,680)],10); M=Layer(1); q=Pen(M.c,22); glow(M.c,200,300,800,LIT,.4); me(q,470,800,1.6,(-9,3),arms=False,hands=None); q.arm([(690,1190),(850,1330),(690,960)],[170,150,110],SHIRT,lw=12,rim='#ffe0a0'); q.arm([(640,700),(700,830),(640,990)],[70,46,70],'#a83a3a',lw=11,rim='#ff9a8a'); q.hand(690,960,1.6,SK,math.pi-.1,1); q.line([(640,1010),(620,1200),(700,1300),(600,1500),(660,1800)],13); return Shot([A,M],(1,1.13,0,0,0,0),focus=(480,820),seed=23,word_y=1480)
def S_house():
    A=field(24,1080,(860,200),house=False); M=Layer(1); p=Pen(M.c,25); p.house(210,760,660,520,'#7a6a9a','#2a2038',win=((.2,.2),(.8,.2)),lit='#1a1c34'); p.box(480,1010,130,270,'#5a2c3a',lw=10); F=Layer(1.3); f=Pen(F.c,26); f.shape([(-260,1500),(100,1420),(980,1420),(1340,1500),(1340,2200),(-260,2200)],'#8a3a3a',lw=14,hatch=20,rim='#ff9a8a'); a=Shot([A,M,F],(1,1.16,0,0,0,0),focus=(540,960),seed=27,word_y=1390)
    A2,p=bg(28,'#5a5280'); p.box(610,230,280,360,SKY,lw=14,shade=None); p.line([(750,230),(750,590)],10); shadow(A2.c,.4); M2=Layer(1); q=Pen(M2.c,29); q.shape([(140,700),(180,520),(540,470),(900,520),(940,700),(940,1100),(140,1100)],'#6a4a34',lw=13,hatch=20,rim='#c99a62'); q.shape([(190,850),(890,850),(1060,1700),(20,1700)],'#c9c2d8',smooth_=False,lw=13,hatch=20,shade=(20,20)); q.shape([(250,760),(540,720),(830,760),(810,890),(540,920),(270,890)],'#ece6f4',lw=11,shade=(12,14)); [leaf(q,q.r.uniform(230,860)+(y-900)*q.r.uniform(-.15,.15),y,q.r.uniform(1.0,1.6),q.r.uniform(-3,3),q.r.choice([VINE,'#c9742a','#8a5a2a'])) for y in range(830,1560,24)]
    return Swap(a,Shot([A2,M2],(1.05,1.2,0,0,0,0),focus=(540,1000),seed=30,word_y=1640))
def S_vines():
    A=field(31,1180,(140,180),house=False); M=Layer(1); p=Pen(M.c,32); p.house(170,640,740,700,'#7a6a9a','#2a2038',win=((.2,.2),(.5,.2),(.8,.2),(.2,.62),(.8,.62)),lit='#101226')
    for wx,wy,tx,ty in ((318,800,-100,1500),(540,800,560,1640),(762,800,1200,1480),(318,1090,160,1720),(762,1090,960,1720)): vine(p,[(wx,wy),(wx+(tx-wx)*.15,wy+170),(wx+(tx-wx)*.5,wy+(ty-wy)*.55),(tx,ty)],40)
    return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,1000),seed=33,punch=(1.7,540,900,1360),word_y=1560)
def S_back():
    A=field(34,820,(540,200)); M=Layer(1); p=Pen(M.c,35); [vine(p,[(x0,2100),(x0*.7+162,1500),(540+(x0-540)*.3,1150),(540+(x0-540)*.12,900)],w) for x0,w in ((-300,60),(180,56),(860,56),(1380,60))]; me(p,540,960,.0001) if False else bareback(p,540,1020,.72,SK,'#6a2f5a',SHIRT,h=560,pattern='plaid',legs=240); return Shot([A,M],(1,1.12,0,0,0,0),focus=(540,900),seed=36,punch=(1.6,540,900,1420),word_y=1620)
def crowd(seed,op,look=(0,0),gap=False,mouth=None):
    A=field(seed,640,(200,170)); M=Layer(1); p=Pen(M.c,seed+1); glow(M.c,540,1000,900,PUL,.25); n=0
    for y,z,k in ((760,.55,5),(960,.78,4),(1230,1.08,3)):
        for i in range(k): n+=1; X=540+(i-(k-1)/2)*1180/k; pump(p,X,y+p.r.uniform(-14,14),z,FAM[(n*3)%5],op,mouth,look,p.r.uniform(-.1,.1)) if not(gap and y==1230 and i==1) else None
    return A,M,p
def S_count(): A,M,p=crowd(37,0); return Shot([A,M],(1.04,1.12,50,-50,0,0),focus=(540,960),seed=38,word_y=1540)
def S_miss():
    A,M,p=crowd(37,0,gap=True); p.oval(540,1330,180,50,'#1a1024',lw=11,hatch=14,shade=(0,-10)); p.line([(540,1330),(560,1250),(620,1220)],20,col=VINE); return Shot([A,M],(1,1.06,0,0,0,0),focus=(540,1200),seed=39,punch=(1.9,540,1270,1500),word_y=1540)
def S_safe():
    A=field(41,1000,(840,220)); M=Layer(1); p=Pen(M.c,42); glow(M.c,300,900,800,LIT,.25); [pump(p,x,1330,.8,k) for x,k in ((60,'aunt'),(1020,'uncle'))]; me(p,540,760,1.55,(0,0),'smirk',.2,arms=False,hands=None); return Shot([A,M],(1,1.14,0,0,0,0),focus=(540,780),seed=43,word_y=1450)
def S_itch():
    A=field(44,1100,(180,220)); M=Layer(1); p=Pen(M.c,45); bareback(p,520,780,1.9,SK,'#6a2f5a',SHIRT,pattern='plaid',arms=False); p.arm([(980,1700),(1020,1240),(800,930)],[230,190,130],SHIRT,lw=12,hatch=12,rim='#ffe0a0'); p.hand(790,930,2.0,SK,1.75,-1); [p.line([(590+k*24,900-k*6),(600+k*24,940)],7,col='#c04a3a') for k in range(3)]; return Shot([A,M],(1,1.2,0,0,0,0),focus=(560,900),seed=46,word_y=1450)
def S_stem():
    a=S_itch(); a.wy=1450; A,p=bg(47,SK,.9); [p.line([(p.r.uniform(-100,1180),y),(p.r.uniform(-100,1180),y+20)],4,a=.35) for y in range(300,2100,70)]; p.shape([(-260,-260),(1340,-260),(1340,360),(1000,470),(760,420),(540,500),(320,420),(80,470),(-260,360)],'#6a2f5a',lw=15,hatch=60,rim='#c080b0'); shadow(A.c,.45); M=Layer(1); q=Pen(M.c,48); q.shape([(330,1010),(420,880),(540,850),(660,880),(750,1010),(660,1130),(540,1160),(420,1130)],PUM,lw=12,shade=(18,18),hatch=20,rim=PUL); [q.line([(540,1000),(540+math.cos(a_)*330,1000+math.sin(a_)*260)],8,col=PUD) for a_ in np.linspace(0,5.9,11)]
    q.arm([(540,1010),(520,860),(590,700),(560,590)],[170,120,96,120],VINE,lw=14,shade=(24,0),hatch=30,rim='#9ad8a0'); [q.line([(500+k*36,980),(490+k*34,820),(560+k*26,640)],7,a=.7) for k in range(3)]; leaf(q,690,760,1.7,1.0); q.line([(500,830),(380,760),(330,840),(390,880),(410,820)],14,col=VINE); return Swap(a,Shot([A,M],(1,1.26,0,0,0,0),focus=(540,860),seed=49,sway=9,word_y=1430))
def S_wake(): A,M,p=crowd(37,1,(0,8)); return Shot([A,M],(1,1.22,0,0,0,0),focus=(540,960),seed=51,sway=11,word_y=1540)
def S_end():
    A=field(52,1100,(860,200)); M=Layer(1); p=Pen(M.c,53); pump(p,660,1010,1.75,'father',1,look=(-14,-6)); F=Layer(1.15); f=Pen(F.c,54); me(f,240,1000,1.25,(9,0),'grit',1.4,arms=False,hands=None); f.arm([(250,836),(240,780),(280,740)],[40,28,34],VINE,lw=8); a=Shot([A,M,F],(1,1.08,0,0,0,0),focus=(560,960),seed=55,word_y=1500)
    return Swap(a,macro(56,'father',1,3.2,540,800,(1.05,1.4,0,0,0,0),'shout',(0,4),1600))
if __name__=='__main__': main(globals(),{})
