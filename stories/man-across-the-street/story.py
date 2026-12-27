import sys; from horror import *
INK=rgb('#070d10'); AMB='#f2a63b'
R0=np.random.default_rng(11)

# ---- the building opposite ----
def facade():
    k=Canvas(); c=k.c
    vgrad(c,-MX,-MY,CW,CH,[(0,'#1d343a',1),(.55,'#152a30',1),(1,'#0b171b',1)])
    # bricks
    for j,y in enumerate(range(-120,2040,17)):
        for x in range(-100+(j%2)*22,1200,44):
            v=R0.uniform(0,1)
            if v>.35: rect(c,x+1,y+1,42,15,'#2c4a50' if v>.8 else '#0a1518',.10+.16*R0.uniform())
    for y in (130,640,1190,1720): 
        rect(c,-80,y-34,1260,30,'#24414a'); rect(c,-80,y-4,1260,12,'#050b0d',.8); rect(c,-80,y-34,1260,4,'#4b6e74',.6)
    wins=[(x,y) for y in (-230,240,755,1300,1830) for x in (70,425,780)]
    for x,y in wins:
        lit=(x,y)==(425,755)
        rect(c,x-24,y-24,278,388,'#0b1619'); rect(c,x-34,y+356,298,26,'#35545a'); rect(c,x-34,y+380,298,16,'#050a0c',.8)
        rect(c,x-24,y-40,278,18,'#35545a')
        if lit: continue
        vgrad(c,x,y,230,340,[(0,'#0d1c21',1),(1,'#070f12',1)])
        c.save(); c.rectangle(x,y,230,340); c.clip()
        s=R0.uniform(-60,120); c.move_to(x+s,y); c.line_to(x+s+70,y); c.line_to(x+s-60,y+340); c.line_to(x+s-130,y+340); fill(c,'#6d959b',.10)
        if R0.uniform()>.4:   # half-drawn blind
            h=R0.uniform(60,190)
            for yy_ in range(int(y),int(y+h),11): rect(c,x,yy_,230,8,'#26393c',.8)
        c.restore(); rect(c,x+111,y,8,340,'#0b1619'); rect(c,x,y+150,230,8,'#0b1619')
    # drainpipe
    rect(c,722,-MY,17,CH,'#0a1417'); rect(c,724,-MY,4,CH,'#46666b',.6)
    for y in range(0,1950,330): rect(c,714,y,33,16,'#0a1417')
    return k.done()
FAC=facade()
def litwin(c,x,y,w,h,a=1):
    vgrad(c,x,y,w,h,[(0,'#ffd283',a),(.5,AMB,a),(1,'#a85a1a',a)])
    rect(c,x+w*.72,y+h*.16,w*.17,h*.2,'#7c3f12',.55*a)          # picture on his wall
def frame(c,x,y,w,h,b=8): rect(c,x+w/2-b/2,y,b,h,'#0b1619'); rect(c,x,y+h*.44,w,b,'#0b1619')

def wave_arm(c,x,y,s,t,col,up=1.0,side=1,speed=5.2,amp=.38,fing=1.0,ln=1.0):
    """shoulder at x,y"""
    sw=math.sin(t*speed)*amp*up
    ex=x+side*lerp(18,62,up)*s; ey=y+lerp(125,62,up)*s*ln
    a=lerp(math.pi-.12*side,side*.10+sw,up); L=112*s*ln
    hx=ex+math.sin(a)*L; hy=ey-math.cos(a)*L
    limb(c,[(x,y+6*s),((x+ex)/2+side*7*s,(y+ey)/2),(ex,ey),((ex+hx)/2,(ey+hy)/2),(hx,hy)],[52*s,46*s,38*s,32*s,23*s],col)
    hand(c,hx,hy,.92*s,a,col,length=fing)

def myframe(c):
    """my own window, seen from inside"""
    for x,w in ((-MX,MX+58),(1022,MX+58)): rect(c,x,-MY,w,CH,'#04080a')
    rect(c,-MX,-MY,CW,MY+52,'#04080a'); rect(c,-MX,1742,CW,400,'#04080a'); rect(c,-MX,1742,CW,5,'#3a5a60',.7)
    rect(c,58,52,4,1690,'#2b464b',.7)

A_rain=Rain(130,2)
def s_street(t,d,me=False,wave=1.0,sign=0):
    k=Canvas(FAC); c=k.c; x,y,w,h=425,755,230,340
    fl=1-.05*(math.sin(t*31)>.93)
    glow(c,540,930,760,AMB,.34*fl,1.1); litwin(c,x,y,w,h)
    c.save(); c.rectangle(x,y,w,h); c.clip()
    torso(c,535,945,.62,INK); limb(c,[(478,962),(466,1040),(470,1120)],[30,26,20],INK)
    wave_arm(c,590,962,.62,t,INK,up=wave,amp=.42)
    c.restore(); frame(c,x,y,w,h)
    A_rain.draw(c,t); myframe(c)
    if me:
        glow(c,540,1500,620,'#7fb0b8',.10)
        u=smooth(.5,1.3,t); ink=rgb('#020405')
        torso(c,400,1530,1.75,ink,1.0,.9,math.sin(t*1.1)*.03); wave_arm(c,545,1570,1.75,t+.3,ink,up=u,amp=.33)
    return k.done()

# ---- his window, close ----
def hiswin():
    k=Canvas(); c=k.c; c.set_source_rgb(0,0,0); rect(c,-MX,-MY,CW,CH,'#0d1a1e')
    for j,y in enumerate(range(-120,2040,58)):
        for x in range(-160+(j%2)*75,1200,150):
            rect(c,x+3,y+3,144,52,'#2c4a50',.10+.25*R0.uniform())
    rect(c,60,480,960,1270,'#0a1417'); rect(c,20,1690,1040,70,'#35545a'); rect(c,20,1690,1040,6,'#6d959b',.7); rect(c,20,1760,1040,40,'#04080a',.8)
    x,y,w,h=100,520,880,1170; litwin(c,x,y,w,h)
    vgrad(c,x,1200,w,490,[(0,'#5a2a0c',0),(1,'#3a1a08',.8)])
    # wallpaper stripes + lamp
    for i in range(12): rect(c,x+i*76,y,34,h,'#9c5215',.13)
    glow(c,240,800,340,'#ffe6a0',.6); c.move_to(180,860); c.line_to(300,860); c.line_to(270,765); c.line_to(210,765); fill(c,'#ffdf94',.95); rect(c,236,860,8,830,'#4a230a',.8)
    return k.done()
HIS=hiswin(); B_rain=Rain(110,5,a=.26)
def paper(c,lines,cx,cy,w,h,rot=0,size=150):
    c.save(); c.translate(cx,cy); c.rotate(rot)
    c.rectangle(-w/2+10,-h/2+14,w,h); fill(c,'#1a0c04',.45)
    c.move_to(-w/2,-h/2+5); c.line_to(w/2,-h/2-4); c.line_to(w/2-5,h/2); c.line_to(-w/2+6,h/2-6); c.close_path(); fill(c,'#e9dfc6')
    for i in range(1,4): rect(c,-w/2+4,-h/2+h*i/4,w-8,2,'#a89878',.35)
    c.move_to(w/2-5,h/2); c.line_to(w/2-54,h/2-2); c.line_to(w/2-8,h/2-46); fill(c,'#c9bb98')
    n=len(lines); y=-(n-1)*size*.46+size*.32
    for l in lines:
        for dx,dy in ((0,0),(2.5,1),(-1,2.5)): text(c,l,dx,y+dy,size,'HorrorHand','#17110d')
        y+=size*.92
    c.restore()
def grip(c,cx,cy,w,h,s=1.35):
    """fingers over the paper's side edges"""
    for side in (-1,1):
        x=cx+side*(w/2-8)
        for i in range(4):
            y=cy+h*.13+i*31*s; c.set_line_cap(1); c.set_line_width(24*s); c.set_source_rgba(*INK)
            c.move_to(x+side*30,y+6); c.line_to(x-side*(34+(i in(1,2))*9),y); c.stroke()
def s_sign(t,d,lines,rise=True,size=190,w=720,h=560,flick=0,shake=0):
    k=Canvas(HIS); c=k.c
    c.save(); c.rectangle(100,520,880,1170); c.clip()
    torso(c,540,1010,2.1,INK,1,.9,.0)
    u=smooth(.9,1.9,t) if rise else smooth(-.6,.25,t)
    j=shake*math.sin(t*47)*3; cy=lerp(2050,1330,u)+j+math.sin(t*1.7)*4; cx=540+j*.7
    limb(c,[(348,1075),(214,1230),(cx-w/2-14,cy+h*.24)],[112,96,60],INK); limb(c,[(732,1075),(866,1230),(cx+w/2+14,cy+h*.24)],[112,96,60],INK)
    paper(c,lines,cx,cy,w,h,math.sin(t*1.3)*.008-.012,size); grip(c,cx,cy,w,h)
    if flick:
        z=flick*(.75 if math.sin(t*23)+math.sin(t*37)>1.0 else 0); rect(c,100,520,880,1170,'#0a0502',z)
    c.restore()
    rect(c,100,516,880,12,'#0a1417'); B_rain.draw(c,t)
    return k.done()

# ---- my room ----
def room():
    k=Canvas(); c=k.c
    vgrad(c,-MX,-MY,CW,CH,[(0,'#0a1316',1),(.7,'#101d21',1),(1,'#0a1214',1)])
    for x in range(-60,1200,48): rect(c,x,-MY,2,1500,'#22383d',.35)
    # floor
    c.move_to(-MX,1420); c.line_to(1140,1420); c.line_to(1140,2030); c.line_to(-MX,2030); fill(c,'#0c1517')
    for i in range(-14,15): c.move_to(330+i*60,1420); c.line_to(330+i*230,2030); c.set_line_width(2); c.set_source_rgba(*rgb('#1f3338',.7)); c.stroke()
    rect(c,-MX,1392,CW,28,'#16272b'); rect(c,-MX,1392,CW,3,'#34525a',.7)
    # window at left with the lit one far behind
    c.save(); c.rectangle(120,520,400,640); c.clip(); vgrad(c,120,520,400,640,[(0,'#27474f',1),(1,'#152b31',1)])
    for y in range(520,1160,13): rect(c,120,y,400,1.5,'#0e1e22',.6)
    for x,y in ((150,570),(300,570),(430,570),(150,790),(430,790),(150,1010),(300,1010),(430,1010)): rect(c,x,y,66,108,'#0a1619')
    glow(c,333,845,210,AMB,.6); litwin(c,300,790,66,108); c.rectangle(300,790,66,108); c.clip(); torso(c,333,850,.2,INK); c.restore()
    c.set_line_width(16); c.set_source_rgba(*rgb('#04080a')); c.rectangle(120,520,400,640); c.stroke(); rect(c,316,520,9,640,'#04080a'); rect(c,96,1160,448,22,'#1b2f34')
    # light on floor
    c.move_to(150,1424); c.line_to(500,1424); c.line_to(700,1800); c.line_to(120,1800); fill(c,'#5f8d95',.13)
    # bed edge
    c.move_to(-60,1560); c.curve_to(120,1500,250,1530,300,1600); c.line_to(330,2030); c.line_to(-60,2030); fill(c,'#060b0d'); c.move_to(-60,1560); c.curve_to(120,1500,250,1530,300,1600); c.set_line_width(4); c.set_source_rgba(*rgb('#47686f',.6)); c.stroke()
    return k.done()
ROOM=room()
def s_room(t,d):
    k=Canvas(ROOM); c=k.c; o=smooth(.6,4.0,t)
    x,y,w,h=700,640,270,780
    rect(c,x-22,y-22,w+44,h+22,'#1b2f34'); rect(c,x,y,w,h,'#010203')
    # something tall in the doorway, barely there
    u=smooth(2.3,3.8,t); torso(c,x+w*.60,y+215,.98,rgb('#0c181b',u),.72,1.25,.16*u)
    dw=lerp(w,w*.22,o); sk=lerp(0,60,o)      # door swinging toward us on its left hinge
    c.move_to(x,y); c.line_to(x+dw,y-sk); c.line_to(x+dw,y+h+sk*1.2); c.line_to(x,y+h); fill(c,'#1d3338')
    for a,b in ((.07,.44),(.52,.94)):
        c.move_to(x+dw*.16,y+h*a); c.line_to(x+dw*.84,y+h*a-sk*.6); c.line_to(x+dw*.84,y+h*b+sk*.6); c.line_to(x+dw*.16,y+h*b); fill(c,'#14262a')
    c.arc(x+dw*.9,y+h*.53,9,0,7); fill(c,'#7e8f86')
    # me at the glass
    ink=rgb('#020506'); torso(c,430,1000,1.05,ink,1,.9,math.sin(t)*.02)
    limb(c,[(340,1025),(318,1150),(326,1290)],[54,46,34],ink); limb(c,[(520,1025),(542,1150),(534,1290)],[54,46,34],ink)
    return k.done()

# ---- reflection ----
def night_glass():
    k=Canvas(FAC); c=k.c; glow(c,540,930,500,AMB,.25); litwin(c,425,755,230,340); frame(c,425,755,230,340); k.done()
    b=cv2.GaussianBlur(k.buf,(0,0),15); b[:,:,:3]=cv2.convertScaleAbs(b[:,:,:3],alpha=.55); b[:,:,3]=255; return b
NG=night_glass(); DROPS=[(R0.uniform(60,1020),R0.uniform(60,1740),R0.uniform(3,9),R0.uniform(0,1)) for _ in range(150)]
def face_me(c,cx,y,s,a):
    for sx in(-1,1):
        glow(c,cx+sx*19*s,y-103*s,17*s,'#06090a',.55*a,.75); c.arc(cx+sx*19*s,y-104*s,2.6*s,0,7); fill(c,'#dbe9e6',.8*a)
    c.move_to(cx-4*s,y-80*s); c.line_to(cx+5*s,y-78*s); c.set_line_width(2*s); c.set_source_rgba(*rgb('#0a1113',.5*a)); c.stroke()
    c.move_to(cx-13*s,y-61*s); c.curve_to(cx-5*s,y-59*s,cx+5*s,y-59*s,cx+13*s,y-61*s); c.stroke()
def s_glass(t,d,mode):
    k=Canvas(NG); c=k.c
    if mode=='up': u,o,it=1,0,0
    elif mode=='down': u,o,it=1-smooth(.5,1.7,t),0,smooth(2.2,3.6,t)*.35
    else: u,o,it=0,smooth(.1,1.6,t),1
    lt=0
    if mode=='other':
        lt=max(math.exp(-max(0,t-1.7)*3.2)*(t>1.7),math.exp(-max(0,t-1.95)*2.2)*(t>1.95))
    # the other one: too tall, too thin, arm too long
    if it>0:
        g=.22+.55*o+.3*lt; col=rgb('#5f8086' if lt<.5 else '#9fc0c2',min(1,g*it)*.62)
        k2=Canvas(); e=k2.c; tc=(col[0],col[1],col[2],1)
        torso(e,705,640,1.5,tc,.74,1.7,.20+.03*math.sin(t*.9))
        if mode=='other': wave_arm(e,800,665,1.55,t,tc,up=1,amp=.30,speed=3.1,fing=1.75,ln=1.32)
        else: wave_arm(e,800,665,1.55,.0,tc,up=smooth(2.0,3.6,t),amp=.30,speed=3.1,fing=1.75,ln=1.32)
        k2.done(); c.set_source_surface(k2.s,-MX,-MY); c.paint_with_alpha(col[3])
        if o>0:
            hx,hy=724,452
            for sx in(-1,1):
                glow(c,hx+sx*31,hy+sx*6,34,'#010203',.95*o,1.25); c.arc(hx+sx*31,hy+sx*6,3.6+1.5*lt,0,7); fill(c,'#fff3d6',o)
            c.save(); c.translate(hx-6,hy+56); c.rotate(.2); q=22+26*smooth(1.7,3.6,t); c.move_to(-q,-4-q*.12); c.curve_to(-q*.4,6,q*.4,6,q,-4-q*.12); c.set_line_width(3.4); c.set_line_cap(1); c.set_source_rgba(*rgb('#010203',.9*o)); c.stroke(); c.restore()
    # me
    k3=Canvas(); e=k3.c; mc=rgb('#7f9da0'); torso(e,400,1130,1.62,mc,1,.9,-.02)
    limb(e,[(262,1165),(236,1390),(250,1620)],[84,74,54],mc)
    wave_arm(e,538,1165,1.62,0.05,mc,up=u,amp=.1,ln=1.0)
    # shading: light comes from the right
    e.set_operator(cairo.OPERATOR_ATOP); g=cairo.LinearGradient(230,0,640,0)
    g.add_color_stop_rgba(0,.02,.05,.06,.85); g.add_color_stop_rgba(1,.02,.05,.06,.05); e.set_source(g); e.paint()
    vgrad(e,-MX,900,CW,1140,[(0,'#050b0d',0),(.75,'#050b0d',.9),(1,'#050b0d',1)]); vgrad(e,-MX,1130,CW,60,[(0,'#050b0d',.35),(1,'#050b0d',0)])
    e.set_operator(cairo.OPERATOR_OVER); face_me(e,402,1130,1.62,1); k3.done()
    c.set_source_surface(k3.s,-MX,-MY); c.paint_with_alpha(.80)
    if lt: rect(c,-MX,-MY,CW,CH,'#bfe0e6',.16*lt)
    # raindrops sliding on the glass
    for x,y,r,q in DROPS:
        yy_=60+(y+t*(14 if q<.75 else 230*q))%1680
        if q>.86: rect(c,x-r*.25,yy_-90,r*.5,90,'#9fc4c9',.10)
        c.arc(x,yy_,r*.62,0,7); fill(c,'#0a1417',.5); c.arc(x-r*.18,yy_-r*.2,r*.28,0,7); fill(c,'#d5eceb',.55)
    myframe(c)
    return k.done()

# ---- scene list: name, seconds, draw, camera(t/d), captions ----
C=Caption
SC=[
 ('1',4.7,lambda t,d:s_street(t,d),lambda p:dict(zoom=1.0+.20*p,cy=925),[C(['Every night at 3:07,','the man across the','street waves at me.'],-.6,y=300)]),
 ('2',3.4,lambda t,d:s_street(t,d,me=True),lambda p:dict(zoom=1.05+.03*p),[C(['I always wave back.'],.35,y=360,step=.36)]),
 ('3',4.8,lambda t,d:s_sign(t,d,["I'M NOT",'WAVING','AT YOU'],size=200,w=700,h=620),lambda p:dict(zoom=1.0+.03*p),[C(["Last night,","he didn't wave.","He held up a sign."],.25,y=250,size=86,step=.38)]),
 ('4',2.9,lambda t,d:s_sign(t+3,d,["I'M NOT",'WAVING','AT YOU'],size=200,w=700,h=620),lambda p:dict(zoom=1.30+.10*p,cy=1330,dy=-300),[]),
 ('5',4.8,s_room,lambda p:dict(zoom=1.02+.07*p,cx=700,cy=1000),[C(['I live alone.'],.5,y=370,size=100,step=.42)]),
 ('6',4.0,lambda t,d:s_sign(t,d,["DON'T",'TURN','AROUND'],rise=False,size=186,w=760,h=600,flick=1,shake=1),lambda p:dict(zoom=1.22+.12*p,cy=1330,dy=-300),[]),
 ('7',4.6,lambda t,d:s_glass(t,d,'up'),lambda p:dict(zoom=1.0+.05*p,cy=1000),[C(["So I looked at my","reflection instead."],.4,y=320,step=.34)]),
 ('8',4.0,lambda t,d:s_glass(t,d,'down'),lambda p:dict(zoom=1.05+.03*p,cy=1000),[C(['I put my hand down.'],.3,y=360,step=.34)]),
 ('9',5.0,lambda t,d:s_glass(t,d,'other'),lambda p:dict(zoom=1.08+.13*p**1.5,cx=600,cy=760,dx=-44*p),[C(['One hand','was still waving.'],.3,y=1330,size=100,step=.5)]),
]
starts=np.cumsum([0]+[round(s[1]*FPS) for s in SC])
def frame_at(i,f):
    n,d,dr,cam,caps=SC[i]; t=f/FPS; img=camera(dr(t,d),**cam(t/d)); img=bloom(img)
    dark=0
    if n=='1': pass
    elif n in '257': dark=1-smooth(0,.25,t)
    if n=='4': pass
    if n=='9' and t>d-.55: dark=1
    img=finish(img,starts[i]+f,dark=dark)
    if dark<1:
        for c in caps: img=c.draw(img,t)
    return img
if __name__=='__main__':
    if sys.argv[1]=='still':
        T=[]
        for a in sys.argv[3:]:
            i,t=a.split('@'); T.append(cv2.resize(frame_at(int(i)-1,int(float(t)*FPS)),(432,768),interpolation=cv2.INTER_AREA))
        r=[np.hstack(T[j:j+4]+[np.zeros_like(T[0])]*(4-len(T[j:j+4]))) for j in range(0,len(T),4)]; cv2.imwrite(sys.argv[2],np.vstack(r))
    else:
        for i in map(int,sys.argv[2:]): encode(f'scene{i}.mp4',(frame_at(i-1,f) for f in range(round(SC[i-1][1]*FPS)))); print('scene',i,flush=True)
