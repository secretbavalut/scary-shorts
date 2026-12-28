import sys; from horror import *
from scipy.ndimage import gaussian_filter
R0=np.random.default_rng(23)
NIGHT='#17132a'; BONE='#eee8f6'; RED='#e2382c'
def fbm(w,h,seed,sx,sy):
    r=np.random.default_rng(seed); a=np.zeros((h,w),np.float32)
    for k,g in ((1,1),(2.2,.5),(4.7,.25)): 
        n=gaussian_filter(r.normal(0,1,(h,w)).astype(np.float32),(sy/k,sx/k),mode='wrap'); a+=g*n/n.std()
    return np.clip(.5+a/a.std()*.2,0,1)
q=4; QW,QH=CW//q,CH//q
FOG=fbm(QW*2,QH,5,60,22)
def fogat(t,v=14): return np.roll(FOG,int(t*v),1)[:,:QW]
def maskof(draw,blur=10):
    """soft light mask, quarter size float 0..1"""
    b=np.zeros((QH,QW,4),np.uint8); s=cairo.ImageSurface.create_for_data(memoryview(b.reshape(-1)),cairo.FORMAT_ARGB32,QW,QH,QW*4); c=cairo.Context(s)
    c.scale(1/q,1/q); c.translate(MX,MY); draw(c); s.flush(); return cv2.GaussianBlur(b[:,:,3].astype(np.float32)/255,(0,0),blur)
def up(m): return cv2.resize(m,(CW,CH),interpolation=cv2.INTER_LINEAR)
def light(dark,lit,m):
    M=cv2.merge([up(np.clip(m,0,1))]*3); return (dark[:,:,:3]*(1-M)+lit[:,:,:3]*M).astype(np.uint8)
def addcol(img,m,col,k):
    r,g,b,_=rgb(col); M=up(np.clip(m,0,2))*255*k; return np.clip(img[:,:,:3]+cv2.merge([M*b,M*g,M*r]),0,255).astype(np.uint8)
def cone(c,x,y,a,L,w0,w1,al=1):
    dx,dy=math.cos(a),math.sin(a); nx,ny=-dy,dx
    g=cairo.LinearGradient(x,y,x+dx*L,y+dy*L); g.add_color_stop_rgba(0,1,1,1,al); g.add_color_stop_rgba(.5,1,1,1,al*.6); g.add_color_stop_rgba(1,1,1,1,al*.18)
    c.move_to(x+nx*w0,y+ny*w0); c.line_to(x+dx*L+nx*w1,y+dy*L+ny*w1); c.line_to(x+dx*L-nx*w1,y+dy*L-ny*w1); c.line_to(x-nx*w0,y-ny*w0); c.set_source(g); c.fill()

STARS=[(R0.uniform(-60,1140),R0.uniform(-100,1000),R0.uniform(.8,2.6),R0.uniform(0,6)) for _ in range(170)]
def waves(c,y0,y1,t,col,a,n=420,seed=3,x0=-60,x1=1140):
    r=np.random.default_rng(seed); c.set_line_cap(1)
    for i in range(n):
        z=r.uniform(0,1)**1.7; x=r.uniform(x0-100,x1+100); ph=r.uniform(0,6); y=y0+(y1-y0)*z
        k=.5+.5*math.sin(t*(1.2+z)+ph); L=lerp(14,170,z)*(.5+.6*k); yy=y+math.sin(t*1.3+ph)*lerp(1,9,z)
        c.set_line_width(lerp(1.3,7,z)*(.4+.6*k)); c.set_source_rgba(*rgb(col,a*(.25+.75*k)))
        c.move_to(x-L/2,yy); c.curve_to(x-L/5,yy-L*.05,x+L/5,yy-L*.05,x+L/2,yy); c.stroke()

# ---- 1: lighthouse on its cliff, light pointing inland ----
LX,LY=690,760
def tower(c,lit):
    a,b,s=('#6d6488','#c9c0dd','#8f1f1c') if lit else ('#1b1730','#4a4366','#5e1719')
    def sh(col0,col1,pts):
        g=cairo.LinearGradient(LX-90,0,LX+100,0); g.add_color_stop_rgba(0,*rgb(col1)); g.add_color_stop_rgba(.45,*rgb(col0)); g.add_color_stop_rgba(1,*rgb('#0b0915'))
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source(g); c.fill()
    X=lambda y,sd: LX+sd*lerp(52,92,(y-850)/600)
    sh(a,b,[(X(850,-1),850),(X(850,1),850),(X(1460,1),1460),(X(1460,-1),1460)])
    for y in (930,1130,1330): sh(s,'#c93a30' if lit else '#7d2322',[(X(y,-1),y),(X(y,1),y),(X(y+100,1),y+100),(X(y+100,-1),y+100)])
    for y in (1075,1275): c.rectangle(LX-14,y,24,40); fill(c,'#07060f')
    sh(a,b,[(LX-84,826),(LX+84,826),(LX+66,856),(LX-66,856)])           # gallery
    c.set_line_width(4); c.set_source_rgba(*rgb('#0b0915')); 
    for i in range(-4,5): c.move_to(LX+i*20,826); c.line_to(LX+i*20,786); c.stroke()
    c.move_to(LX-84,786); c.line_to(LX+84,786); c.stroke()
    rect(c,LX-46,700,92,126,'#d8d0ea'); rect(c,LX-46,700,92,126,'#fffdf5',.6)
    for i in (-46,-16,14,44): rect(c,LX+i-2,700,5,126,'#0b0915')
    c.move_to(LX-62,702); c.curve_to(LX-50,650,LX-20,632,LX,624); c.curve_to(LX+20,632,LX+50,650,LX+62,702); c.close_path(); fill(c,'#5e1719'); rect(c,LX-3,590,6,40,'#0b0915')
def land(lit):
    k=Canvas(); c=k.c
    if lit: vgrad(c,-MX,-MY,CW,CH,[(0,'#4a4270',1),(.6,'#6a6090',1),(1,'#554c78',1)])
    else: vgrad(c,-MX,-MY,CW,CH,[(0,'#0c0a18',1),(.55,'#241d3e',1),(.68,'#2d2548',1),(1,'#100d1d',1)])
    # far hills on the land side
    c.move_to(-60,1130); c.curve_to(120,1040,260,1090,380,1180); c.line_to(420,1500); c.line_to(-60,1500); fill(c,'#8d83ad' if lit else '#19152b')
    for x,y,w in ((20,1120,46),(92,1108,38),(150,1122,54),(232,1142,40),(290,1162,46)):
        cc='#d9d1ea' if lit else '#0d0b18'; rect(c,x,y-34,w,60,cc); c.move_to(x-7,y-32); c.line_to(x+w/2,y-66); c.line_to(x+w+7,y-32); fill(c,'#7a2a2a' if lit else '#0a0813')
        rect(c,x+w*.3,y-18,9,14,'#0d0b18')
    # sea
    vgrad(c,-60,1420,CW,700,[(0,'#1a1630',1),(1,'#07060e',1)])
    # cliff
    c.move_to(-60,1230); c.curve_to(150,1190,300,1290,420,1380); c.curve_to(520,1440,620,1440,800,1448); c.curve_to(860,1470,850,1560,890,1620); c.curve_to(900,1690,950,1720,960,1790)
    c.curve_to(700,1830,300,1800,-60,1850); c.close_path(); c.save(); c.clip_preserve(); fill(c,'#7b7199' if lit else '#110e1e')
    r=np.random.default_rng(4)
    for _ in range(150):
        x,y=r.uniform(-60,960),r.uniform(1240,1820); L=r.uniform(40,170); c.move_to(x,y); c.line_to(x+r.uniform(-10,34),y+L); c.set_line_width(r.uniform(2,9)); c.set_source_rgba(*rgb('#3a3358' if r.uniform()>.5 else '#05040a',.55)); c.stroke()
    c.restore(); tower(c,lit); return k.done()
L_D,L_L=land(False),land(True)
def s_wide(t,d):
    k=Canvas(L_D); c=k.c
    for x,y,r,p in STARS: c.arc(x,y*.85,r,0,7); fill(c,BONE,.35+.3*math.sin(t*2+p)) if not(560<x<820 and y>600) else c.new_path()
    waves(c,1650,1990,t,'#8d84b4',.35,260)
    c.set_line_cap(1)
    for i in range(9):   # foam at the foot of the cliff
        x=60+i*112; glow(c,x,1812+8*math.sin(t*1.7+i),80,BONE,.16+.10*math.sin(t*1.7+i),.3)
    img=k.done(); a=math.pi-.20+.012*math.sin(t*.8)-.14+.0
    a=math.pi+.02-.42+.0; a=math.pi-.42+.01*math.sin(t)
    m=maskof(lambda c:cone(c,LX-30,LY,a,1300,20,300),7); f=.55+.8*fogat(t)
    img=light(img,L_L,m*.85); img=addcol(img,m*f,BONE,.42)
    b=maskof(lambda c:(c.arc(LX,LY,70,0,7),c.set_source_rgba(1,1,1,1),c.fill()),16); return addcol(img,b,'#fff6ea',1.0+.08*math.sin(t*9))

# ---- 2: the chained lamp ----
def lens(c,cx,cy,s,turn=0,on=1):
    c.save(); c.translate(cx,cy); c.scale(s,s)
    g=cairo.LinearGradient(-300,0,300,0)
    for o,co in ((0,'#2a2444'),(.3,'#8d84b4'),(.5,'#fdf8ff'),(.7,'#8d84b4'),(1,'#2a2444')): g.add_color_stop_rgba(o,*rgb(co))
    c.move_to(0,-430); c.curve_to(260,-400,320,-180,320,0); c.curve_to(320,180,260,400,0,430); c.curve_to(-260,400,-320,180,-320,0); c.curve_to(-320,-180,-260,-400,0,-430); c.save(); c.clip_preserve(); c.set_source(g); c.fill()
    for j in range(-10,11):      # prism rings
        y=j*41; c.save(); c.translate(0,y); c.scale(1,.16); c.arc(0,0,330,0,math.pi); c.restore(); c.set_line_width(7); c.set_source_rgba(*rgb('#1a1630',.75)); c.stroke()
        c.save(); c.translate(0,y+7); c.scale(1,.16); c.arc(0,0,330,0,math.pi); c.restore(); c.set_line_width(3); c.set_source_rgba(1,1,1,.6); c.stroke()
    for i in range(8):           # brass uprights turning with the lens
        a=turn+i*math.pi/4; z=math.cos(a)
        if z>-.05: x=math.sin(a)*318; c.move_to(x*.1,-430); c.curve_to(x*.85,-380,x,-180,x,0); c.curve_to(x,180,x*.85,380,x*.1,430); c.set_line_width(6+13*z); c.set_source_rgba(*rgb('#3b2030')); c.stroke()
    bx=math.sin(turn)*250
    if math.cos(turn)>-.2:
        for r in (150,112,76): c.save(); c.translate(bx,0); c.scale(max(.12,math.cos(turn)),1); c.arc(0,0,r,0,7); c.restore(); c.set_line_width(9); c.set_source_rgba(*rgb('#2a2444',.8)); c.stroke()
        glow(c,bx,0,260,'#ffffff',on)
    c.restore(); c.restore()
def lamproom(c):
    vgrad(c,-MX,-MY,CW,CH,[(0,'#0a0814',1),(.5,'#1d1834',1),(1,'#0a0814',1)])
    for x in (-20,250,820,1090): rect(c,x-10,-MY,22,1660,'#05040b'); rect(c,x+12,-MY,3,1660,'#5b5280',.6)
    for y in (170,1430): rect(c,-MX,y,CW,20,'#05040b'); rect(c,-MX,y+20,CW,3,'#5b5280',.6)
    # iron floor + pedestal
    vgrad(c,-MX,1560,CW,600,[(0,'#2b2446',1),(.4,'#110e1e',1),(1,'#07060e',1)])
    c.move_to(330,1330); c.line_to(750,1330); c.line_to(820,1700); c.line_to(260,1700); fill(c,'#0b0915'); rect(c,300,1310,480,34,'#4a2230'); rect(c,300,1310,480,5,'#bb6666',.5)
    for i in range(9): c.arc(330+i*52,1328,6,0,7); fill(c,'#120c16')
def chain(c,pts,s=1,a=1):
    for i in range(len(pts)-1):
        (x0,y0),(x1,y1)=pts[i],pts[i+1]; n=max(1,int(math.hypot(x1-x0,y1-y0)/(34*s))); an=math.atan2(y1-y0,x1-x0)
        for j in range(n):
            c.save(); c.translate(x0+(x1-x0)*(j+.5)/n,y0+(y1-y0)*(j+.5)/n); c.rotate(an); c.scale(s,s*(1 if j%2 else .45)); c.arc(0,0,23,0,7); c.restore()
            c.set_line_width(12*s); c.set_source_rgba(*rgb('#0a0710',a)); c.stroke_preserve(); c.set_line_width(5*s); c.set_source_rgba(*rgb('#8a5a56',a)); c.stroke()
def tag(c,x,y,s,rot):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rect(c,-170,0,348,210,'#05040a',.5); rect(c,-176,-8,346,210,'#7d1a18'); rect(c,-164,4,322,186,'#a5231e')
    text(c,'NEVER',0,88,92,'HorrorHand',BONE); text(c,'THE SEA',0,168,84,'HorrorHand',BONE); c.new_path(); c.arc(0,-2,9,0,7); fill(c,'#05040a'); c.restore()
def s_lens(t,d):
    k=Canvas(); c=k.c; lamproom(c); glow(c,540,860,900,'#cfc4f0',.45); lens(c,540,860,1,.12*math.sin(t*.5)-.1,.95)
    sw=6*math.sin(t*1.6); chain(c,[(150,1420),(330,1190),(540,1120+sw),(760,1190),(930,1420)],1.25); chain(c,[(250,560),(420,1010),(560,1130+sw)],1.0)
    tag(c,540,1150+sw,1.12,.05*math.sin(t*1.6)); return k.done()

# ---- 3/4: the radio ----
def radio_base():
    k=Canvas(); c=k.c; vgrad(c,-MX,-MY,CW,CH,[(0,'#0b0916',1),(.55,'#1c1731',1),(1,'#090712',1)])
    # window with rain-dark sea
    rect(c,130,470,820,380,'#05040b'); vgrad(c,150,490,780,340,[(0,'#2b2446',1),(.6,'#3b3360',1),(.62,'#171329',1),(1,'#0b0916',1)]); rect(c,532,490,14,340,'#05040b')
    rect(c,100,842,880,26,'#2f284c')
    vgrad(c,-MX,1480,CW,600,[(0,'#3a2a3c',1),(.12,'#1c1424',1),(1,'#07050c',1)])
    # set
    c.move_to(150,1010); c.curve_to(150,980,165,968,195,968); c.line_to(885,968); c.curve_to(915,968,930,980,930,1010); c.line_to(930,1500); c.line_to(150,1500); c.close_path(); 
    g=cairo.LinearGradient(0,968,0,1500); [g.add_color_stop_rgba(o,*rgb(q)) for o,q in ((0,'#5b5280'),(.05,'#332c50'),(1,'#15112a'))]; c.set_source(g); c.fill()
    for y in range(1040,1440,26): 
        for x in range(200,520,26): c.arc(x,y,8,0,7); fill(c,'#05040a')
    rect(c,570,1030,310,180,'#05040a'); vgrad(c,580,1040,290,160,[(0,'#f2e4d8',1),(1,'#c79a92',1)])
    for i in range(11):
        a=math.radians(-50+i*10); c.move_to(725+math.sin(a)*140,1210-math.cos(a)*140); c.line_to(725+math.sin(a)*(122 if i%5 else 108),1210-math.cos(a)*(122 if i%5 else 108)); c.set_line_width(5); c.set_source_rgba(*rgb('#2a1420')); c.stroke()
    for x in (640,800): c.arc(x,1330,58,0,7); fill(c,'#05040a'); c.arc(x-3,1326,50,0,7); fill(c,'#463d68'); c.move_to(x,1326); c.line_to(x+22,1290); c.set_line_width(8); c.set_source_rgba(*rgb(BONE)); c.stroke()
    return k.done()
RAD=radio_base()
def talk(t,a,b): return (0 if not a<t<b else .45+.55*abs(math.sin(t*11)*math.sin(t*4.3+1)))
def s_radio(t,d,sp=None):
    k=Canvas(RAD); c=k.c; v=talk(t,*sp) if sp else .12+.1*math.sin(t*7)*(t>.5)
    a=math.radians(lerp(-46,40,v)); c.save(); c.rectangle(580,1040,290,160); c.clip(); c.move_to(725,1210); c.line_to(725+math.sin(a)*150,1210-math.cos(a)*150); c.set_line_width(6); c.set_source_rgba(*rgb(RED)); c.stroke(); c.restore()
    on=(.35+.65*v) if sp else float((t*1.6)%1<.55)
    c.arc(720,1440,17,0,7); fill(c,'#3a0b0c'); c.arc(720,1440,14,0,7); fill(c,'#ff5a48',on); glow(c,720,1440,420,RED,.75*on); glow(c,540,1300,900,RED,.22*on)
    rect(c,150,1500,780,6,RED,.35*on)
    if sp:   # grille breathes red with the words
        for y in range(1040,1440,26):
            for x in range(200,520,26):
                e=v*math.exp(-((x-355)**2+(y-1235)**2)/(9000+30000*v)); c.arc(x,y,7,0,7); fill(c,'#ff5a48',.9*e)
    j=0 if not sp else v*5
    # coiled microphone lead
    c.move_to(930,1420)
    for i in range(80): c.line_to(930+i*2+22*math.sin(i*.9),1420+i*7+math.sin(t*2)*i*.04)
    c.set_line_width(9); c.set_source_rgba(*rgb('#05040a')); c.stroke()
    return k.done()

# ---- 5: turning the lamp ----
def s_turn(t,d):
    k=Canvas(); c=k.c; lamproom(c); u=smooth(.5,2.9,t); tr=-1.5+2.1*u
    glow(c,540,820,900,'#cfc4f0',.25+.35*u); lens(c,560,860,1,tr,.95)
    # broken chain drops
    f=min(1,max(0,t-.35)*1.6)**2; chain(c,[(690,1130+f*520),(800,1230+f*430),(950,1420+f*220)],1.2); chain(c,[(130,1420+f*200),(260,1330+f*330),(330,1290+f*390)],1.2)
    # keeper leaning into it
    ink=rgb('#04030a'); p=20*math.sin(t*2.6)*(1-u*.5); X=lerp(190,250,u)
    torso(c,X,1130+p*.3,1.75,ink,1,.8,.22)
    limb(c,[(X+90,1190),(X+215,1215),(X+300,1080+p)],[92,78,52],ink); limb(c,[(X-20,1180),(X+170,1300),(X+310,1235+p)],[96,80,54],ink)
    for y in (1066,1222): hand(c,X+312,y+p,1.5,.5,ink,.5,.8)
    # cap
    c.save(); c.translate(X+16,990+p*.3); c.rotate(.2); c.move_to(-92,-22); c.curve_to(-100,-120,90,-130,92,-28); c.line_to(150,-6); c.line_to(80,-2); c.close_path(); c.set_source_rgba(*ink); c.fill(); c.restore()
    img=k.done(); m=maskof(lambda c:cone(c,560+250*math.sin(tr),860,math.pi/2-tr*1.2,1500,90,520),12)*(.25+.75*smooth(-1.2,.0,tr)); return addcol(img,m*(.5+fogat(t)),BONE,.42)

# ---- 6/7/8/9: the sea ----
HZ=880
def sea(lit):
    k=Canvas(); c=k.c
    if lit: vgrad(c,-MX,-MY,CW,HZ+MY,[(0,'#100d1e',1),(.6,'#241e3d',1),(1,'#5b5280',1)]); vgrad(c,-MX,HZ,CW,1300,[(0,'#a79dc4',1),(.25,'#6c628f',1),(1,'#3a3258',1)])
    else: vgrad(c,-MX,-MY,CW,HZ+MY,[(0,'#07060e',1),(1,'#1b1630',1)]); vgrad(c,-MX,HZ,CW,1300,[(0,'#120f22',1),(1,'#06050c',1)])
    return k.done()
S_D,S_L=sea(False),sea(True)
def person(c,x,y,h,shade,t=0,ph=0,refl=.35,lit=1.0,step=0):
    """standing figure, feet at y. shade 0..1 brightness"""
    s=h/1000; top=(.80*shade,.76*shade,.88*shade); bot=(.16*shade,.14*shade,.22*shade)
    g=cairo.LinearGradient(0,y-h,0,y); g.add_color_stop_rgba(0,*top,1); g.add_color_stop_rgba(.35,.55*shade,.51*shade,.66*shade,1); g.add_color_stop_rgba(1,*bot,1)
    if refl:
        c.save(); c.translate(x,y); c.scale(1,-.5); gg=cairo.LinearGradient(0,-h,0,0); gg.add_color_stop_rgba(0,0,0,.02,0); gg.add_color_stop_rgba(1,.02,.02,.05,refl); c.move_to(-.08*h,0); c.line_to(.08*h,0); c.curve_to(.13*h,-.4*h,.10*h,-.7*h,.03*h,-.95*h); c.line_to(-.03*h,-.95*h); c.curve_to(-.10*h,-.7*h,-.13*h,-.4*h,-.08*h,0); c.set_source(gg); c.fill(); c.restore()
    c.save(); c.translate(x,y); c.rotate(.015*math.sin(t*.9+ph)); c.scale(s,s); 
    pat=cairo.LinearGradient(0,-1000,0,0); pat.add_color_stop_rgba(0,*top,1); pat.add_color_stop_rgba(.13,*top,1); pat.add_color_stop_rgba(.19,.40*shade,.36*shade,.50*shade,1); pat.add_color_stop_rgba(.5,.30*shade,.27*shade,.40*shade,1); pat.add_color_stop_rgba(1,*bot,1); c.set_source(pat)
    st=step*28*math.sin(t*3.4+ph)
    # legs
    c.move_to(-88,-470); c.line_to(-72,-st if st>0 else 0); c.line_to(-22,-st if st>0 else 0); c.line_to(0,-430); c.line_to(22,st if st<0 else 0); c.line_to(72,st if st<0 else 0); c.line_to(88,-470); c.close_path(); c.fill()
    # soaked clothes
    c.move_to(-34,-850); c.curve_to(-60,-815,-120,-815,-132,-770); c.curve_to(-150,-640,-150,-520,-142,-390); c.line_to(-112,-385); c.curve_to(-116,-520,-110,-620,-98,-690); c.curve_to(-92,-560,-108,-420,-118,-330)
    c.curve_to(-40,-300,40,-300,118,-330); c.curve_to(108,-420,92,-560,98,-690); c.curve_to(110,-620,116,-520,112,-385); c.line_to(142,-390); c.curve_to(150,-520,150,-640,132,-770); c.curve_to(120,-815,60,-815,34,-850); c.close_path(); c.fill()
    c.rectangle(-26,-880,52,60); c.fill()
    c.save(); c.translate(0,-930); c.scale(1,1.28); c.arc(0,0,55,0,7); c.restore(); c.fill()
    if h>70:
        c.set_source_rgba(.03,.02,.06,.92)
        c.save(); c.translate(0,-930); c.move_to(-58,30); c.curve_to(-72,-40,-50,-80,0,-80); c.curve_to(50,-80,72,-40,58,34); c.curve_to(48,-10,40,-36,8,-44); c.curve_to(-30,-40,-46,-10,-58,30); c.fill()
        for sx in (-1,1): c.save(); c.translate(sx*21,-2); c.scale(1,1.3); c.arc(0,0,12.5,0,7); c.restore(); c.fill()
        c.save(); c.translate(0,38); c.scale(1,1.3); c.arc(0,0,8,0,7); c.restore(); c.fill(); c.restore()
    c.restore()
PP=[]
_r=np.random.default_rng(9)
for z in np.linspace(0,1,17):
    y=HZ+16+z**2.1*620; h=lerp(30,430,z**1.9); n=int(1150/(h*.55+13))
    for i in range(n): PP.append((y+_r.uniform(-3,3)*(1+z*5),-40+(i+.5+_r.uniform(-.3,.3)+(.5 if int(z*16)%2 else 0))*1160/n,h*_r.uniform(.9,1.08),z,_r.uniform(0,6)))
PP.sort()
def rocks(c):
    c.move_to(-60,2040); c.line_to(-60,1690); c.curve_to(60,1640,140,1700,240,1730); c.curve_to(380,1690,470,1790,620,1770); c.curve_to(760,1700,880,1720,1140,1640); c.line_to(1140,2040); fill(c,'#040309')
def s_sea(t,d,mode):
    k=Canvas(S_D); c=k.c; waves(c,HZ+8,2000,t,'#6c628f',.28); D_=k.done()
    k=Canvas(S_L); c=k.c; waves(c,HZ+8,2000,t,'#f6f1ff',.75); waves(c,HZ+8,2000,t+2,'#1a1630',.6,300,8)
    if mode!='empty':
        adv=smooth(0,d,t)*.05 if mode=='walk' else 0
        for y,x,h,z,p in PP:
            person(c,540+(x-540)*(1+adv*2*z),y+adv*500*z,h*(1+adv*3*z),lerp(.72,1.0,z),t,p)
    L_=k.done()
    if mode=='empty': sw=smooth(.0,1.5,t); a=lerp(math.pi*.92,math.pi/2+.0,sw)+.05*math.sin(t*1.1)*smooth(1.5,2.5,t); w=330
    else: a=math.pi/2; w=lerp(330,900,smooth(0,1.6,t)) if mode=='crowd' else 900
    # pool of light lying on the water, plus the beam above
    ox=540+math.cos(a)*1500
    def dr(c):
        c.save(); c.translate(ox,HZ+330); c.scale(1,.95 if mode=='empty' else 1.0); g=cairo.RadialGradient(0,0,0,0,0,w*1.35); g.add_color_stop_rgba(0,1,1,1,1); g.add_color_stop_rgba(.6,1,1,1,.85); g.add_color_stop_rgba(1,1,1,1,0); c.arc(0,0,w*1.35,0,7); c.set_source(g); c.fill(); c.restore()
    m=maskof(dr,10); fl=1-.10*(math.sin(t*29)>.95)
    img=light(D_,L_,m*fl)
    b=maskof(lambda c:(c.move_to(540-40,-120),c.line_to(ox-w,HZ+380),c.line_to(ox+w,HZ+380),c.line_to(540+40,-120),c.set_source_rgba(1,1,1,.8),c.fill()),16); yq=np.linspace(-MY,CH-MY,QH)[:,None]; b=b*np.clip((HZ+330-yq)/500,0,1)
    return addcol(img,b*(.3+fogat(t,22)),BONE,.20 if mode=='empty' else .13)
def s_seafull(t,d,mode):
    img=s_sea(t,d,mode); k=Canvas(np.dstack([img,np.full(img.shape[:2],255,np.uint8)])); rocks(k.c); return k.done()
def s_window(t,d):
    img=s_sea(t+3,d,'full'); s=cv2.warpAffine(img,cv2.getRotationMatrix2D((CW/2,CH/2),0,.86),(CW,CH),borderMode=cv2.BORDER_REPLICATE)
    k=Canvas(np.dstack([s,np.full(s.shape[:2],255,np.uint8)])); c=k.c
    for x in (-60,236,820,1110): rect(c,x,-MY,26,CH,'#04030a')
    for y in (150,1420): rect(c,-MX,y,CW,30,'#04030a')
    rect(c,-MX,1450,CW,600,'#07050d')
    ink=rgb('#030208'); torso(c,420,1170,1.95,ink,1,.8,.03*math.sin(t))
    c.save(); c.translate(420,1010); c.rotate(.03*math.sin(t)); c.move_to(-106,-30); c.curve_to(-112,-150,112,-150,106,-30); c.line_to(100,-8); c.line_to(-100,-8); c.close_path(); c.set_source_rgba(*ink); c.fill(); c.restore()
    v=talk(t,1.35,2.3)
    # hand holding the microphone, lamp lit
    limb(c,[(590,1230),(760,1400),(800,1290)],[110,92,62],ink); c.save(); c.translate(806,1230); c.rotate(.15); c.rectangle(-46,-86,92,150); c.set_source_rgba(*rgb('#15112a')); c.fill()
    for i in range(5): rect(c,-32,-64+i*18,64,7,'#4a4168')
    c.arc(0,46,11,0,7); fill(c,'#ff5a48',.3+.7*v); glow(c,0,46,300,RED,.25+.7*v); c.restore()
    c.set_line_cap(1); c.set_line_width(30); c.set_source_rgba(*ink)
    for i in range(4): c.move_to(858,1236+i*31); c.line_to(796,1244+i*31); c.stroke()
    return k.done()

def drowned(c,x,y,s,sh,t,ph,mouth=0,gaze=1):
    """close figure, y = shoulder line"""
    k=Canvas(); e=k.c; col=(.60*sh,.57*sh,.70*sh,1); torso(e,x,y,s,col,.86,1.15,.05*math.sin(t*.8+ph)); 
    e.set_operator(cairo.OPERATOR_ATOP); g=cairo.LinearGradient(0,y-200*s,0,y+520*s); g.add_color_stop_rgba(0,1,1,1,.10); g.add_color_stop_rgba(.30,.05,.04,.10,.10); g.add_color_stop_rgba(.42,.05,.04,.10,.62); g.add_color_stop_rgba(1,.02,.02,.05,.95); e.set_source(g); e.paint()
    r=np.random.default_rng(int(ph*100))
    # soaked dark coat, collar open
    def coat(): e.move_to(x-42*s,y-30*s); e.line_to(x-6*s,y+62*s); e.line_to(x+2*s,y+520*s); e.line_to(x-160*s,y+520*s); e.line_to(x-160*s,y-30*s); e.close_path(); e.move_to(x+42*s,y-30*s); e.line_to(x-6*s,y+62*s); e.line_to(x-2*s,y+520*s); e.line_to(x+160*s,y+520*s); e.line_to(x+160*s,y-30*s); e.close_path()
    coat(); g=cairo.LinearGradient(0,y-30*s,0,y+420*s); g.add_color_stop_rgba(0,.20*sh,.17*sh,.30*sh,1); g.add_color_stop_rgba(.3,.12*sh,.10*sh,.19*sh,1); g.add_color_stop_rgba(1,.02,.02,.05,1); e.set_source(g); e.fill()
    e.set_line_cap(1)
    for i in range(18):
        a=r.uniform(-88,88); y0=y+r.uniform(25,110)*s; e.move_to(x+a*s*.85,y0); e.curve_to(x+a*s,y0+60*s,x+a*s*.92,y0+140*s,x+(a+r.uniform(-12,12))*s,y0+r.uniform(150,300)*s); e.set_line_width(r.uniform(1,4)*s); w_=r.uniform()>.5; e.set_source_rgba(*((.62,.58,.75,.16) if w_ else (.01,.01,.03,.5))); e.stroke()
    for sx in (-1,1): e.move_to(x+sx*44*s,y-36*s); e.line_to(x-6*s,y+62*s); e.line_to(x+sx*46*s,y+42*s); e.line_to(x+sx*62*s,y-14*s); e.close_path(); e.set_source_rgba(.24*sh,.21*sh,.35*sh,1); e.fill()
    for sx,yy0 in ((-90,16),(90,16)): e.move_to(x+sx*s*.55,y-6*s); e.curve_to(x+sx*s*.85,y+4*s,x+sx*s*1.0,y+20*s,x+sx*s*.98,y+70*s); e.set_line_width(3*s); e.set_source_rgba(.75,.7,.9,.35); e.stroke()
    hx,hy=x,y-(52*1.15+48)*s
    glow(e,hx-60*s,hy+10*s,60*s,'#0a0816',.75); glow(e,hx+62*s,hy+10*s,60*s,'#0a0816',.75); glow(e,hx,hy+80*s,75*s,'#0a0816',.8,.5)
    for sx in (-1,1): 
        glow(e,hx+sx*21*s,hy-4*s,34*s,'#020107',1,1.25); glow(e,hx+sx*21*s,hy-3*s,24*s,'#020107',1,1.25); e.save(); e.translate(hx+sx*21*s,hy-2*s); e.scale(1,1.2); e.arc(0,0,11.5*s,0,7); e.restore(); e.set_source_rgba(.01,.01,.03,.9); e.fill()
        glow(e,hx+sx*30*s,hy+28*s,16*s,'#1a1630',.5,1.5)
    e.move_to(hx-3*s,hy+4*s); e.curve_to(hx-8*s,hy+16*s,hx-7*s,hy+20*s,hx+3*s,hy+21*s); e.set_line_width(2.4*s); e.set_source_rgba(.05,.04,.1,.55); e.stroke()
    e.save(); e.translate(hx,hy+38*s); e.scale(1,.45+1.5*mouth); e.arc(0,0,10*s,0,7); e.restore(); e.set_source_rgba(.02,.01,.04,.95); e.fill(); glow(e,hx,hy+38*s,24*s,'#0a0816',.55,.8+mouth)
    e.set_operator(cairo.OPERATOR_OVER); hc=(.045,.035,.08,1)
    e.move_to(hx-50*s,hy+10*s); e.curve_to(hx-66*s,hy-50*s,hx-40*s,hy-78*s,hx,hy-76*s); e.curve_to(hx+42*s,hy-78*s,hx+66*s,hy-48*s,hx+50*s,hy+12*s); e.curve_to(hx+46*s,hy-18*s,hx+30*s,hy-44*s,hx+4*s,hy-48*s); e.curve_to(hx-28*s,hy-44*s,hx-44*s,hy-18*s,hx-50*s,hy+10*s); e.set_source_rgba(*hc); e.fill()
    for i in range(15):
        a=r.uniform(-1,1); X0=hx+a*46*s; L=r.uniform(20,40)*s if abs(a)<.55 else r.uniform(70,150)*s; q0=r.uniform(-6,6)*s
        limb(e,[(X0*.6+hx*.4,hy-66*s),(X0,hy-40*s),(X0+a*8*s+q0*.3,hy-40*s+L*.6),(X0+a*4*s+q0,hy-40*s+L)],[9*s,7*s,5*s,1.5*s],hc)
    for sx in (-1,1): e.arc(hx+sx*21*s,hy-3*s,2.5*s,0,7); e.set_source_rgba(1,.98,.95,gaze); e.fill(); glow(e,hx+sx*21*s,hy-3*s,7*s,'#ffffff',.18*gaze)
    k.done(); c.set_source_surface(k.s,-MX,-MY); c.paint()
def s_close(t,d):
    img=s_sea(t+3,d,'full'); img=cv2.GaussianBlur(img,(0,0),5); k=Canvas(np.dstack([img,np.full(img.shape[:2],255,np.uint8)])); c=k.c
    a=t/d; v=talk(t,.35,2.3); bob=lambda p:10*math.sin(t*3.2+p)
    for x,y,s,sh,p in ((110,1010,.95,.62,.4),(960,990,.95,.62,1.9),(350,1000,.85,.55,2.7),(735,985,.88,.55,3.3)): drowned(c,540+(x-540)*(1+.10*a),y+60*a+bob(p)*.6,s*(1+.12*a),sh,t,p,.5*v)
    for x,y,s,sh,p in ((170,1340,1.65,.86,.9),(930,1300,1.6,.86,2.2)): drowned(c,540+(x-540)*(1+.14*a),y+90*a+bob(p),s*(1+.14*a),sh,t,p,.7*v)
    drowned(c,545,1240+110*a+bob(4)*.8,2.35*(1+.22*a),1.12,t,4.1,v)
    for i in range(14):   # drips
        x=(i*83+40)%1080; y=(i*317+t*900)%1500+400; c.move_to(x,y); c.line_to(x,y+26); c.set_line_width(3); c.set_source_rgba(1,1,1,.25); c.stroke()
    vgrad(c,-MX,1500,CW,600,[(0,'#05040a',0),(1,'#05040a',.9)]); return k.done()

C=Caption
SC=[
 ('1',5.4,s_wide,lambda p:dict(zoom=1.0+.10*p,cx=600,cy=900),[C(['This lighthouse','has one rule.'],-.5,y=270,size=98,step=.26,),C(['The light must never','touch the sea.'],2.2,y=270,size=94,step=.30)]),
 ('2',4.1,s_lens,lambda p:dict(zoom=1.02+.06*p,cy=700),[C(['It points at the land.','It always has.'],.3,y=245,size=84,step=.36)]),
 ('3',3.4,lambda t,d:s_radio(t,d),lambda p:dict(zoom=1.0+.05*p,cy=1200),[C(['Last night, the radio','woke me up.'],.4,y=290,size=88,step=.30)]),
 ('4',5.5,lambda t,d:s_radio(t,d,(.6,4.6)),lambda p:dict(zoom=1.16+.16*p,cx=560,cy=1300),[C(['"We cannot see','the shore.'],.6,y=330,size=92,step=.30,col='#ff8d7c'),C(['Please, turn','your light."'],2.7,y=560,size=92,step=.36,col='#ff8d7c')]),
 ('5',4.0,s_turn,lambda p:dict(zoom=1.03+.05*p),[C(['So I broke the rule.'],.5,y=330,size=96,step=.30)]),
 ('6',3.9,lambda t,d:s_seafull(t,d,'empty'),lambda p:dict(zoom=1.0+.05*p),[C(['There was no ship.'],.7,y=420,size=100,step=.32)]),
 ('7',6.1,lambda t,d:s_seafull(t,d,'crowd'),lambda p:dict(zoom=1.0+.42*p**1.6,cy=1130),[C(['Only people, standing','on the water.'],.7,y=330,size=88,step=.32),C(['Hundreds of them.'],3.5,y=560,size=88,step=.4)]),
 ('8',4.3,s_window,lambda p:dict(zoom=1.02+.05*p,cx=600,cy=1100),[C(['And the radio said,','"Thank you."'],.6,y=330,size=92,step=.32)]),
 ('9',4.8,s_close,lambda p:dict(zoom=1.0+.10*p,cy=1000),[C(['"Now we know','where to walk."'],.7,y=330,size=108,step=.36,col='#ff8d7c')]),
]
starts=np.cumsum([0]+[round(s[1]*FPS) for s in SC])
def frame_at(i,f):
    n,d,dr,cam,caps=SC[i]; t=f/FPS; img=camera(dr(t,d),**cam(t/d)); img=bloom(img,.4)
    dark=1-smooth(0,.25,t) if n in '2358' else 0
    if n=='6': dark=max(dark,1-smooth(0,.3,t))
    if n=='9' and t>d-.5: dark=1
    img=finish(img,starts[i]+f,dark=dark)
    if dark<1:
        for c in caps: img=c.draw(img,t,1.85 if n=='1' and c is caps[0] else 1e9)
    return img
if __name__=='__main__':
    if sys.argv[1]=='still':
        T=[]
        for a in sys.argv[3:]:
            i,t=a.split('@'); T.append(cv2.resize(frame_at(int(i)-1,int(float(t)*FPS)),(432,768),interpolation=cv2.INTER_AREA))
        r=[np.hstack(T[j:j+4]+[np.zeros_like(T[0])]*(4-len(T[j:j+4]))) for j in range(0,len(T),4)]; cv2.imwrite(sys.argv[2],np.vstack(r))
    else:
        for i in map(int,sys.argv[2:]): encode(f'scene{i}.mp4',(frame_at(i-1,f) for f in range(round(SC[i-1][1]*FPS)))); print('scene',i,flush=True)
