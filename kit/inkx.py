"""Shared helpers for ink stories: Swap (new picture on the punch word), upright lettering, rooms, back views, the still/render main."""
import sys; from ink import *
class Swap(Shot):
    def __init__(s,a,b): s.a,s.b=a,b; s.wy=a.wy; s.g=1; s.sd=a.sd; s.live=None; s.pu=(1,0,0,b.wy or 1240)
    def frame(s,p,t,close=False): q=s.b if close else s.a; im=q.frame(p,t); return im if q.g==1 else cv2.multiply(im,(q.g,)*4)
def plain(c,s_,x,y,size,col='#ece6d2',a=1):
    c.save(); c.select_font_face('HorrorWord'); c.set_font_size(size); e=c.text_extents(s_); c.translate(x,y); c.transform(cairo.Matrix(1,0,.21,1,0,0)); c.move_to(-e[2]/2-e[0]+.10*size,0); c.text_path(s_); c.set_source_rgba(*rgb(col,a)); c.fill(); c.restore()
def at(p,x,y,a,z,f): c=p.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(z,z); f(); c.restore()
def bg(seed,col,depth=.7): L=Layer(depth); rect(L.c,-B,-B,LW,LH,col); return L,Pen(L.c,seed)
def shadow(c,a=.6,top=1): vgrad(c,-B,-B,LW,LH,[(0,'#07060f',a*top),(.45,'#07060f',0),(1,'#07060f',a)])
def bareback(p,x,y,z,skin,hair,col,h=1200,pattern=None,hands=None,rim='#ffe0b0',**k):
    p.coat(x,y+138*z,z,col,lapel=False,pattern=pattern,neck=skin,h=h,hands=hands or skin,rim=rim,**k); [p.oval(x+i*94*z,y+16*z,18*z,30*z,skin,lw=6*z) for i in (-1,1)]
    p.shape([(x-94*z,y+10*z),(x-92*z,y-90*z),(x-50*z,y-146*z),(x+50*z,y-146*z),(x+92*z,y-90*z),(x+94*z,y+10*z),(x+70*z,y+96*z),(x+30*z,y+126*z),(x-30*z,y+126*z),(x-70*z,y+96*z)],hair,lw=8*z,hatch=40,rim='#8a8a9a')
def baretree(p,x,y,h,lean=0,col='#241d1a',rim=None,d0=4):
    def br(x,y,a,l,w,d):
        X,Y=x+math.cos(a)*l,y+math.sin(a)*l; p.arm([(x,y),((x+X)/2+p.r.uniform(-1,1)*l*.10,(y+Y)/2),(X,Y)],[w,w*.8,w*.55],col,lw=max(3,w*.16),shade=(w*.2,0),rim=rim if d>2 else None)
        if d>0: [br(X,Y,a+s*p.r.uniform(.3,.62),l*p.r.uniform(.60,.78),w*.56,d-1) for s in (-1,1)]
    br(x,y,-math.pi/2+lean,h*.36,h*.085,d0)
def main(g,DIM,cols=5):
    S={}
    for k,v in g.items():
        if k.startswith('S_'):
            def f(v=v,m=DIM.get(k[2:],1)): s=v(); s.g*=m; return s
            S[k[2:]]=f
    if sys.argv[1]=='still':
        T=[]
        for s in json.load(open('script.json'))['shots']:
            i=s['id']; o=S[i]()
            for cl in ((False,True) if 'punch' in s and o.pu else (False,)):
                im=grade(o.frame(.6,1.0,cl),o.g); m=im[:,:,:3].mean(); im=word(im,'%s %d'%(i,m),(o.pu[3] if cl and len(o.pu)>3 else o.wy) or 1240); T.append(cv2.resize(im,(330,587),interpolation=cv2.INTER_AREA))
        n=(len(T)+cols*3-1)//cols; T+=[np.zeros_like(T[0])]*(-len(T)%9); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[j:j+9]) for j in range(0,len(T),9)]))
    else: render(S,'v.mp4')
