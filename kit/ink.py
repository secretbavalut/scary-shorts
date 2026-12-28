"""Ink style: comic plates with a black pen outline, flat colour, one hard shadow, hatching, drifting camera, one word at a time.
Draw each shot once on layers (back / mid / front), then move the camera over them. Coordinates: 0..1080 x 0..1920, layers bleed 260 px."""
import math,json,numpy as np,cv2,cairocffi as cairo
from horror import W,H,FPS,rgb,fill,rect,vgrad,glow,text,encode,lerp,smooth
B=260; LW,LH=W+2*B,H+2*B
class Layer:
    def __init__(s,depth=1.0): s.depth=depth; s.buf=np.zeros((LH,LW,4),np.uint8); s.s=cairo.ImageSurface.create_for_data(memoryview(s.buf.reshape(-1)),cairo.FORMAT_ARGB32,LW,LH,LW*4); s.c=cairo.Context(s.s); s.c.translate(B,B)
class Pen:
    def __init__(s,c,seed=1,lw=7,ink='#07090c'): s.c=c; s.r=np.random.default_rng(seed); s.lw=lw; s.ink=ink
    # ---- geometry
    @staticmethod
    def curve(P,closed=True,n=10):
        P=np.asarray(P,float); N=len(P); out=[]; G=lambda j:P[j%N] if closed else P[min(N-1,max(0,j))]
        D=[]                                   # unit tangents, so uneven spacing never makes loops or horns
        for i in range(N):
            a,b=G(i)-G(i-1),G(i+1)-G(i); la,lb=np.hypot(*a),np.hypot(*b); u=(a/la*lb+b/lb*la) if la>0 and lb>0 else a+b; D.append(u/(np.hypot(*u)+1e-9))
        for i in range(N if closed else N-1):
            b,c=G(i),G(i+1); L=np.hypot(*(c-b)); m0,m1=D[i]*L,D[(i+1)%N]*L
            for k in range(n): t=k/n; out.append((2*t**3-3*t*t+1)*b+(t**3-2*t*t+t)*m0+(-2*t**3+3*t*t)*c+(t**3-t*t)*m1)
        if not closed: out.append(P[-1])
        return np.array(out)
    def dense(s,P,closed=True,smooth_=True,wob=1.6):
        P=np.asarray(P,float)
        if smooth_: Q=s.curve(P,closed)
        else:
            Z=np.vstack([P,P[:1]]) if closed else P; Q=[]
            for a,b in zip(Z,Z[1:]): m=max(2,int(np.hypot(*(b-a))/26)); Q+=[a+(b-a)*k/m for k in range(m)]
            if not closed: Q.append(P[-1])
            Q=np.array(Q)
        # slow wobble along the line, smaller on small forms
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; T=d[-1]+1e-6; k=max(4,int(T/70)); amp=wob*min(1.7,T/420); e=np.stack([np.interp(d/T*k,np.arange(k+1),(lambda v:np.r_[v,v[0]] if closed else np.r_[v,v[-1]])(s.r.normal(0,1,k))) for _ in (0,1)],1)
        return Q+e*amp
    def path(s,Q,closed=True):
        s.c.new_path(); s.c.move_to(*Q[0]); [s.c.line_to(*q) for q in Q[1:]]
        if closed: s.c.close_path()
    # ---- pen
    def line(s,P,w=None,smooth_=True,closed=False,col=None,a=1,taper=True,wob=1.2,raw=False):
        c=s.c; w=w or s.lw*.6; Q=P if raw else s.dense(P,closed,smooth_,wob); n=len(Q)
        if closed: Q=np.vstack([Q,Q[:1]]); n+=1
        ph=s.r.uniform(0,6); L=np.arange(n); wd=w*(1+.28*np.sin(L*.21+ph)+.14*np.sin(L*.53+ph*2))
        if taper and not closed: wd*=np.clip(np.minimum(L,n-1-L)/(n*.22+1e-6),.18,1)
        c.set_source_rgba(*rgb(col or s.ink,a)); d=np.gradient(Q,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6; N=np.c_[-d[:,1],d[:,0]]*wd[:,None]/2; A,Bb=Q+N,Q-N
        c.new_path(); c.move_to(*A[0]); [c.line_to(*q) for q in A[1:]]; [c.line_to(*q) for q in Bb[::-1]]; c.close_path(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.fill()
        for q,ww in ((Q[0],wd[0]),(Q[-1],wd[-1])): c.arc(q[0],q[1],ww/2,0,7); c.fill()
    def shape(s,P,col,lw=None,smooth_=True,shade=(14,10),sa=.42,rim=None,hatch=0,hdir=(.5,1),inner=None,outline=True,wob=1.6):
        """filled form: colour, hard shadow on the side opposite to shade=(dx,dy), light rim, pen hatching, inner(c) clipped details, outline"""
        c=s.c; Q=s.dense(P,True,smooth_,wob); s.path(Q); c.save(); c.clip()
        c.set_source_rgba(*rgb(col)); c.paint(); x0,y0=Q.min(0); x1,y1=Q.max(0)
        def cres(dx,dy,colr,a):
            c.new_path(); c.rectangle(x0-99,y0-99,x1-x0+198,y1-y0+198); q=Q-[dx,dy]; c.move_to(*q[0]); [c.line_to(*u) for u in q[1:]]; c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(*rgb(colr,a)); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        if inner: c.save(); inner(c); c.restore(); c.new_path()
        if shade: cres(*shade,'#04070c',sa); cres(shade[0]*2.1,shade[1]*2.1,'#04070c',sa*.45)
        if rim: cres(-shade[0]*.45 if shade else -5,-shade[1]*.45 if shade else -4,rim,.55)
        L=math.hypot(*hdir); 
        for _ in range(hatch):       # short strokes, thicker near the shadow side
            t=s.r.uniform(0,1)**.6; x=lerp(x0,x1,t if (shade and shade[0]>0) else 1-t); y=s.r.uniform(y0,y1); l=s.r.uniform(12,42)*min(1.6,max(.5,(y1-y0)/260)); a=s.r.uniform(-.12,.12); s.line([(x,y),(x+hdir[0]/L*l+a*l,y+hdir[1]/L*l)],w=s.r.uniform(2,4.2),a=.8,smooth_=False,wob=.5)
        c.restore(); c.new_path()
        if outline: s.line(Q,lw or s.lw,closed=True,raw=True)
        return Q
    def box(s,x,y,w,h,col,**k): return s.shape([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],col,smooth_=False,**k)
    def oval(s,x,y,rx,ry,col,rot=0,**k): return s.shape([(x+math.cos(a)*rx*math.cos(rot)-math.sin(a)*ry*math.sin(rot),y+math.cos(a)*rx*math.sin(rot)+math.sin(a)*ry*math.cos(rot)) for a in np.linspace(0,2*math.pi,13)[:-1]],col,**k)
    def arm(s,pts,ws,col,**k):
        Q=s.curve(pts,False,8); d=np.gradient(Q,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6; w=np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(ws)),ws)[:,None]/2; N=np.c_[-d[:,1],d[:,0]]*w
        return s.shape(np.vstack([(Q+N)[::3],(Q-N)[::-1][::3]]),col,**k)
    # ---- scenery
    def sky(s,top='#0f1a30',low='#23395a',hor=1200,clouds=5,stars=40,tint='#2c4468'):
        c=s.c; vgrad(c,-B,-B,LW,LH,[(0,top,1),((hor+B)/LH,low,1),(1,low,1)])
        for i in range(clouds):
            x,y,w=s.r.uniform(-200,1200),s.r.uniform(-100,hor*.62),s.r.uniform(260,560)
            P=[(x-w/2+w*k/7,y-s.r.uniform(12,52)*math.sin(math.pi*k/7)) for k in range(8)]+[(x+w/2-w*k/5,y+s.r.uniform(6,22)) for k in range(1,5)]; Q=s.dense(P); s.path(Q); fill(c,tint,.42); s.path(Q+[10,16]); fill(c,top,.35)
            for _ in range(3): a=x+s.r.uniform(-w*.4,w*.3); s.line([(a,y+s.r.uniform(-8,18)),(a+s.r.uniform(40,120),y+s.r.uniform(-8,18))],3,a=.35)
        for _ in range(stars): c.arc(s.r.uniform(-B,W+B),s.r.uniform(-B,hor*.7),s.r.uniform(1,3.2),0,7); fill(c,'#dfe8f2',s.r.uniform(.4,1))
    def foliage(s,x,y,rx,ry,col='#24432f',lobes=15,leaves=26,**k):
        P=[]
        for i in range(lobes*2): a=2*math.pi*i/(lobes*2); q=(1.0 if i%2 else .88)*s.r.uniform(.94,1.06); P.append((x+math.cos(a)*rx*q,y+math.sin(a)*ry*q))
        s.shape(P,col,shade=k.get('shade',(26,30)),sa=.45,rim=k.get('rim'))
        for _ in range(leaves*2): a,q=s.r.uniform(0,6.3),s.r.uniform(.1,.82); X,Y=x+math.cos(a)*rx*q,y+math.sin(a)*ry*q; z=s.r.uniform(9,20); s.line([(X-z,Y),(X-z*.2,Y+z*.6),(X+z,Y-z*.1)],3.4,a=.8)
    def trunk(s,x,w,y0=-B,y1=2200,col='#3a2a20',lean=0,rim='#a8743a'):
        P=[(x-w*.5+lean,y0),(x-w*.42+lean*.5,(y0+y1)*.4),(x-w*.5,y1*.8),(x-w*.8,y1),(x+w*.8,y1),(x+w*.5,y1*.8),(x+w*.42+lean*.5,(y0+y1)*.4),(x+w*.5+lean,y0)]; s.shape(P,col,shade=(w*.3,0),rim=rim,lw=9)
        for _ in range(int(w*.24)): X=x+s.r.uniform(-.36,.36)*w; Y=s.r.uniform(y0,y1); l=s.r.uniform(60,200); s.line([(X,Y),(X+s.r.uniform(-8,8),Y+l*.5),(X+s.r.uniform(-6,6),Y+l)],s.r.uniform(3,6))
    def grass(s,x0,x1,y,n=40,h=34,col=None):
        for _ in range(n): X=s.r.uniform(x0,x1); Y=y+s.r.uniform(-4,10); 
        for _ in range(n): X=s.r.uniform(x0,x1); l=s.r.uniform(.5,1)*h; s.line([(X,y),(X+s.r.uniform(-8,8),y-l*.6),(X+s.r.uniform(-18,18),y-l)],s.r.uniform(3,6),col=col)
    def lamp(s,x,y,h,z=1):
        c=s.c; glow(c,x,y,420*z,'#f0b93a',.55); s.box(x-9*z,y+60*z,18*z,h,'#46545e',shade=(7,0),lw=5*z); s.shape([(x-30*z,y+62*z),(x+30*z,y+62*z),(x+16*z,y+84*z),(x-16*z,y+84*z)],'#38444c',smooth_=False,lw=5*z)
        s.shape([(x-46*z,y-56*z),(x+46*z,y-56*z),(x+28*z,y+60*z),(x-28*z,y+60*z)],'#ffd75a',smooth_=False,shade=None,lw=6*z); glow(c,x,y+6*z,60*z,'#fffbe0',1); s.line([(x,y-54*z),(x,y+58*z)],5*z,smooth_=False); s.shape([(x-58*z,y-54*z),(x-26*z,y-92*z),(x+26*z,y-92*z),(x+58*z,y-54*z)],'#38444c',smooth_=False,lw=6*z)
    def boards(s,x0,x1,y0,y1,col='#2a3630',step=62):
        x=x0
        while x<x1:
            w=step*s.r.uniform(.85,1.1); s.box(x,y0,w,y1-y0,col,shade=(6,0),lw=5)
            for _ in range(3): X=x+s.r.uniform(8,w-8); Y=s.r.uniform(y0,y1); s.line([(X,Y),(X+3,Y+s.r.uniform(30,110))],3,a=.7)
            x+=w
    def house(s,x,y,w,h,col='#36506a',roof='#2a2430',win=((.25,.35),(.68,.35)),lit='#f0c04a'):
        s.shape([(x-w*.08,y),(x+w*.5,y-h*.55),(x+w*1.08,y)],roof,smooth_=False,shade=(w*.12,0),lw=6); s.box(x,y,w,h,col,shade=(w*.22,0),lw=6)
        for j in range(1,int(h/26)): s.line([(x+4,y+j*26),(x+w-4,y+j*26)],2.5,smooth_=False,a=.5)
        for u,q in win: X,Y=x+w*u-w*.09,y+h*q; glow(s.c,X+w*.09,Y+w*.12,w*.5,'#f0b93a',.35); s.box(X,Y,w*.18,w*.25,lit,shade=None,lw=5); s.line([(X+w*.09,Y),(X+w*.09,Y+w*.25)],4,smooth_=False); s.line([(X,Y+w*.12),(X+w*.18,Y+w*.12)],4,smooth_=False)
    def cracks(s,x0,x1,y0,y1,n=16):
        for _ in range(n*3): X,Y=s.r.uniform(x0,x1),s.r.uniform(y0,y1); q=s.r.uniform(3,8); s.line([(X,Y),(X+q*2,Y+q*.4)],q*.7,a=.6,taper=False)       # grit and leaves
        for _ in range(n//2): X,Y=s.r.uniform(x0,x1),s.r.uniform(y0,y1); s.shape([(X,Y),(X+14,Y-9),(X+34,Y-3),(X+18,Y+8)],'#5c4a26',lw=3,shade=None)
        for _ in range(n): X,Y=s.r.uniform(x0,x1),s.r.uniform(y0,y1); z=.4+(Y-y0)/(y1-y0+1); s.line([(X,Y),(X+30*z,Y+8*z),(X+52*z,Y+3*z),(X+80*z,Y+16*z)],4*z,a=.75)
    # ---- people
    def eyes(s,x,y,z,look=(0,0),r=25,pr=5,gap=33,iris=None,lid=0):
        c=s.c
        for i in (-1,1):
            s.oval(x+i*gap*z,y,r*z,r*1.08*z,'#f6f3e6',shade=(5*z,4*z),sa=.25,lw=5*z)
            if iris: c.arc(x+i*gap*z+look[0]*z,y+look[1]*z,pr*1.9*z,0,7); fill(c,iris)
            c.arc(x+i*gap*z+look[0]*z,y+look[1]*z,pr*z,0,7); fill(c,'#050607')
            if lid: s.line([(x+i*gap*z-r*z,y-r*(.9-lid)*z),(x+i*gap*z,y-r*(1.1-lid)*z),(x+i*gap*z+r*z,y-r*(.9-lid)*z)],6*z)
            s.line([(x+i*gap*z-r*.8*z,y+r*1.35*z),(x+i*gap*z,y+r*1.62*z),(x+i*gap*z+r*.8*z,y+r*1.35*z)],3*z)
    def teeth(s,x,y,w,h,z=1,col='#ece4c4',n=6,open_=0,curve=0):
        """stretched mouth; curve>0 smiles"""
        f=lambda t:-curve*(2*t-1)**2; up=[(x-w/2+w*t,y-h/2+f(t)) for t in np.linspace(0,1,7)]; dn=[(x+w/2-w*t,y+h/2+f(t)-h*.0) for t in np.linspace(0,1,7)]; dn[0]=(x+w/2,y+f(1)); up[0]=(x-w/2,y+f(0)); up[-1]=(x+w/2,y+f(1)); dn[-1]=(x-w/2,y+f(0))
        def inn(c):
            c.set_source_rgba(*rgb('#1a0707' if open_ else col)); c.paint()
            if open_:
                for sg in (-1,1):
                    for i in range(n): t=(i+.5)/n; X=x-w/2+w*t; tw=w/n*.94; e=abs(2*t-1); s.shape([(X-tw/2,y+sg*h*.62+f(t)),(X+tw/2,y+sg*h*.62+f(t)),(X+tw*.42,y+sg*h*(.10+.16*open_)+f(t)),(X-tw*.42,y+sg*h*(.10+.16*open_)+f(t))],col,lw=3*z,shade=(3,0),sa=.25)
            else:
                for i in range(1,n): t=i/n; s.line([(x-w/2+w*t,y-h/2+f(t)),(x-w/2+w*t,y+h/2+f(t))],3*z,smooth_=False)
                s.line([(x-w/2+w*t,y+f(t)) for t in np.linspace(0,1,6)],3.4*z)
        s.shape(up+dn[1:-1],col,inner=inn,shade=(3*z,-3*z),sa=.3,lw=6*z)
    def head(s,x,y,z,skin='#b98a63',hair='#1b1719',style='short',look=(4,2),mouth='worry',brow=0,age=0,turn=0,eye=25,rim=None):
        """front head, y = eye line, z=1 is about 190 px wide. brow>0 worried, <0 angry"""
        t=turn; F=[(x-88*z,y-40*z),(x-80*z,y-104*z),(x-34*z,y-142*z),(x+34*z,y-142*z),(x+80*z,y-104*z),(x+88*z,y-40*z),(x+84*z,y+40*z),(x+62*z,y+108*z),(x+(18+t*8)*z,y+142*z),(x+(-18+t*8)*z,y+142*z),(x-62*z,y+108*z),(x-84*z,y+40*z)]
        if style=='long': s.shape([(x-112*z,y+170*z),(x-120*z,y-30*z),(x-86*z,y-150*z),(x,y-186*z),(x+86*z,y-150*z),(x+120*z,y-30*z),(x+112*z,y+170*z),(x+50*z,y+130*z),(x-50*z,y+130*z)],hair,lw=7*z,hatch=10)
        for i in (-1,1): s.oval(x+i*91*z,y+16*z,18*z,30*z,skin,lw=5*z); s.line([(x+i*88*z,y+4*z),(x+i*96*z,y+14*z),(x+i*88*z,y+28*z)],3*z)
        s.shape(F,skin,shade=(24*z,8*z),lw=7*z,rim=rim)
        X=x+t*14*z; s.line([(X+4*z,y+4*z),(X+(16+8*t)*z,y+46*z),(X-6*z,y+54*z)],5*z)
        s.eyes(X,y,z,look,r=eye)
        for i in (-1,1): s.line([(X+i*60*z,y+(-46+10*brow)*z),(X+i*36*z,y-54*z),(X+i*12*z,y+(-46-12*brow)*z)],10*z,col=hair if style!='bald' else None)
        if mouth=='worry': s.line([(X-30*z,y+92*z),(X-10*z,y+80*z),(X+12*z,y+82*z),(X+32*z,y+94*z)],6*z); s.line([(X-10*z,y+102*z),(X+12*z,y+102*z)],3*z)
        if mouth=='grit': s.teeth(X,y+88*z,74*z,30*z,z,curve=-9*z)
        if mouth=='shout': s.teeth(X,y+90*z,70*z,56*z,z,open_=1,curve=-6*z,n=5)
        if mouth=='smirk': s.line([(X-26*z,y+88*z),(X+4*z,y+92*z),(X+34*z,y+78*z)],6*z)
        for j in range(2+2*age): s.line([(X-38*z,y+(-84-11*j)*z),(X,y+(-90-11*j)*z),(X+38*z,y+(-84-11*j)*z)],3*z,a=.75)
        if age:
            for i in (-1,1): s.line([(X+i*24*z,y+58*z),(X+i*44*z,y+80*z),(X+i*44*z,y+104*z)],4*z)
        r=s.r
        if style in('short','long','messy'):
            spikes=[(x-94*z,y-28*z),(x-100*z,y-96*z)]+[(x+(-84+i*21)*z,y+(-150-(34 if style=='messy' else 16)*(i%2)-12*math.sin(math.pi*i/8))*z) for i in range(9)]+[(x+100*z,y-96*z),(x+94*z,y-28*z),(x+78*z,y-84*z),(x+46*z,y-104*z),(x+10*z,y-94*z),(x-30*z,y-108*z),(x-74*z,y-82*z)]
            s.shape(spikes,hair,smooth_=style!='messy',lw=6*z,hatch=6,rim='#4a5870',shade=(8*z,6*z))
        if style=='cap':
            s.shape([(x-100*z,y-74*z),(x-122*z,y-128*z),(x-70*z,y-178*z),(x+10*z,y-190*z),(x+92*z,y-170*z),(x+124*z,y-124*z),(x+100*z,y-74*z)],hair,lw=7*z,hatch=8,rim='#5a708a'); s.shape([(x-104*z,y-66*z),(x-60*z,y-88*z),(x+60*z,y-88*z),(x+104*z,y-66*z),(x+50*z,y-52*z),(x-50*z,y-52*z)],'#12151a',lw=6*z); s.oval(x,y-124*z,17*z,20*z,'#c79a2f',lw=4*z)
        if style=='beanie': s.shape([(x-98*z,y-62*z),(x-92*z,y-140*z),(x-30*z,y-192*z),(x+36*z,y-190*z),(x+94*z,y-138*z),(x+98*z,y-62*z)],hair,lw=7*z,hatch=10); s.shape([(x-104*z,y-58*z),(x-102*z,y-100*z),(x+102*z,y-100*z),(x+104*z,y-58*z)],hair,lw=6*z,smooth_=False)
        if style=='bald':
            for q in range(3): s.line([(x+(20+q*14)*z,y-126*z),(x+(34+q*12)*z,y-112*z)],3*z)
    def coat(s,x,y,z,col,shirt='#c9c2ac',tie=None,h=1200,w=1.0,lapel=True,buttons=0,hatch=34,rim=None,arms=True,neck='#8f6a4c',hands='#b98a63',legs=None,arm_len=1.0,pattern=None):
        """shoulders and body from the neck down, y = chin line"""
        if neck: s.shape([(x-34*z,y-26*z),(x+34*z,y-26*z),(x+40*z,y+50*z),(x-40*z,y+50*z)],neck,smooth_=False,lw=5*z)
        if legs:
            for i in (-1,1): s.arm([(x+i*62*z*w,y+(h-60)*z),(x+i*66*z*w,y+(h+legs*.5)*z),(x+i*62*z*w,y+(h+legs)*z)],[104*z*w,92*z*w,76*z*w],'#20242b',lw=7*z,shade=(14*z,0)); s.shape([(x+i*30*z,y+(h+legs-8)*z),(x+i*96*z,y+(h+legs-8)*z),(x+i*128*z,y+(h+legs+36)*z),(x+i*24*z,y+(h+legs+36)*z)],'#15171a',lw=6*z)
        def cloth(c,cx=x,ww=190):          # plaid / knit / stripe drawn inside the garment
            if pattern=='plaid':
                for i in range(-4,5): s.line([(cx+i*44*z,y),(cx+i*50*z,y+h*.4*z),(cx+i*48*z,y+h*z)],3.4*z,a=.55,taper=False)
                for j in range(int(h/62)+1): s.line([(cx-ww*z,y+(60+j*62)*z),(cx,y+(72+j*62)*z),(cx+ww*z,y+(60+j*62)*z)],3.4*z,a=.55,taper=False)
            if pattern=='knit':
                for i in range(-9,10): s.line([(cx+i*17*z,y+20*z),(cx+i*20*z,y+h*.4*z),(cx+i*19*z,y+h*z)],3*z,a=.45,taper=False)
            if pattern=='stripe':
                for j in range(int(h/46)+1): s.line([(cx-ww*z,y+(70+j*46)*z),(cx,y+(84+j*46)*z),(cx+ww*z,y+(70+j*46)*z)],9*z,a=.38,taper=False)
            for i in (-1,1):               # folds
                for j in range(5): X=cx+i*s.r.uniform(60,140)*z*w; Y=y+s.r.uniform(120,min(h,760))*z; s.line([(X,Y),(X-i*18*z,Y+22*z),(X-i*46*z,Y+26*z)],5*z,a=.85)
        if arms:
            for i in (-1,1):
                if hands: s.hand(x+i*176*z*w,y+(610*arm_len)*z,z*1.05,hands,0,-i)
                s.arm([(x+i*120*z*w,y+96*z),(x+i*168*z*w,y+(330*arm_len)*z),(x+i*176*z*w,y+(620*arm_len)*z)],[104*z,88*z,72*z],col,lw=8*z,shade=(24*z,6*z),hatch=16,rim=rim,inner=lambda c,i=i:cloth(c,x+i*168*z*w,60))
        s.shape([(x-46*z,y+14*z),(x-120*z*w,y+44*z),(x-150*z*w,y+92*z),(x-146*z*w,y+h*.6*z),(x-150*z*w,y+(h-6)*z),(x,y+(h+4)*z),(x+150*z*w,y+(h-6)*z),(x+146*z*w,y+h*.6*z),(x+150*z*w,y+92*z),(x+120*z*w,y+44*z),(x+46*z,y+14*z),(x,y+40*z)],col,lw=8*z,shade=(46*z,10*z),hatch=int(hatch*1.6),rim=rim,inner=cloth)
        if lapel:
            s.shape([(x-44*z,y+12*z),(x+44*z,y+12*z),(x+4*z,y+210*z),(x-4*z,y+210*z)],shirt,smooth_=False,lw=5*z)
            if tie: s.shape([(x-13*z,y+40*z),(x+13*z,y+40*z),(x+20*z,y+180*z),(x,y+205*z),(x-20*z,y+180*z)],tie,smooth_=False,lw=5*z)
            for i in (-1,1): s.shape([(x+i*42*z,y+6*z),(x+i*86*z,y+42*z),(x+i*70*z,y+118*z),(x+i*4*z,y+226*z)],col,smooth_=False,lw=6*z,shade=(10*z,4*z))
            s.line([(x+2*z,y+226*z),(x+4*z,y+h*.6*z)],5*z)
        for j in range(buttons): s.oval(x+18*z,y+(270+j*110)*z,9*z,9*z,'#17191d',lw=4*z)
    def hand(s,x,y,z,skin='#b98a63',ang=0,mir=1,fingers=4,long=1.0):
        """loose hand hanging from the wrist at x,y; ang turns it"""
        c=s.c; c.save(); c.translate(x,y); c.rotate(ang); c.scale(mir*z,z)
        for i in range(fingers): X=-24+i*16; s.arm([(X,34),(X-3+i,34+34*long),(X-5+i*2,34+(62 if i in(1,2) else 50)*long)],[17,15,9],skin,lw=4.5,shade=(4,0))
        s.shape([(-20,-12),(20,-12),(33,22),(28,50),(-28,50),(-34,20)],skin,lw=5,shade=(9,2)); s.arm([(-26,14),(-46,38),(-44,64)],[18,16,10],skin,lw=4.5,shade=(3,0)); c.restore()

# ================= shot -> frames =================
class Shot:
    """layers drawn once. move=(zoom from, zoom to, pan x from, to, pan y from, to); sway = hand-held drift in px; punch=(zoom, x, y[, word_y]) = closer framing after the "punch" word"""
    def __init__(s,layers,move=(1.0,1.10,0,0,0,0),sway=7,focus=(540,860),seed=0,live=None,grade=1.0,word_y=None,punch=None): s.wy=word_y; s.pu=punch; s.L,s.m,s.sw,s.f,s.sd,s.live,s.g=layers,move,sway,focus,seed,live,grade
    def frame(s,p,t,close=False):
        z0,z1,x0,x1,y0,y1=s.m; e=p; img=None; ph=s.sd*1.7; sx=s.sw*(math.sin(t*1.9+ph)+.5*math.sin(t*3.7+ph*2)); sy=s.sw*.8*(math.sin(t*1.5+ph*3)+.5*math.sin(t*4.3)); r=.18*math.sin(t*1.3+ph)*s.sw/7
        for L in s.L:
            z=1+(lerp(z0,z1,e)-1)*L.depth; M=cv2.getRotationMatrix2D((s.f[0]+B,s.f[1]+B),r,z); M[0,2]+=-B+(lerp(x0,x1,e)+sx)*L.depth; M[1,2]+=-B+(lerp(y0,y1,e)+sy)*L.depth
            if close: k,X,Y=s.pu[:3]; M=np.array([[k,0,W/2-k*X],[0,k,H*.44-k*Y]])@np.vstack([M,[0,0,1]])
            buf=L.buf
            a=cv2.warpAffine(buf,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE if img is None else cv2.BORDER_CONSTANT)
            if img is None: img=a[:,:,:3].copy()
            else: al=cv2.merge([255-a[:,:,3]]*3); img=cv2.add(cv2.multiply(img,al,scale=1/255),a[:,:,:3])
        if s.live: img=s.live(img,t,p)
        return img
_y,_x=np.mgrid[0:H,0:W].astype(np.float32); _r=np.sqrt(((_x-W/2)/(W*.72))**2+((_y-H/2)/(H*.62))**2); _V=cv2.merge([(255*np.clip(1.04-.42*_r**2.2,0,1)).astype(np.uint8)]*3)
_MX=[(_x+(_x-W/2)*k,_y+(_y-H/2)*k) for k in (-.0055,.0055)]; _MAPS=[cv2.convertMaps(a,b,cv2.CV_16SC2) for a,b in _MX]
def grade(img,k=1.0,night=.76):
    """night grade, vignette and a thin colour fringe that grows toward the edges"""
    b,g,r=cv2.split(img); b=cv2.remap(b,*_MAPS[0],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); r=cv2.remap(r,*_MAPS[1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    img=cv2.merge([b,g,r]); img=cv2.multiply(img,_V,scale=k*night/255); s=cv2.GaussianBlur(cv2.resize(img,(W//4,H//4)),(0,0),9); s=cv2.subtract(s,(70,70,70,0)); return cv2.addWeighted(img,1,cv2.resize(s,(W,H)),.42,0)
_wc={}
def word(img,w,y=1240,size=74):
    """one word, heavy white italic capitals with a black edge"""
    w=w.upper().strip('.,?!:;"')
    if (w,size) not in _wc:
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,220); c=cairo.Context(s); c.select_font_face('HorrorWord'); c.set_font_size(size); e=c.text_extents(w); X,Y=(W-e[2])/2-e[0],110+size*.35; c.set_line_join(1)
        c.move_to(X+3,Y+5); c.text_path(w); c.set_source_rgba(0,0,0,.6); c.set_line_width(22); c.stroke(); c.move_to(X,Y); c.text_path(w); c.set_source_rgb(0,0,0); c.set_line_width(17); c.stroke_preserve(); c.set_source_rgb(1,1,1); c.fill(); s.flush()
        _wc[w,size]=np.frombuffer(s.get_data(),np.uint8).reshape(220,W,4).copy()
    a=_wc[w,size]; y0=int(y-110); R=img[y0:y0+220]; img[y0:y0+220]=cv2.add(cv2.multiply(R,cv2.merge([255-a[:,:,3]]*3),scale=1/255),a[:,:,:3]); return img
def glitch(img,k,seed):
    """tape failure for the last frames; k 0..1"""
    r=np.random.default_rng(seed); o=img.copy()
    for _ in range(int(3+9*k)): y=int(r.uniform(0,H-90)); h=int(r.uniform(8,20+110*k)); o[y:y+h]=np.roll(o[y:y+h],int(r.normal(0,40+190*k)),1)
    for _ in range(int(1+3*k)):
        y=int(r.uniform(300,1500)); n=int(r.uniform(3,8)); g=np.clip(cv2.GaussianBlur(r.normal(.5,1.1,(1,W)).astype(np.float32),(0,0),28)[0]*3.2,0,1)
        for j in range(n): Y=y+j*15; o[Y:Y+9]=np.clip(o[Y:Y+9]*(1-g[None,:,None]*k)+235*g[None,:,None]*k,0,255)
    return o
def render(SHOTS,path,y=1240,size=74,only=None):
    """SHOTS: {id: function returning Shot}. Uses timing.json."""
    T=json.load(open('timing.json')); N=int(round(T['duration']*FPS)); st=[int(round(s['start']*FPS)) for s in T['shots']]+[N]; ids=[s['id'] for s in T['shots']]
    def one(f,cache={}):
        i=max(j for j in range(len(ids)) if st[j]<=f)
        if cache.get('i')!=i: cache.update(i=i,s=SHOTS[ids[i]]())
        s=cache['s']; n=st[i+1]-st[i]; t=(f-st[i])/FPS; pt=T['shots'][i].get('punch'); cl=bool(pt and s.pu and f/FPS>=pt); wy=(s.pu[3] if cl and len(s.pu)>3 else s.wy) or y; img=grade(s.frame((f-st[i])/max(1,n-1),t,cl),s.g); tt=f/FPS+.02
        for w,a,b in T['words']:
            if a<=tt<b: img=word(img,w,wy,size)
        left=(N-f)/FPS
        if left<.5: img=glitch(img,min(1,(.55-left)*2.4),f)
        return img
    if only is not None: return [one(int(f*FPS)) for f in only]
    encode(path,(one(f) for f in range(N)))
