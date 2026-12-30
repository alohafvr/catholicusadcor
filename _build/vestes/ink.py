# traço de gravura: contorno irregular de largura variável + hachuras afinadas
import numpy as np, math
from shapely.geometry import Polygon, LineString, MultiLineString, Point
from shapely.ops import unary_union
INK='#3A0B0A';PAPER='#FFF6EC'
class Ink:
  def __init__(s,W,H,seed=7): s.W,s.H,s.o,s.r=W,H,[],np.random.default_rng(seed)
  # curva suave por pontos (Catmull-Rom centrípeta simples)
  def spline(s,P,closed=False,step=4):
    P=[np.array(p,float) for p in P]
    if len(P)==2 and not closed:
      n=max(2,int(np.linalg.norm(P[1]-P[0])/step));return np.array([P[0]+(P[1]-P[0])*t for t in np.linspace(0,1,n+1)])
    Q=[P[-1]]+P+[P[0],P[1]] if closed else [2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]
    out=[]
    for i in range(1,len(Q)-2):
      p0,p1,p2,p3=Q[i-1:i+3]
      d=[max(np.linalg.norm(b-a)**.5,1e-3) for a,b in((p0,p1),(p1,p2),(p2,p3))]
      t0=0;t1=d[0];t2=t1+d[1];t3=t2+d[2]
      n=max(2,int(np.linalg.norm(p2-p1)/step))
      for t in np.linspace(t1,t2,n,endpoint=False):
        A1=(t1-t)/(t1-t0)*p0+(t-t0)/(t1-t0)*p1;A2=(t2-t)/(t2-t1)*p1+(t-t1)/(t2-t1)*p2;A3=(t3-t)/(t3-t2)*p2+(t-t2)/(t3-t2)*p3
        B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2;B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3
        out.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    out.append(Q[1] if closed else Q[-2]);return np.array(out)
  def noise(s,n,scale):
    k=max(3,int(n/scale)+3);a=s.r.normal(0,1,k);return np.interp(np.linspace(0,k-1,n),np.arange(k),a)
  def raw(s,X,w=4,a=.25,b=.25,amp=1.1,var=.22,col=INK,tip=.12):
    """X: pontos; w: largura; a,b: fração inicial/final em que o traço afina (0 = ponta cheia)"""
    X=np.asarray(X,float);n=len(X)
    if n<2: return
    T=np.gradient(X,axis=0);L=np.maximum(np.linalg.norm(T,axis=1),1e-6)[:,None];N=np.c_[-T[:,1],T[:,0]]/L
    X=X+N*(s.noise(n,14)*amp*.8)[:,None]
    u=np.linspace(0,1,n);e=np.ones(n)
    if a>0: e=np.minimum(e,tip+(1-tip)*np.clip(u/a,0,1)**.7)
    if b>0: e=np.minimum(e,tip+(1-tip)*np.clip((1-u)/b,0,1)**.7)
    h=w/2*e*(1+var*s.noise(n,10));h=np.maximum(h,.25)
    A=X+N*h[:,None];B=(X-N*h[:,None])[::-1]
    P=np.r_[A,B];s.o.append(f'<path fill="{col}" d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+'Z"/>')
  def line(s,P,w=4,a=.1,b=.1,closed=False,**k): s.raw(s.spline(P,closed),w,a,b,**k)
  def fill(s,P,col=PAPER): P=np.asarray(P);s.o.append(f'<path fill="{col}" d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+'Z"/>')
  def shape(s,segs,w=5,fill=PAPER,draw=True):
    """segs: lista de trechos (cada um uma lista de pontos) que fecham uma figura; cantos ficam vivos"""
    pts=[s.spline(q) for q in segs];poly=np.concatenate(pts)
    if fill: s.fill(poly,fill)
    if draw:
      for p in pts:
        q=np.r_[[p[0]],p,[p[-1]]];s.raw(p,w,.03,.03,tip=.75)
        a=np.linspace(0,2*math.pi,9)[:-1];s.o.append(f'<path fill="{INK}" d="M'+'L'.join(f'{p[0][0]+w*.42*math.cos(t):.1f} {p[0][1]+w*.42*math.sin(t):.1f}' for t in a)+'Z"/>')
    g=Polygon(poly);return g if g.is_valid else g.buffer(0)
  def clip(s,X,reg):
    g=LineString(X).intersection(reg)
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
      if isinstance(q,LineString) and q.length>5: yield np.array(q.coords)
  def hatch(s,reg,ang,gap,w=1.7,jit=.25,drop=0,a=.3,b=.5,curve=0,short=0):
    """hachura recortada numa região"""
    x0,y0,x1,y1=reg.bounds;c=np.array([(x0+x1)/2,(y0+y1)/2]);R=math.hypot(x1-x0,y1-y0)/2+5
    d=np.array([math.cos(ang),math.sin(ang)]);n=np.array([-d[1],d[0]])
    t=-R
    while t<R:
      if s.r.random()>=drop:
        u=np.linspace(-R,R,max(4,int(2*R/5)));X=c+n*(t+s.r.normal(0,gap*jit*.5))+u[:,None]*d+n*(curve*(u/R)**2)[:,None]
        for q in s.clip(X,reg):
          if short: 
            m=len(q);k=int(m*short*s.r.random());q=q[:max(3,m-k)]
          s.raw(q,w,a,b,amp=.5)
      t+=gap
  def fold(s,P,w=3.2,n=4,gap=6,side=1,fade=.75,reg=None,hw=1.5):
    """prega: linha-mestra que afina + riscas paralelas de sombra, cada vez mais curtas"""
    X=s.spline(P)
    def put(Y,ww,a,b):
      if reg is None: s.raw(Y,ww,a,b,amp=.8)
      else:
        for q in s.clip(Y,reg): s.raw(q,ww,a,b,amp=.8)
    put(X,w,.35,.55)
    T=np.gradient(X,axis=0);N=np.c_[-T[:,1],T[:,0]]/np.maximum(np.linalg.norm(T,axis=1),1e-6)[:,None]
    m=len(X)
    for i in range(1,n+1):
      f=1-fade*i/(n+1)+s.r.normal(0,.05);c=.5+s.r.normal(0,.06);a=int(max(0,(c-f/2))*m);b=int(min(1,c+f/2)*m)
      Y=X[a:b]+N[a:b]*(side*i*gap*(1+s.r.normal(0,.08)))
      if len(Y)>3: put(Y,hw*(1-.09*i),.4,.5)
  def cross(s,x,y,h,w=3,fill=PAPER,arm=None,double=True):
    a=arm or h*.36;t=h*.1
    q=[(x-t,y-h*.42),(x+t,y-h*.42),(x+t,y-t-h*.05),(x+a,y-t-h*.05),(x+a,y+t-h*.05),(x+t,y+t-h*.05),(x+t,y+h*.58),(x-t,y+h*.58),(x-t,y+t-h*.05),(x-a,y+t-h*.05),(x-a,y-t-h*.05),(x-t,y-t-h*.05)]
    s.fill(np.array(q),fill)
    for i in range(len(q)): s.line([q[i],q[(i+1)%len(q)]],w,.05,.05,amp=.5)
    return Polygon(q)
  def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.W} {s.H}" width="{s.W}" height="{s.H}"><rect width="100%" height="100%" fill="{PAPER}"/>'+''.join(s.o)+'</svg>'
