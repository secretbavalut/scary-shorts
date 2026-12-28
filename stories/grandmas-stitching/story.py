import sys; from horror import *
R0=np.random.default_rng(31)
CREAM='#eadcc0'; CRIM='#a02236'; GRN='#17382a'
# ================= the embroidery: a grid of cross stitches =================
GW,GH,CS=84,100,24
PAL=['#000000','#8f1d2f','#1f5a3c','#e0b48f','#5a3420','#c9962e','#2c4a78','#b9b4ac','#0e0c0e','#f4efe2','#c43a4a','#7a5a86','#24211f','#d98a3a','#4f7f63','#b07a5a']
_,RED_,GR_,SK,BR,GO,BL,GY,BK,WH,PK,PU,CH_,OR,LG,SK2=range(16)
G=np.zeros((GH,GW),np.uint8); ORD=np.zeros((GH,GW),np.float32); LAY=np.zeros((GH,GW),np.uint8)
def st(x,y,k,lay=0):
    x,y=int(round(x)),int(round(y))
    if 0<=x<GW and 0<=y<GH: G[y,x]=k; LAY[y,x]=lay
def box(x,y,w,h,k,lay=0): [st(x+i,y+j,k,lay) for j in range(h) for i in range(w)]
F={'O':'01110 10001 10001 10001 10001 10001 01110','U':'10001 10001 10001 10001 10001 10001 01110','R':'11110 10001 10001 11110 10100 10010 10001','F':'11111 10000 10000 11110 10000 10000 10000','A':'01110 10001 10001 11111 10001 10001 10001','M':'10001 11011 10101 10101 10001 10001 10001','I':'111 010 010 010 010 010 111','L':'10000 10000 10000 10000 10000 10000 11111','Y':'10001 10001 01010 00100 00100 00100 00100'}
def word(s,x,y,k):
    for ch in s:
        if ch==' ': x+=4; continue
        g=F[ch].split(' ')
        for j,row in enumerate(g): [st(x+i,y+j,k) for i,b in enumerate(row) if b=='1']
        x+=len(g[0])+1
def fig(cx,feet,h,skin,hair,top,bot,style,skirt=False,shoe=CH_):
    y=feet-h; L=cx-4
    box(L+1,y,6,1,hair); box(L,y+1,8,2,hair); box(L,y+3,8,5,skin); box(L+1,y+8,6,1,skin); box(L+3,y+9,2,1,skin)
    st(L,y+3,hair); st(L+7,y+3,hair)
    if style=='long': box(L-1,y+2,1,10,hair); box(L+8,y+2,1,10,hair); box(L,y+3,1,7,hair); box(L+7,y+3,1,7,hair)
    if style=='bun': box(L+2,y-3,4,3,hair); box(L,y+3,1,3,hair); box(L+7,y+3,1,3,hair)
    if style=='fringe': box(L,y+3,5,1,hair); st(L,y+4,hair)
    if style=='beard': box(L,y+7,8,2,hair); box(L+2,y+7,4,1,skin)
    st(L+2,y+5,BK); st(L+5,y+5,BK); st(L+3,y+7,PK); st(L+4,y+7,PK)
    b=y+10; m=int((h-10)*(.52)); box(L,b,8,m,top); box(L-1,b+1,1,m-2,top); box(L+8,b+1,1,m-2,top); st(L-1,b+m-1,skin); st(L+8,b+m-1,skin)
    for j in range(b+1,b+m,4): st(cx-1,j,WH)
    r=feet-(b+m)
    if skirt:
        for j in range(r-1): w=8+2*min(2,j//2); box(cx-w//2,b+m+j,w,1,bot)
        box(L+1,feet-1,2,1,shoe); box(L+5,feet-1,2,1,shoe)
    else: box(L,b+m,3,r-1,bot); box(L+5,b+m,3,r-1,bot); box(L,b+m,8,2,bot); box(L-1,feet-1,4,1,shoe); box(L+5,feet-1,4,1,shoe)
# border + title + tree of small motifs
for x in range(2,82):
    for y in (2,97): st(x,y,RED_); st(x,y+(1 if y<9 else -1)*(1+(x//2)%2),GR_)
for y in range(2,98):
    for x in (2,81): st(x,y,RED_); st(x+(1 if x<9 else -1)*(1+(y//2)%2),y,GR_)
word('OUR FAMILY',15,10,RED_)
for cx in (10,73):
    for j in range(7): box(cx-j//2,9+j,1+2*(j//2),1,GR_)
    st(cx,16,BR); st(cx,8,GO)
for cx,cy in ((14,26),(30,24),(47,27),(62,25)):
    for d in range(-3,4): st(cx+d,cy,LG); st(cx,cy+d,LG); (st(cx+d,cy+d,LG),st(cx+d,cy-d,LG)) if abs(d)<3 else 0
for x in range(5,79): st(x,88,GR_); st(x,89+(x%3>0),GR_)
for x in range(7,79,6): st(x,93,RED_); st(x+1,92,GR_); st(x-1,92,GR_)
FT=87
fig(10,FT,46,SK,CH_,GR_,BR,'short'); fig(22,FT,42,SK,BR,RED_,CH_,'long',True); ME=34; MH=39
fig(ME,FT,MH,SK,GO,BL,CH_,'fringe'); fig(46,FT,43,SK2,BR,OR,GR_,'beard'); fig(57,FT,36,SK,PK,PU,BL,'long',True); GX=68; GH_=30
fig(GX,FT,GH_,SK,GY,RED_,CH_,'bun',True)
MY0=FT-MH; box(ME-3,MY0+4,1,1,SK)
SC_=[(ME+2,MY0+3),(ME+2,MY0+4),(ME+3,MY0+5),(ME+3,MY0+6),(ME+3,MY0+7)]
SCAR=[(x-1 if i<2 else x-1,y,i) for i,(x,y) in enumerate(SC_)]
for x,y,i in SCAR: st(x,y,RED_,2)
# the seventh: black thread, over everything
def blob(p0,p1,r0,r1):
    n=60
    for i in range(n+1):
        k=i/n; x=lerp(p0[0],p1[0],k); y=lerp(p0[1],p1[1],k); r=lerp(r0,r1,k)
        for yy_ in range(int(y-r-1),int(y+r+2)):
            for xx_ in range(int(x-r-1),int(x+r+2)):
                if (xx_-x)**2+(yy_-y)**2<=r*r and 4<xx_<80: st(xx_,yy_,BK,1)
gy=FT-GH_
blob((76.6,86),(76.8,58),1.9,2.3); blob((76.8,58),(77.2,42),2.4,2.0); blob((77.2,42),(75.5,36.5),1.8,1.5); blob((75.5,36.5),(72.8,38.5),1.5,1.2); blob((72.8,38.5),(71.6,42),1.2,1.2)
for j,w in enumerate((3,5,5,6,6,6,6,5,5,4,3,2)): box(int(72-w/2+(j>7)*-.6),43+j,w,1,BK,1)
blob((76,50),(74.5,64),1.0,.7); blob((74.5,64),(70.5,68),.7,.6); [st(70-i,68+j,BK,1) for i,j in ((0,1),(1,0),(1,2),(-1,2),(0,3))]
EYES=[(70,47),(73,47),(70,48),(73,48)]
for x,y in EYES: st(x,y,WH,3)
def thread():
    u=np.arange(CS)+.5; X,Y=np.meshgrid(u,u)
    d1=np.abs(X-Y)/1.414; d2=np.abs(X+Y-CS)/1.414; w=5.2; m1,m2=d1<w,d2<w
    lay=np.zeros((CS,CS)); sh=np.zeros((CS,CS))
    tw=lambda a:.86+.14*np.sin(a*1.5)
    sh[m1]=((1-.55*(d1/w)**2)*.80*tw(X+Y))[m1]; sh[m2]=((1.08-.5*(d2/w)**2)*tw(X-Y))[m2]
    return (m1|m2).astype(np.float32),sh.astype(np.float32)
_m,_s=thread(); TM=np.tile(_m,(GH,GW)); TS=np.tile(_s,(GH,GW))
PC=np.array([[int(p[i:i+2],16) for i in (5,3,1)] for p in PAL],np.float32)
jit=(1+R0.uniform(-.13,.13,(GH,GW))).astype(np.float32)
C_=PC[G]*jit[:,:,None]; C_[G==BK]+=10; COL=np.repeat(np.repeat(C_,CS,0),CS,1)
def linen():
    h,w=GH*CS,GW*CS; y,x=np.mgrid[0:h,0:w]; a=.90+.05*np.sin(x*2*np.pi/6)+.05*np.sin(y*2*np.pi/6)
    n=cv2.resize(R0.normal(0,1,(h//6,w//90+1)).astype(np.float32),(w,h)); n2=cv2.resize(R0.normal(0,1,(h//90+1,w//6)).astype(np.float32),(w,h)); a=a+.03*n+.03*n2
    hole=((x%CS<3)|(x%CS>CS-3))&((y%CS<3)|(y%CS>CS-3)); a[hole]*=.62
    return np.clip(np.array([176,208,224],np.float32)*a[:,:,None],0,255)
LIN=linen(); shd=cv2.GaussianBlur(TM*np.repeat(np.repeat((G>0).astype(np.float32),CS,0),CS,1),(0,0),4)
FULLs=np.where((TM*np.repeat(np.repeat((G>0),CS,0),CS,1)>0)[:,:,None],np.clip(COL*TS[:,:,None],0,255),LIN*(1-.45*shd[:,:,None])).astype(np.uint8); LINu=LIN.astype(np.uint8)
def sampler(on):
    """on = bool grid of finished stitches"""
    if on.all(): return FULLs
    im=FULLs.copy()
    for y,x in zip(*np.where(~on & (G>0))): im[y*CS:(y+1)*CS,x*CS:(x+1)*CS]=LINu[y*CS:(y+1)*CS,x*CS:(x+1)*CS]
    # skin or cloth waits under the black thread and the scar
    return im
UNDER=None
def view(im,gx,gy,cell,sx=540,sy=960,rot=0,bg=(14,22,12)):
    """grid point gx,gy shown at screen sx,sy, `cell` px per stitch"""
    k=cell/CS; a=math.radians(rot); M=np.array([[k*math.cos(a),-k*math.sin(a),0],[k*math.sin(a),k*math.cos(a),0]],np.float64); p=M[:,:2]@np.array([gx*CS,gy*CS]); M[:,2]=[sx+MX-p[0],sy+MY-p[1]]
    src=im if k>.6 else cv2.GaussianBlur(im,(0,0),.55/k*.6)
    out=cv2.warpAffine(src,M,(CW,CH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=bg)
    f=lambda x,y:(M[0,0]*x*CS+M[0,1]*y*CS+M[0,2]-MX,M[1,0]*x*CS+M[1,1]*y*CS+M[1,2]-MY); return np.dstack([out,np.full(out.shape[:2],255,np.uint8)]),f
yyc,xxc=np.mgrid[0:CH,0:CW].astype(np.float32)
def candle(buf,cx,cy,r,t,lo=.10,tint=(.72,.90,1.0)):
    fl=1+.05*math.sin(t*13)+.04*math.sin(t*21+1)+.03*math.sin(t*34)
    g=lo+(1-lo)*np.exp(-(((xxc[::4,::4]-cx-MX)**2+(yyc[::4,::4]-cy-MY)**2)/(2*(r*fl)**2))); g=cv2.resize(g,(CW,CH))
    return np.dstack([np.clip(buf[:,:,i]*g*tint[i],0,255).astype(np.uint8) for i in range(3)]+[buf[:,:,3]])
def needle(c,x,y,t,ang=-.6,s=1,col=CRIM):
    """needle point at x,y with a trailing thread"""
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s)
    c.move_to(0,0); c.line_to(7,-40); c.line_to(7,-250); c.curve_to(6,-268,-6,-268,-7,-250); c.line_to(-7,-40); c.close_path(); g=cairo.LinearGradient(-7,0,7,0); g.add_color_stop_rgba(0,.35,.35,.36,1); g.add_color_stop_rgba(.4,.98,.96,.92,1); g.add_color_stop_rgba(1,.3,.3,.32,1); c.set_source(g); c.fill()
    c.rectangle(-2,-252,4,26); fill(c,'#120c08')
    c.move_to(0,-240); c.curve_to(60,-330+20*math.sin(t*2),190,-250,240,-60); c.curve_to(280,90,200,190+12*math.sin(t*2.3),60,140); c.curve_to(20,120,-6,60,-30,10); c.set_line_width(7); c.set_line_cap(1); c.set_source_rgba(*rgb(col)); c.stroke_preserve(); c.set_line_width(2); c.set_source_rgba(1,1,1,.22); c.stroke(); c.restore()

# ================= grandmother =================
def wall(c,y1=1500):
    vgrad(c,-MX,-MY,CW,CH,[(0,'#12291f',1),(1,'#1b3c2d',1)])
    for x in range(-60,1160,120):
        rect(c,x,-MY,3,CH,'#2f5a45',.35)
        for y in range(-60,2000,150):
            yo=y+(75 if (x//120)%2 else 0); c.save(); c.translate(x+60,yo); 
            for a in range(4): c.rotate(math.pi/2); c.move_to(0,0); c.curve_to(14,-10,14,-30,0,-40); c.curve_to(-14,-30,-14,-10,0,0)
            fill(c,'#3c6b53',.30); c.restore()
def granny(c,x,y,s,t,smile=0,shade='r',tilt=0):
    """y = chin line; s=1 head is ~200 px tall"""
    k=Canvas(); e=k.c; e.save(); e.translate(x,y); e.scale(s,s)
    # shawl + shoulders
    e.move_to(-34,-14); e.curve_to(-60,34,-130,44,-168,96); e.curve_to(-196,150,-206,300,-210,900); e.line_to(210,900); e.curve_to(206,300,196,150,168,96); e.curve_to(130,44,60,34,34,-14); e.close_path()
    g=cairo.LinearGradient(-200,0,200,0); g.add_color_stop_rgba(0,*rgb('#8e2436')); g.add_color_stop_rgba(.5,*rgb('#6d1828')); g.add_color_stop_rgba(1,*rgb('#270810')); e.save(); e.clip_preserve(); e.set_source(g); e.fill()
    for i in range(-14,15):      # knitted ribs
        e.move_to(i*8,20); e.curve_to(i*13,90,i*16,220,i*16,900); e.set_line_width(3.4); e.set_source_rgba(*rgb('#2c0911',.55)); e.stroke()
    e.restore()
    e.move_to(-52,18); e.curve_to(-30,90,-10,120,0,150); e.curve_to(10,120,30,90,52,18); e.curve_to(30,40,-30,40,-52,18); fill(e,'#2f2a26')
    e.save(); e.rotate(tilt)
    e.move_to(-30,-40); e.line_to(-36,26); e.curve_to(-16,46,16,46,36,26); e.line_to(30,-40); e.close_path(); fill(e,'#8c6b57'); 
    for i in (-1,1): e.move_to(i*12,4); e.line_to(i*9,34); e.set_line_width(2); e.set_source_rgba(*rgb('#4b3227',.7)); e.stroke()
    # bun and hair behind
    e.save(); e.translate(0,-216); e.scale(1,.78); e.arc(0,0,42,0,7); e.restore(); fill(e,'#a8a49c')
    for i in range(5): e.arc(0,-214,38-i*7,3.4+i*.2,6.0); e.set_line_width(1.8); e.set_source_rgba(*rgb('#5d5a55',.7)); e.stroke()
    e.move_to(-78,-70); e.curve_to(-96,-150,-62,-206,0,-206); e.curve_to(62,-206,96,-150,78,-70); e.line_to(-78,-70); fill(e,'#b5b1a8')
    # ears
    for i in (-1,1): e.save(); e.translate(i*71,-84); e.scale(.62,1); e.arc(0,0,20,0,7); e.restore(); fill(e,'#b08a72'); glow(e,i*72,-84,14,'#5a3a2c',.7,1.3)
    # face
    e.move_to(0,-186); e.curve_to(56,-186,72,-140,70,-92); e.curve_to(68,-40,38,4,0,6); e.curve_to(-38,4,-68,-40,-70,-92); e.curve_to(-72,-140,-56,-186,0,-186); e.save(); e.clip_preserve(); fill(e,'#cfa68b')
    glow(e,-46,-66,40,'#e0a48c',.55); glow(e,48,-66,40,'#c98770',.5)
    for i in (-1,1): glow(e,i*30,-104,30,'#5e3d30',.85,.8); glow(e,i*40,-40,30,'#7a5241',.55,1.3)
    glow(e,0,-14,20,'#7a5241',.4)
    W_=lambda p,w=1.7,a=.6:(e.move_to(*p[0]),e.curve_to(*p[1],*p[2],*p[3]),e.set_line_width(w),e.set_line_cap(1),e.set_source_rgba(*rgb('#54352a',a)),e.stroke())
    for j,yy_ in enumerate((-158,-148,-139)): W_([(-40+j*3,yy_+3),(-16,yy_-5),(14,yy_-4),(40-j*3,yy_+4)],1.6,.42)
    for i in (-1,1):
        W_([(i*46,-88),(i*36,-78),(i*22,-79),(i*13,-88)],1.8,.6); W_([(i*42,-82),(i*34,-73),(i*24,-73),(i*17,-79)],1.4,.4)
        for q_ in (-9,0,8): W_([(i*49,-100+q_*.5),(i*55,-101+q_),(i*59,-102+q_*1.3),(i*64,-103+q_*1.7)],1.4,.5)
        W_([(i*13,-62),(i*24,-50-3*smile),(i*(29+4*smile),-38-4*smile),(i*(27+4*smile),-22-6*smile)],2.2,.65)
        W_([(i*44,-62),(i*49,-46),(i*44,-30),(i*34,-16)],1.4,.4); W_([(i*8,-15),(i*7,-11),(i*7,-9),(i*8,-5)],1.2,.4)
        # clouded eyes, no pupil
        e.move_to(i*44,-97); e.curve_to(i*38,-111,i*20,-111,i*13,-96); e.curve_to(i*20,-87-2*smile,i*36,-86-3*smile,i*44,-97); e.save(); e.clip_preserve(); fill(e,'#ded9cc'); e.arc(i*28.5,-99,9.5,0,7); fill(e,'#aebdbd'); glow(e,i*28.5,-99,8,'#e9efec',.95); rect(e,-60,-114,120,9,'#6b4a3b',.45); e.restore()
        e.move_to(i*44,-97); e.curve_to(i*38,-111,i*20,-111,i*13,-96); e.set_line_width(2.6); e.set_source_rgba(*rgb('#3e251c')); e.stroke()
        W_([(i*49,-113),(i*38,-124),(i*22,-123),(i*11,-115)],5,.0); e.move_to(i*48,-115); e.curve_to(i*38,-125,i*24,-124,i*12,-117); e.set_line_width(5); e.set_source_rgba(*rgb('#c4c0b7',.85)); e.stroke()
    # nose, mouth
    W_([(-5,-104),(-8,-84),(-13,-68),(-12,-62)],1.8,.45); W_([(-12,-60),(-6,-54),(6,-54),(12,-60)],2.6,.75); glow(e,0,-66,9,'#f0cdb4',.6)
    u=smile; mw=21+13*u; e.move_to(-mw,-32-7*u); e.curve_to(-mw*.4,-30+6*u,mw*.4,-30+6*u,mw,-32-7*u); e.set_line_width(3.2); e.set_source_rgba(*rgb('#6b2a2a')); e.stroke()
    W_([(-12,-23+5*u),(-4,-20+5*u),(4,-20+5*u),(12,-23+5*u)],2,.45)
    for i in range(-3,4): W_([(i*6,-41+u*3),(i*5.6,-38+u*3),(i*5.5,-37+u*3),(i*5.4,-35+u*3)],1.1,.45)
    e.restore(); e.new_path()
    # parted front hair
    for i in (-1,1): e.move_to(0,-196); e.curve_to(i*40,-194,i*78,-168,i*77,-96); e.curve_to(i*66,-128,i*48,-162,0,-176); e.close_path(); fill(e,'#c3bfb5')
    for i in (-1,1):
        for j in range(6): e.move_to(0,-196+j*3.4); e.curve_to(i*(34-j),-190+j*4,i*(70-j*2.4),-160+j*4,i*(75-j*1.9),-104-j*4); e.set_line_width(1.5); e.set_source_rgba(*rgb('#74706a',.6)); e.stroke()
    e.restore(); e.restore()
    # candle light from the left, dark on the right
    e.set_operator(cairo.OPERATOR_ATOP); g=cairo.LinearGradient(x-90*s,0,x+110*s,0); g.add_color_stop_rgba(0,1,.86,.6,.10); g.add_color_stop_rgba(.45,.03,.08,.05,.12); g.add_color_stop_rgba(1,.01,.04,.03,.80); e.set_source(g); e.paint()
    k.done(); c.set_source_surface(k.s,-MX,-MY); c.paint()
def flame(c,x,y,s,t,lean=0):
    fl=1+.07*math.sin(t*17+x)+.05*math.sin(t*29); glow(c,x,y-40*s,330*s,'#ffd98a',.42*fl)
    vgrad(c,x-17*s,y,34*s,190*s,[(0,'#fff3d8',1),(.3,'#e6d6b4',1),(1,'#8a7a5c',1)])
    c.save(); c.translate(x,y); c.scale(s,s*fl); c.move_to(0,2); c.curve_to(-22,-18,-13+lean*20,-50,lean*46,-88); c.curve_to(13+lean*20,-50,22,-18,0,2); fill(c,'#ffe9a8'); c.move_to(0,-2); c.curve_to(-10,-14,-6+lean*8,-30,lean*20,-46); c.curve_to(6+lean*8,-30,10,-14,0,-2); fill(c,'#ffffff'); c.restore()
SMALL=cv2.resize(FULLs,(GW*12,GH*12),interpolation=cv2.INTER_AREA)
def sam_surf(im):
    a=np.ascontiguousarray(np.dstack([im,np.full(im.shape[:2],255,np.uint8)])); return cairo.ImageSurface.create_for_data(memoryview(a.reshape(-1)),cairo.FORMAT_ARGB32,a.shape[1],a.shape[0],a.shape[1]*4),a
NO7=np.ones((GH,GW),bool); NO7[LAY==1]=NO7[LAY==3]=False
SURF,_keep=sam_surf(cv2.resize(sampler(NO7),(GW*12,GH*12),interpolation=cv2.INTER_AREA))
def oldhand(c,x,y,s,ang,mir=1):
    """fist-like working hand holding something at its tip (x,y)"""
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(s*mir,s)
    sk,ln=rgb('#c0957b'),rgb('#5a3a2c',.75)
    limb(c,[(150,230),(120,150),(96,96)],[118,96,80],rgb('#6d1828')); limb(c,[(110,120),(88,78),(70,48)],[64,66,70],sk)
    for i,(px,py,w) in enumerate(((96,18,25),(78,26,26),(60,30,27))):
        limb(c,[(px,py+18),(px-34,py-12+i*5),(px-62,py+10+i*7),(px-50,py+34+i*5)],[w,w,w-3,w-6],sk); c.move_to(px-6,py+2); c.curve_to(px-30,py-22+i*5,px-60,py-14+i*6,px-70,py+10+i*6); c.set_line_width(2.4); c.set_source_rgba(*ln); c.stroke()
    limb(c,[(66,40),(34,14),(0,-2)],[30,25,17],sk); limb(c,[(60,70),(22,46),(-3,10)],[32,26,18],sk)
    c.move_to(58,58); c.curve_to(30,34,14,24,2,10); c.set_line_width(2.4); c.set_source_rgba(*ln); c.stroke(); c.save(); c.translate(3,-3); c.scale(1,.7); c.arc(0,0,6,0,7); c.restore(); fill(c,'#e6c4ae'); c.restore()
def s_portrait(t,d):
    k=Canvas(); c=k.c; wall(c); granny(c,540,1080,2.35,t,.05,tilt=.02*math.sin(t*.8)+.02)
    k.done(); b=candle(k.buf,250,960,620,t,.20); k=Canvas(b); c=k.c; flame(c,120,1010,1.5,t,.05*math.sin(t*2)); 
    # hoop with the work in it
    hx,hy,r=560,1560+6*math.sin(t*1.5),330
    glow(c,hx,hy+30,r*1.35,'#04100a',.8); c.save(); c.arc(hx,hy,r,0,7); c.clip(); c.save(); c.translate(hx-GW*6*1.0,hy-62*12*1.0); c.set_source_surface(SURF,0,0); c.paint(); c.restore()
    g=cairo.LinearGradient(hx-r,0,hx+r,0); g.add_color_stop_rgba(0,1,.9,.7,.0); g.add_color_stop_rgba(.5,.05,.1,.06,.15); g.add_color_stop_rgba(1,.02,.06,.04,.65); c.set_source(g); c.paint(); c.restore()
    c.arc(hx,hy,r,0,7); c.set_line_width(30); c.set_source_rgba(*rgb('#4a2c18')); c.stroke(); c.arc(hx-2,hy-3,r+4,0,7); c.set_line_width(12); c.set_source_rgba(*rgb('#a8733f')); c.stroke(); rect(c,hx-14,hy-r-34,28,34,'#b99a58')
    u=(t*.55+.35)%1; up=math.sin(math.pi*u); nx,ny=hx+70,hy-20-150*up
    needle_x,needle_y=nx,ny
    c.move_to(hx+58,hy+20); c.curve_to(hx+20,hy-60-90*up,nx-50,ny+90,nx+18,ny-52); c.set_line_width(5); c.set_source_rgba(*rgb(CRIM)); c.stroke()
    c.save(); c.translate(nx,ny+40); c.rotate(-.35); vgrad(c,-4,-120,8,130,[(0,'#f7f2e4',1),(1,'#8d8b84',1)]); c.restore()
    oldhand(c,nx+26,ny-36,1.55,.15)
    return k.done()

def bottom(c,y0=1080,a=.92): vgrad(c,-MX,y0,CW,2040-y0,[(0,'#06100b',0),(.30,'#06100b',a),(1,'#06100b',1)])
def topd(c,y1=620,a=.92): vgrad(c,-MX,-MY,CW,y1+MY,[(0,'#06100b',1),(.72,'#06100b',a),(1,'#06100b',0)])
S7=sampler(NO7)
# underneath the scar there is plain skin until it is stitched
def base_noscar():
    im=S7.copy(); y0,x0=MY0+4,ME-3
    for x,y,i in SCAR: im[y*CS:(y+1)*CS,x*CS:(x+1)*CS]=S7[y0*CS:(y0+1)*CS,x0*CS:(x0+1)*CS] if y>MY0+3 else S7[(MY0+1)*CS:(MY0+2)*CS,x*CS:(x+1)*CS]
    return im
NOSC=base_noscar()
def s_macro(t,d):
    k1=smooth(1.1,1.9,t); k2=smooth(2.85,3.7,t); hy=MY0+2.5; by=MY0+17; fy=MY0+5.3
    gy_=lerp(lerp(hy,by,k1),fy,k2); cell=lerp(lerp(72,58,k1),100,k2)+2.5*t; im=NOSC
    n=min(5,max(0,int((t-4.0)/.24)))
    if n: im=NOSC.copy(); 
    for x,y,i in SCAR[:n]: im[y*CS:(y+1)*CS,x*CS:(x+1)*CS]=S7[y*CS:(y+1)*CS,x*CS:(x+1)*CS]
    b,f=view(im,ME+.0,gy_,cell,540,760,-2+t*.5); b=candle(b,330,680,640,t,.16); k=Canvas(b); c=k.c
    a=smooth(3.5,4.0,t)
    if a>0:
        x,y,_=SCAR[min(4,n)]; q=((t-4.0)/.24)%1 if 0<t-4.0<1.2 else .5; px,py=f(x+.5+.4*math.cos(q*6.28),y+.5); c.push_group(); needle(c,px,py-10-26*abs(math.sin(q*math.pi)),t,.75,1.25,'#b3263b'); c.pop_group_to_source(); c.paint_with_alpha(a)
    bottom(c); return k.done()

# ================= the table from above =================
def topperson(c,x,y,ang,hair,cloth,bun=False,arm=0):
    c.save(); c.translate(x,y); c.rotate(ang)      # facing +y (toward the table)
    glow(c,8,10,170,'#030a06',.8); rect(c,-84,-96,168,70,'#2a160c'); rect(c,-84,-96,168,10,'#5a3420')
    c.save(); c.scale(1,.52); c.arc(0,0,112,0,7); c.restore(); fill(c,cloth)
    for i in (-1,1): limb(c,[(i*88,6),(i*98,74),(i*(54+arm*8),122+arm*10)],[52,44,32],rgb(cloth)); c.arc(i*(52+arm*8),130+arm*10,18,0,7); fill(c,'#c99c80')
    c.save(); c.translate(0,14); c.scale(1,1.1); c.arc(0,0,54,0,7); c.restore(); fill(c,hair)
    for i in range(-4,5): c.move_to(0,-30); c.curve_to(i*8,-20,i*13,20,i*11,64); c.set_line_width(2); c.set_source_rgba(0,0,0,.25); c.stroke()
    if bun: c.arc(0,-22,30,0,7); fill(c,'#d2cec4'); c.arc(0,-22,18,0,7); c.set_line_width(3); c.set_source_rgba(0,0,0,.3); c.stroke()
    c.restore()
def plate(c,x,y):
    c.arc(x+4,y+6,72,0,7); fill(c,'#1a0509',.6); c.arc(x,y,70,0,7); fill(c,'#e9e0cc'); c.arc(x,y,50,0,7); c.set_line_width(3); c.set_source_rgba(*rgb('#b9ad92')); c.stroke()
def floor_():
    k=Canvas(); c=k.c; rect(c,-MX,-MY,CW,CH,'#2a1a10')
    for i,x in enumerate(range(-60,1160,110)):
        rect(c,x,-MY,106,CH,('#3a2415','#33200f','#402918')[i%3]); 
        for j in range(3): c.move_to(x+20+j*30,-MY); c.curve_to(x+30+j*26,500,x+12+j*32,1300,x+22+j*30,2030); c.set_line_width(2); c.set_source_rgba(*rgb('#1c1008',.5)); c.stroke()
    rect(c,60,520,960,1330,'#17382a'); rect(c,84,544,912,1282,'#7a1c2c',.0); c.rectangle(90,550,900,1270); c.set_line_width(8); c.set_source_rgba(*rgb('#a8893f',.6)); c.stroke()
    return k.done()
FLO=floor_()
def s_table(t,d):
    k=Canvas(FLO); c=k.c; a=.5+.5*math.sin(t*1.3)
    topperson(c,540,640,0,'#b5b1a8','#7d2032',True,a*.5); topperson(c,540,1700,math.pi,'#c9962e','#2c4a78',arm=a)
    topperson(c,215,980,-math.pi/2,'#24211f','#2f6b4c',arm=1-a); topperson(c,215,1370,-math.pi/2,'#5a3420','#8f3a48',arm=a)
    topperson(c,865,980,math.pi/2,'#5a3420','#b5722e',arm=a); topperson(c,865,1370,math.pi/2,'#b0505a','#6a4d76',arm=1-a)
    c.rectangle(322,778,444,792); fill(c,'#12060a',.6); c.rectangle(312,766,456,796); fill(c,'#97243a'); c.rectangle(330,784,420,760); c.set_line_width(5); c.set_source_rgba(*rgb(CREAM,.8)); c.stroke()
    for p in ((540,850),(540,1476),(394,980),(394,1370),(686,980),(686,1370)): plate(c,*p)
    for x,y in ((540,850),(394,980),(686,1370),(540,1476),(394,1370),(686,980)): glow(c,x-8,y+4,34,'#7a4a24',.9)
    # sleeves reach over the cloth
    for x,y in ((540,1090),(540,1175),(540,1260)): c.arc(x,y,26,0,7); fill(c,'#a8893f'); c.arc(x,y,15,0,7); fill(c,'#fff3d8')
    k.done(); b=candle(k.buf,540,1175,520,t,.10); k=Canvas(b); c=k.c
    for i,(x,y) in enumerate(((540,1090),(540,1175),(540,1260))): glow(c,x,y,170,'#ffdf98',.55+.08*math.sin(t*15+i*2)); glow(c,x+3*math.sin(t*9+i),y,16,'#ffffff',1)
    # something stands behind her chair, only a shadow
    u=smooth(1.6,3.9,t)*.92; c.save(); c.translate(540,520); c.scale(1,1); glow(c,16,-20,150,'#000000',u,.9); glow(c,60,40,90,'#000000',u*.9); c.restore()
    for i in range(4): limb(c,[(610,560),(640+i*5,600+i*12),(618-i*3,640+i*15)],[14,9,5],rgb('#000000',u))
    return k.done()

# ================= the seventh =================
o7=[(y,x) for y,x in zip(*np.where(LAY==1))]; o7.sort(key=lambda p:(-p[0],p[1]))
def upto(n,eyes):
    on=np.ones((GH,GW),bool); on[LAY==3]=eyes
    for y,x in o7[n:]: on[y,x]=False
    return on
def s_seven(t,d):
    n=int(len(o7)*smooth(.35,3.4,t)); im=sampler(upto(n,False)); b,f=view(im,42,50,lerp(11.2,12.4,t/d),540,1130,-1.2)
    b=candle(b,560,1130,640,t,.14); k=Canvas(b); c=k.c
    if n<len(o7): y,x=o7[min(n,len(o7)-1)]; px,py=f(x+.5,y+.5); needle(c,px,py-8*abs(math.sin(t*20)),t,.5,.62,'#0b0a0b')
    vgrad(c,-MX,-MY,CW,560,[(0,'#06100b',1),(.8,'#06100b',.8),(1,'#06100b',0)]); return k.done()
ALLON=np.ones((GH,GW),bool); NOEYE=upto(len(o7),False); IM_NE=sampler(NOEYE)
def s_ear(t,d):
    k2=smooth(.2,3.2,t); im=FULLs if t>3.45 else IM_NE
    b,f=view(im,lerp(71,71,k2),lerp(60,51.5,k2),lerp(34,62,k2),540,1010,1.5-1.5*k2); b=candle(b,500,980,560,t,.12); k=Canvas(b); c=k.c
    if t>3.45:
        for x,y in ((70,48),(73,48)): px,py=f(x+.5,y); glow(c,px,py,110,'#ffffff',.55*math.exp(-(t-3.45)*3)+.12)
    topd(c,560); return k.done()

# ================= across the table =================
def thing(c,x,y,s,t,look,a,near=0):
    """bends in from above; x,y = chin beside her ear"""
    k=Canvas(); e=k.c; ink=rgb('#060b08')
    limb(e,[(1010,-160),(985,120),(955,380),(x+120*s,y-255*s),(x+34*s,y-190*s)],[470,400,250,110*s,74*s],ink)
    limb(e,[(1080,250),(1040,900),(1010,1500),(1000,2050)],[260,300,320,360],ink)
    e.save(); e.translate(x,y); e.rotate(.30-.10*look+.012*math.sin(t*2.1)); e.scale(s,s)
    # long pale face
    e.move_to(0,-222); e.curve_to(52,-222,64,-168,58,-112); e.curve_to(52,-54,26,8,0,10); e.curve_to(-26,8,-52,-54,-58,-112); e.curve_to(-64,-168,-52,-222,0,-222); e.save(); e.clip_preserve(); g=cairo.LinearGradient(-60,0,70,0); g.add_color_stop_rgba(0,*rgb('#a9a88c')); g.add_color_stop_rgba(.5,*rgb('#6a735f')); g.add_color_stop_rgba(1,*rgb('#0f1711')); e.set_source(g); e.fill()
    for i in (-1,1): glow(e,i*25,-128,40,'#0a120c',1,1.1); glow(e,i*40,-50,34,'#1c2a20',.85,1.7)
    glow(e,0,-24,30,'#141d16',.7,.8)
    rr=np.random.default_rng(5)
    for q_ in range(70):       # waxy, cracked skin
        X,Y=rr.uniform(-56,56),rr.uniform(-215,5); e.move_to(X,Y); e.curve_to(X+rr.uniform(-4,4),Y+7,X+rr.uniform(-6,6),Y+14,X+rr.uniform(-8,8),Y+rr.uniform(16,34)); e.set_line_width(rr.uniform(.5,1.3)); e.set_source_rgba(*rgb('#1a241c',rr.uniform(.15,.45))); e.stroke()
    for i in (-1,1):   # lidless eyes, deep in the skull
        X,Y=i*24,-126; glow(e,X,Y,46,'#030604',1,1.15); glow(e,X,Y,34,'#030604',1,1.2)
        e.save(); e.translate(X,Y); e.scale(1,.92); e.arc(0,0,13.5,0,7); e.restore(); e.save(); e.clip_preserve(); fill(e,'#d9d5bd'); glow(e,X+4,Y-13,20,'#1a231c',.95,.8); glow(e,X+12,Y+4,15,'#3a4437',.7)
        px=lerp(-9,-1.5,look); py=lerp(4,1,look); glow(e,X+px,Y+py,10,'#6d7a66',.9); e.arc(X+px,Y+py,2.6,0,7); fill(e,'#020302'); e.restore(); e.new_path()
    e.move_to(-3,-104); e.curve_to(-7,-86,-10,-76,-7,-71); e.set_line_width(2); e.set_source_rgba(*rgb('#1a241c',.8)); e.stroke()
    for i in (-1,1): e.save(); e.translate(i*4-1,-69); e.scale(.8,1.4); e.arc(0,0,2.4,0,7); e.restore(); fill(e,'#050805')
    mo=(.35+.65*abs(math.sin(t*9)*math.sin(t*3.7)))*(1-look); mw=lerp(12,37,look); mh=lerp(3+11*mo,7.5,look); up_=13*look
    e.move_to(-2-mw,-36-up_); e.curve_to(-2-mw*.5,-36-mh*.4+2*look,-2+mw*.5,-36-mh*.4+2*look,-2+mw,-36-up_); e.curve_to(-2+mw*.6,-36+mh*1.5,-2-mw*.6,-36+mh*1.5,-2-mw,-36-up_); e.close_path(); e.save(); e.clip_preserve(); fill(e,'#030403')
    if look>0:       # too many small teeth
        for q_ in range(-9,10): e.move_to(-2+q_*4,-36-up_*(q_/9)**2-3); e.line_to(-2+q_*4,-36-up_*(q_/9)**2+9); e.set_line_width(3); e.set_source_rgba(*rgb('#8f8a6c',.8*look)); e.stroke()
    e.restore(); e.new_path()
    for j in range(4): e.move_to(-30+j*3,-186+j*9); e.curve_to(-10,-192+j*9,14,-190+j*9,32-j*3,-184+j*9); e.set_line_width(1.5); e.set_source_rgba(*rgb('#2a382c',.6)); e.stroke()
    e.restore()
    e.move_to(-60,-120); e.curve_to(-72,-190,-50,-238,4,-238); e.curve_to(60,-238,80,-180,66,-90); e.curve_to(60,-150,46,-196,4,-204); e.curve_to(-34,-200,-52,-170,-60,-120); e.set_source_rgba(*ink); e.fill(); e.restore()
    # arm down to her shoulder
    limb(e,[(960,760),(1010,1090),(860,1220),(745,1160)],[120,84,58,44],ink)
    e.move_to(845,250); e.line_to(1200,300); e.line_to(1200,1500); e.line_to(960,1500); e.curve_to(900,1200,850,900,845,250); e.close_path(); e.set_source_rgba(*ink); e.fill()
    limb(e,[(1170,1340),(960,1235),(850,1190)],[96,72,66],rgb('#131a14')); limb(e,[(868,1200),(826,1180),(778,1160)],[62,82,90],rgb('#222a22'))
    for i in range(4):       # four long fingers lying on her shoulder
        x0,y0=768-i*4,1122+i*24; tx=-118+i*13; P=[(x0,y0),(x0+tx*.45,y0-26+i*5),(x0+tx*.85,y0+4+i*7),(x0+tx,y0+52+i*8)]
        limb(e,P,[25,21,17,5],rgb('#050a07')); limb(e,[(a_,b_-2) for a_,b_ in P],[17,14,11,2],rgb('#59634f'))
        e.arc(P[1][0],P[1][1]-2,8,0,7); fill(e,'#6f7a63'); e.arc(P[2][0],P[2][1]-2,6.5,0,7); fill(e,'#6f7a63')
    k.done(); c.set_source_surface(k.s,-MX,-MY); c.paint_with_alpha(a)
def dining(t,rev=0,look=0,smile=0,lean=0,lo=.10):
    k=Canvas(); c=k.c; wall(c)
    # the dark doorway behind her
    rect(c,250,150,620,1200,'#0a1710'); rect(c,276,176,568,1200,'#010302'); 
    # tall chair
    for x in (330,722): rect(c,x,700,30,700,'#3a2012'); c.arc(x+15,690,24,0,7); fill(c,'#4a2a18')
    rect(c,340,730,400,56,'#3a2012'); rect(c,340,730,400,8,'#6a4024')
    granny(c,540,1010,1.42,t,smile,tilt=.05*rev+.01*math.sin(t*.9))
    k.done(); b=candle(k.buf,330,1080,430+190*rev,t,lo+.05*rev); k=Canvas(b); c=k.c
    if rev>0: thing(c,712,985,1.42,t,look,rev)
    # table in front
    c.move_to(-60,1420); c.line_to(1140,1420); c.line_to(1140,2040); c.line_to(-60,2040); g=cairo.LinearGradient(0,1420,0,1950); g.add_color_stop_rgba(0,*rgb('#7d1e30')); g.add_color_stop_rgba(.4,*rgb('#4c1220')); g.add_color_stop_rgba(1,*rgb('#1a060b')); c.set_source(g); c.fill(); rect(c,-60,1420,1200,7,'#d0566a',.6)
    for x,y in ((210,1560),(870,1560),(540,1700)): c.save(); c.translate(x,y); c.scale(1,.27); c.arc(0,0,150,0,7); fill(c,'#1a060b',.7); c.arc(0,-14,142,0,7); fill(c,'#d9cfb8'); c.arc(0,-14,100,0,7); fill(c,'#b6aa8f'); c.restore()
    for i,x in enumerate((150,300,820)): flame(c,x,1370-(i%2)*60,.95,t+i,lean*(1 if x<540 else -1)); rect(c,x-46,1548-(i%2)*60,92,14,'#a8893f')
    return k.done()
def s_ask(t,d):
    b=dining(t,0,0,0,.9*smooth(1.0,2.6,t)+.1*math.sin(t*3)); k=Canvas(b); c=k.c
    # the finished cloth in my hands, near the lens
    c.save(); c.translate(560,1960-440*smooth(-.6,.9,t)); c.rotate(-.04+.012*math.sin(t*1.7)); s=.72; c.scale(s,s); c.rectangle(-GW*6-12,-12,GW*12+24,900); fill(c,'#f2e8d2'); c.translate(-GW*6,0); c.set_source_surface(FSURF,0,-430); c.rectangle(0,0,GW*12,900); c.fill(); c.restore()
    return k.done()
FSURF,_k2=sam_surf(cv2.resize(FULLs,(GW*12,GH*12),interpolation=cv2.INTER_AREA))
def s_smile(t,d):
    k=Canvas(); c=k.c; rect(c,-MX,-MY,CW,CH,'#040b07'); granny(c,540,1330,3.9,t,smooth(.2,1.6,t)*1.0,tilt=.05*smooth(1.8,3.5,t)); k.done()
    b=candle(k.buf,330,1040,560,t,.10); k=Canvas(b); c=k.c
    # breath stirs the hair by her ear: a pale edge waits in the dark
    u=smooth(2.2,4.4,t); c.save(); c.translate(1010,880); c.rotate(.25); glow(c,0,0,230,'#5f6d59',.40*u,1.5); 
    for i in (-1,1): glow(c,-60+i*40,-56,60,'#010302',.9*u); glow(c,-60+i*40,-56,15,'#e9e4cc',.9*u)
    c.restore(); return k.done()
def s_reveal(t,d):
    r=smooth(.15,1.1,t); lk=smooth(2.6,3.0,t); return dining(t,r,lk,.9,.5*(1-lk),.12)

C=Caption
SC=[
 ('1',5.5,s_portrait,lambda p:dict(zoom=1.0+.07*p,cy=1000),[C(['My grandmother is blind.'],-.45,y=250,size=80,step=.30),C(['But every Christmas, she','stitches the whole family.'],2.05,y=345,size=74,step=.27)]),
 ('2',6.1,s_macro,lambda p:dict(zoom=1.0),[C(['The right hair.'],.4,y=1330,size=100,step=.26),C(['The right clothes.'],2.1,y=1330,size=100,step=.28),C(['Even my new scar.'],3.9,y=1330,size=100,step=.26)]),
 ('3',4.4,s_table,lambda p:dict(zoom=1.0+.07*p,cy=900),[C(['This year, there were','six of us at the table.'],.5,y=250,size=84,step=.24)]),
 ('4',3.9,s_seven,lambda p:dict(zoom=1.0),[C(['But she stitched seven.'],.4,y=290,size=90,step=.36)]),
 ('5',4.7,s_ear,lambda p:dict(zoom=1.0),[C(['The seventh one was','bending down to her ear.'],.5,y=270,size=82,step=.26)]),
 ('6',4.7,s_ask,lambda p:dict(zoom=1.03+.09*p,cy=900),[C(['I whispered, "Grandma,',"who's standing",'behind you?"'],.5,y=270,size=84,step=.40)]),
 ('7',5.4,s_smile,lambda p:dict(zoom=1.0+.06*p,cy=1000),[C(['She smiled.'],.5,y=270,size=88,step=.36),C(['"He comes every year,"','she said.'],1.75,y=1510-0,size=88,step=.27)]),
 ('8',6.2,s_reveal,lambda p:dict(zoom=1.06+.40*smooth(.1,.95,p),cx=640,cy=860),[C(['"How else would I know','what you all look like?"'],1.3,y=300,size=90,step=.28)]),
]
starts=np.cumsum([0]+[round(s[1]*FPS) for s in SC])
def frame_at(i,f):
    n,d,dr,cam,caps=SC[i]; t=f/FPS; img=camera(dr(t,d),**cam(t/d)); img=bloom(img,.4)
    dark=1-smooth(0,.25,t) if n in '367' else 0
    if n=='8': dark=1-smooth(0,.12,t)
    if n=='8' and t>d-.5: dark=1
    img=finish(img,starts[i]+f,dark=dark)
    if dark<1:
        for j,c in enumerate(caps): img=c.draw(img,t,caps[j+1].start-.32 if n=='2' and j<2 else 1e9)
    return img
if __name__=='__main__':
    if sys.argv[1]=='still':
        T=[]
        for a in sys.argv[3:]:
            i,t=a.split('@'); T.append(cv2.resize(frame_at(int(i)-1,int(float(t)*FPS)),(432,768),interpolation=cv2.INTER_AREA))
        r=[np.hstack(T[j:j+4]+[np.zeros_like(T[0])]*(4-len(T[j:j+4]))) for j in range(0,len(T),4)]; cv2.imwrite(sys.argv[2],np.vstack(r))
    else:
        for i in map(int,sys.argv[2:]): encode(f'scene{i}.mp4',(frame_at(i-1,f) for f in range(round(SC[i-1][1]*FPS)))); print('scene',i,flush=True)
