from ink import *
import sys
W,H=920,2484;TB=2350
k=Ink(W,H,11);L=k.line
def mir(P,c=460): return [(2*c-x,y) for x,y in P]
# ---------- moldura: nicho da sacristia
def frame():
  for d,w in((0,4.2),(16,2.4)):
    x0,x1=26+d,894-d;r=(x1-x0)/2;a=np.linspace(math.pi,2*math.pi,150)
    X=np.r_[k.spline([(x0,TB),(x0-2,1600),(x0+1,900),(x0,330)])[:-1],np.c_[460+r*np.cos(a),330+(300-d)*np.sin(a)],k.spline([(x1,330),(x1+1,900),(x1-2,1600),(x1,TB)])[1:]]
    k.raw(X,w,.01,.01)
  reg=Polygon([(42,330),(70,330),(66,TB-6),(42,TB-6)]);k.hatch(reg,math.pi/2,4.6,1.5,a=.05,b=.1)
  # sombra curva no arco, à esquerda
  for i in range(1,6):
    a=np.linspace(math.pi*1.0,math.pi*(1.42-.05*i),40);r=418-5*i;k.raw(np.c_[460+r*np.cos(a),330+(284-5*i)*np.sin(a)],1.5,.02,.6)
  # mesa com renda, como no altar
  L([(0,TB+0),(300,TB-3),(620,TB+2),(920,TB-1)],5,0,0);L([(0,TB+14),(400,TB+12),(920,TB+15)],2.4,0,0)
  for x in np.arange(6,920,7.2):
    h=s=k.r.uniform(18,30);L([(x+k.r.normal(0,1),TB+20),(x+k.r.normal(0,1),TB+20+h)],2.3,.2,.6,amp=.4)
  L([(0,TB+56),(460,TB+53),(920,TB+57)],4.4,0,0)
  for x in np.arange(20,920,42): L([(x,TB+66),(x+k.r.normal(0,5),TB+92)],2,.2,.6,amp=.6)
  for x in np.arange(0,920,22):
    L([(x,TB+98),(x+5,TB+108),(x+11,TB+112),(x+17,TB+108),(x+22,TB+98)],2.8,.05,.05,amp=.4)
    a=np.linspace(0,2*math.pi,14);k.raw(np.c_[x+11+3.6*np.cos(a),TB+118+3.6*np.sin(a)],1.8,0,0,amp=.2)
# ---------- 1 amito
def amice(cx,y):
  # fitas atrás
  def rib(P,w0=12):
    X=k.spline(P,step=5);T=np.gradient(X,axis=0);N=np.c_[-T[:,1],T[:,0]]/np.linalg.norm(T,axis=1)[:,None]
    A=X+N*w0/2;B=X-N*w0/2;k.fill(np.r_[A,B[::-1]]);k.raw(A,2.8,.03,.03);k.raw(B,2.8,.03,.03);k.raw(np.array([A[-1],(A[-1]+B[-1])/2+1,B[-1]]),2.8,0,0)
    for i in range(6,len(X)-3,3): k.raw(np.array([A[i],A[i]*.55+B[i]*.45]),1.3,.1,.6,amp=.1)
  rib([(cx-160,y+16),(cx-215,y+4),(cx-262,y+34),(cx-250,y+92),(cx-208,y+128),(cx-222,y+182),(cx-262,y+214)])
  rib([(cx+160,y+16),(cx+220,y+0),(cx+268,y+38),(cx+246,y+96),(cx+212,y+138),(cx+232,y+188),(cx+276,y+206)])
  g=k.shape([[(cx-168,y+4),(cx-80,y-4),(cx+30,y+3),(cx+170,y+2)],[(cx+170,y+2),(cx+174,y+80),(cx+186,y+196)],[(cx+186,y+196),(cx+120,y+212),(cx+40,y+200),(cx-50,y+216),(cx-130,y+202),(cx-190,y+208)],[(cx-190,y+208),(cx-176,y+110),(cx-168,y+4)]],5)
  # bainha
  L([(cx-155,y+16),(cx,y+11),(cx+158,y+14)],2,.05,.05);L([(cx+158,y+14),(cx+162,y+90),(cx+172,y+186)],2,.05,.05)
  L([(cx+172,y+186),(cx+116,y+198),(cx+40,y+187),(cx-50,y+202),(cx-128,y+189),(cx-176,y+194)],2,.05,.05);L([(cx-176,y+194),(cx-163,y+110),(cx-155,y+16)],2,.05,.05)
  k.cross(cx,y+58,54,2.8)
  # vincos de dobra e pregas da barra
  for f in(-58,58): L([(cx+f,y+16),(cx+f*1.06,y+90),(cx+f*1.1,y+190)],1.6,.3,.4)
  L([(cx-165,y+112),(cx,y+106),(cx+165,y+111)],1.6,.3,.3)
  for a,b,s in((-120,-140,1),(-26,-44,1),(96,108,-1),(146,160,-1)): k.fold([(cx+b,y+206),(cx+(a+b)/2,y+160),(cx+a,y+118)],2.6,4,6,s,reg=g)
  reg=Polygon([(cx+120,y+18),(cx+168,y+18),(cx+182,y+194),(cx+134,y+196)]).intersection(g);k.hatch(reg,1.42,7,1.5,a=.2,b=.6,short=.6)
# ---------- 2 alva
def lace(X,n,dep=14,w=2.2):
  """renda: arcos com um furinho, ao longo da curva X"""
  i=np.linspace(0,len(X)-1,n+1).astype(int)
  for p,q in zip(X[i[:-1]],X[i[1:]]):
    t=(q-p)/max(np.linalg.norm(q-p),1e-6);m=np.array([-t[1],t[0]]);m=m if m[1]>0 else -m
    c=(p+q)/2;k.raw(k.spline([p,p+(q-p)*.18+m*dep*.75,c+m*dep,q-(q-p)*.18+m*dep*.75,q],step=2),w,.05,.05,amp=.2)
    a=np.linspace(0,2*math.pi,10);k.raw(np.c_[c[0]+m[0]*dep*.42+2.2*np.cos(a),c[1]+m[1]*dep*.42+2.2*np.sin(a)],1.3,0,0,amp=.05)
def alb(cx,y):
  h=556
  for m in(0,1):
    f=(lambda P:mir(P,cx)) if m else (lambda P:P);sd=-1 if m else 1
    cuff=f([(cx-246,y+268),(cx-216,y+290),(cx-182,y+302),(cx-152,y+302)]);lace(k.spline(cuff),9,13)
    sl=k.shape([f([(cx-96,y+36),(cx-146,y+88),(cx-206,y+184),(cx-246,y+268)]),cuff,f([(cx-152,y+302),(cx-128,y+236),(cx-98,y+184),(cx-76,y+168)]),f([(cx-76,y+168),(cx-84,y+100),(cx-96,y+36)])],4.8)
    for o in(12,34): k.line(f([(cx-240+o*.42,y+268-o),(cx-210+o*.42,y+289-o),(cx-180+o*.42,y+300-o),(cx-150+o*.42,y+301-o)]),2,.03,.03)
    for i in range(8):
      t=(i+.5)/8;p=np.array([cx-238+t*84,y+246+t*32+6*math.sin(t*3.1)]);q=f([(p[0]-4,p[1]-6),(p[0]+4,p[1]+6)]);r=f([(p[0]+5,p[1]-5),(p[0]-5,p[1]+5)]);k.line(q,1.5,.1,.1,amp=.1);k.line(r,1.5,.1,.1,amp=.1)
    k.fold(f([(cx-102,y+62),(cx-152,y+132),(cx-196,y+226)]),2.8,4,7,-sd,reg=sl);k.fold(f([(cx-88,y+112),(cx-126,y+172),(cx-160,y+250)]),2.8,4 if m else 3,7,-sd,reg=sl)
    if m: k.hatch(sl.intersection(Polygon([(cx+78,y+140),(cx+120,y+186),(cx+168,y+262),(cx+132,y+262)])),1.15,6,1.5,a=.2,b=.5)
  hem=[(cx-140,y+h-10),(cx-104,y+h+6),(cx-62,y+h-5),(cx-18,y+h+9),(cx+30,y+h-4),(cx+74,y+h+9),(cx+112,y+h-3),(cx+144,y+h-9)]
  HX=k.spline(hem);lace(HX,22,16)
  body=k.shape([[(cx-44,y+6),(cx-70,y+20),(cx-98,y+38)],[(cx-98,y+38),(cx-84,y+170),(cx-98,y+340),(cx-140,y+h-10)],hem,[(cx+144,y+h-9),(cx+100,y+340),(cx+84,y+170),(cx+98,y+38)],[(cx+98,y+38),(cx+70,y+20),(cx+44,y+6)],[(cx+44,y+6),(cx+22,y+40),(cx,y+52),(cx-22,y+40),(cx-44,y+6)]],5.2)
  k.shape([[(cx-44,y+6),(cx,y-10),(cx+44,y+6)],[(cx+44,y+6),(cx+22,y+40),(cx,y+52),(cx-22,y+40),(cx-44,y+6)]],4)
  k.hatch(Polygon([(cx-38,y+6),(cx,y-6),(cx+38,y+6),(cx+19,y+36),(cx,y+46),(cx-19,y+36)]),0.05,5,1.9,a=.1,b=.1)
  L([(cx-56,y+13),(cx-29,y+53),(cx,y+66),(cx+29,y+53),(cx+56,y+13)],2.2,.03,.03);L([(cx,y+66),(cx+1,y+110),(cx,y+150)],2.6,.03,.5)
  top=body.difference(Polygon([(cx-200,y+h-86),(cx+200,y+h-86),(cx+200,y+h+40),(cx-200,y+h+40)]))
  for x0,x1,n,s in((-62,-104,5,1),(-42,-66,4,1),(-20,-24,3,1),(24,26,4,-1),(46,70,5,-1),(66,108,6,-1)): k.fold([(cx+x0,y+130+abs(x0)),(cx+(x0*.7+x1*.3),y+290),(cx+x1,y+h-70)],3.2,n,6.5,s,reg=top)
  for x0,x1 in((-82,-118),(-50,-82),(-30,-44),(8,4),(36,48),(56,88),(80,122)): k.fold([(cx+x1,y+h-84),(cx+(x0+x1)/2,y+h-150),(cx+x0,y+h-240)],2.4,2,6,1 if x0<0 else -1,reg=top)
  k.hatch(top.intersection(Polygon([(cx+78,y+80),(cx+102,y+60),(cx+92,y+180),(cx+110,y+340),(cx+140,y+h-80),(cx+112,y+h-80),(cx+82,y+320)])),1.5,5,1.4,a=.2,b=.4,short=.4)
  # faixa de renda da barra
  up=lambda o:[(cx+(x-cx)*(1-o*.0011),yy-o) for x,yy in hem]
  for o,w in((14,2),(62,2.2),(70,1.8)): L(up(o),w,.02,.02)
  Z=k.spline(up(38));ix=np.linspace(6,len(Z)-7,15).astype(int)
  for j,i in enumerate(ix):
    x,yy=Z[i]
    if j%2: k.cross(x,yy+1,26,1.8)
    else:
      q=[(x,yy-13),(x+8,yy),(x,yy+13),(x-8,yy)];[k.line([q[c],q[(c+1)%4]],1.7,.05,.05,amp=.2) for c in range(4)]
# ---------- 3 cíngulo
def cincture(cx,y):
  def rope(P,w=15,closed=False):
    X=k.spline(P,closed,step=3);T=np.gradient(X,axis=0);N=np.c_[-T[:,1],T[:,0]]/np.maximum(np.linalg.norm(T,axis=1),1e-6)[:,None]
    A=X+N*w/2;B=X-N*w/2;k.fill(np.r_[A,B[::-1]]);k.raw(A,3,.01,.01,amp=.5);k.raw(B,3,.01,.01,amp=.5)
    for i in range(2,len(X)-5,4):
      j=min(i+4,len(X)-1);p=A[i];q=B[j];c=(p+q)/2+T[i]/np.linalg.norm(T[i])*2;k.raw(k.spline([p,c,q],step=2),2.4,.05,.05,amp=.1)
  def tassel(x,y,t=0):
    c,s_=math.cos(t),math.sin(t);R=lambda P:[(x+a*c-b*s_,y+a*s_+b*c) for a,b in P]
    k.shape([R([(-9,0),(-15,14),(-12,30)]),R([(-12,30),(0,34),(12,30)]),R([(12,30),(15,14),(9,0)]),R([(9,0),(0,-4),(-9,0)])],3.2);k.line(R([(-13,12),(0,17),(14,12)]),2,.05,.05);k.line(R([(-12,30),(0,35),(12,30)]),4,.05,.05)
    g=k.shape([R([(-12,32),(-20,66),(-24,104)]),R([(-24,104),(-12,110),(0,105),(12,111),(25,104)]),R([(25,104),(20,66),(12,32)]),R([(12,32),(0,35),(-12,32)])],3)
    for u in np.linspace(-.9,.9,11): k.line(R([(u*11,35),(u*18,70),(u*23,105+k.r.normal(0,2))]),2.1 if u>0 else 1.6,.1,.1,amp=.5)
  # volta da cintura
  rope([(cx+6,y+92),(cx-120,y+92),(cx-226,y+62),(cx-206,y+22),(cx-90,y+2),(cx+60,y+0),(cx+196,y+18),(cx+228,y+58),(cx+130,y+90),(cx+6,y+92)])
  rope([(cx-6,y+84),(cx-34,y+126),(cx-50,y+166),(cx-46,y+186)]);rope([(cx+10,y+84),(cx+40,y+116),(cx+60,y+140),(cx+62,y+152)])
  tassel(cx-46,y+186,.03);tassel(cx+62,y+152,-.04)
  # nó
  rope([(cx-24,y+74),(cx-2,y+66),(cx+26,y+78),(cx+24,y+102),(cx-2,y+110),(cx-26,y+98)],16);rope([(cx-20,y+104),(cx+2,y+88),(cx+22,y+74)],15)
# ---------- 4 estola
def stole(cx,y):
  h=346
  out=[[(cx-52,y+h),(cx-46,y+240),(cx-52,y+130),(cx-62,y+70)],[(cx-62,y+70),(cx-52,y+16),(cx,y-6),(cx+52,y+16),(cx+62,y+70)],[(cx+62,y+70),(cx+52,y+130),(cx+46,y+240),(cx+52,y+h)]]
  # parte de trás do pescoço
  NK=[[(cx-104,y+82),(cx-103,y+58),(cx-84,y+14),(cx-44,y-12),(cx,y-20),(cx+44,y-12),(cx+84,y+14),(cx+103,y+58),(cx+104,y+82)],[(cx+104,y+82),(cx+42,y+86)],[(cx+42,y+86),(cx+42,y+68),(cx+30,y+46),(cx,y+36),(cx-30,y+46),(cx-42,y+68),(cx-42,y+86)],[(cx-42,y+86),(cx-104,y+82)]]
  bk=k.shape(NK,5,draw=False);[k.line(NK[i],5,.01,.01,amp=.9) for i in(0,2)]
  k.hatch(bk.intersection(Polygon([(cx-70,y-30),(cx+70,y-30),(cx+44,y+60),(cx-44,y+60)])),1.57,6.5,1.6,a=.1,b=.5,short=.5)
  k.cross(cx,y+9,34,2.2)
  for m in(0,1):
    f=(lambda P:mir(P,cx)) if m else (lambda P:P)
    g=k.shape([f([(cx-104,y+82),(cx-112,y+170),(cx-120,y+290),(cx-138,y+h)]),f([(cx-138,y+h),(cx-90,y+h+4),(cx-44,y+h)]),f([(cx-44,y+h),(cx-42,y+290),(cx-40,y+170),(cx-44,y+88)])],5) if False else None
    A=f([(cx-104,y+76),(cx-108,y+170),(cx-114,y+290),(cx-128,y+h)]);B=f([(cx-128,y+h),(cx-84,y+h+5),(cx-38,y+h)]);C=f([(cx-38,y+h),(cx-38,y+290),(cx-39,y+170),(cx-42,y+78)])
    P=[k.spline(q) for q in(A,B,C)];poly=np.concatenate(P);k.fill(poly)
    for q in P: k.raw(q,5,.02,.02,tip=.8)
    g=Polygon(poly).buffer(0)
    for o in(9,): k.line(f([(cx-94,y+100),(cx-98,y+170),(cx-104,y+290),(cx-115,y+h-14)]),1.9,.05,.02);k.line(f([(cx-51,y+100),(cx-47,y+170),(cx-49,y+290),(cx-50,y+h-14)]),1.9,.05,.02)
    X=lambda t:(cx-81 if not m else cx+81)
    k.cross((cx-82) if not m else (cx+82),y+h-74,64,3)
    for d in(18,28,): k.line(f([(cx-118,y+h-d),(cx-84,y+h-d+4),(cx-48,y+h-d)]),1.9,.03,.03)
    sh=f([(cx-62,y+100),(cx-44,y+100),(cx-44,y+h-120),(cx-66,y+h-130)]) if not m else [(cx+84,y+96),(cx+104,y+96),(cx+118,y+h-110),(cx+88,y+h-120)]
    k.hatch(g.intersection(Polygon(sh)),1.55,5.5,1.5,a=.2,b=.5,short=.6)
    # franja
    x0,x1=(cx-126,cx-40) if not m else (cx+40,cx+126)
    for x in np.arange(x0,x1,5.2): k.line([(x,y+h+5),(x+k.r.normal(0,1.2),y+h+18),(x+(x-(cx-82 if not m else cx+82))*.06+k.r.normal(0,1.5),y+h+34)],2.2,.05,.35,amp=.4)
# ---------- 5 casula
def chasuble(cx,y):
  h=560
  R=[(cx+50,y+8),(cx+116,y+32),(cx+196,y+96),(cx+250,y+190),(cx+276,y+300),(cx+284,y+392)]
  Bm=[(cx+284,y+392),(cx+262,y+430),(cx+226,y+452),(cx+190,y+492),(cx+146,y+508),(cx+104,y+540),(cx+52,y+546),(cx,y+562)]
  g=k.shape([mir(R,cx),mir(Bm,cx),Bm[::-1],R[::-1],[(cx+50,y+8),(cx+28,y+46),(cx,y+62),(cx-28,y+46),(cx-50,y+8)]],5.8)
  k.shape([[(cx-50,y+8),(cx,y-12),(cx+50,y+8)],[(cx+50,y+8),(cx+28,y+46),(cx,y+62),(cx-28,y+46),(cx-50,y+8)]],4.2)
  k.hatch(Polygon([(cx-44,y+8),(cx,y-7),(cx+44,y+8),(cx+25,y+42),(cx,y+56),(cx-25,y+42)]),.04,5,2.1,a=.05,b=.05)
  L([(cx-62,y+12),(cx-34,y+56),(cx,y+75),(cx+34,y+56),(cx+62,y+12)],2.6,.03,.03)
  for m in(0,1):
    f=(lambda P:mir(P,cx)) if m else (lambda P:P);s=1 if m else -1;N=m
    k.fold(f([(cx-120,y+58),(cx-186,y+170),(cx-222,y+300),(cx-226,y+448)]),3.8,5+2*N,7,s,reg=g,fade=.6)
    k.fold(f([(cx-92,y+62),(cx-134,y+190),(cx-150,y+330),(cx-146,y+504)]),3.6,5+2*N,7,s,reg=g,fade=.6)
    k.fold(f([(cx-76,y+100),(cx-88,y+220),(cx-96,y+360),(cx-54,y+100+444)][:3]+[(cx-100,y+536)]) if False else f([(cx-66,y+140),(cx-82,y+260),(cx-90,y+390),(cx-62,y+542)][:3]),2.8,3+N,7,s,reg=g)
    k.fold(f([(cx-168,y+92),(cx-226,y+190),(cx-256,y+300),(cx-262,y+424)]),3.2,4+2*N,6.5,s,reg=g,fade=.6)
    for x,yy,l,d_ in((262,430,150,8),(190,490,170,10),(104,538,170,8),(226,452,110,-6),(146,508,120,-6),(54,546,110,-4)): k.fold(f([(cx-x,y+yy),(cx-x+d_*.4,y+yy-l*.55),(cx-x+d_,y+yy-l)]),2.6,3,5.5,-s,reg=g)
    # bainha virada, com o avesso em sombra nos recuos
    for p in([(cx-262,y+430),(cx-244,y+438),(cx-226,y+452)],[(cx-190,y+492),(cx-168,y+498),(cx-146,y+508)],[(cx-104,y+540),(cx-78,y+542),(cx-54,y+546)]):
      a_,b_,c_=[np.array(q) for q in f(p)]
      for t in np.linspace(.12,.88,6): q=a_*(1-t)+c_*t;k.line([(q[0],q[1]-1),(q[0]+(-1 if m else 1)*2,q[1]-12-10*math.sin(t*3.1))],1.9,.05,.6,amp=.2)
  k.hatch(g.intersection(Polygon([(cx+206,y+110),(cx+300,y+180),(cx+300,y+400),(cx+262,y+420),(cx+262,y+300),(cx+236,y+200)])),1.33,5.5,1.5,a=.2,b=.5,short=.5)
  k.hatch(g.intersection(Polygon([(cx+230,y+160),(cx+300,y+200),(cx+300,y+400),(cx+268,y+410),(cx+262,y+290)])),.75,8,1.3,a=.2,b=.4,short=.3)
  # galão em Y
  k.shape([[(cx-30,y+150),(cx-28,y+300),(cx-31,y+552)],[(cx-31,y+552),(cx,y+562),(cx+31,y+552)],[(cx+31,y+552),(cx+28,y+300),(cx+30,y+150)],[(cx+30,y+150),(cx+84,y+90),(cx+134,y+44)],[(cx+134,y+44),(cx+112,y+31),(cx+92,y+23)],[(cx+92,y+23),(cx+46,y+76),(cx,y+112)],[(cx,y+112),(cx-46,y+76),(cx-92,y+23)],[(cx-92,y+23),(cx-112,y+31),(cx-134,y+44)],[(cx-134,y+44),(cx-84,y+90),(cx-30,y+150)]],4.2)
  for P in([(cx-21,y+156),(cx-20,y+300),(cx-22,y+546)],[(cx+21,y+156),(cx+20,y+300),(cx+22,y+546)]): L(P,1.8,.03,.03)
  for m in(0,1):
    f=(lambda P:mir(P,cx)) if m else (lambda P:P)
    k.line(f([(cx-124,y+40),(cx-76,y+86),(cx-21,y+148)]),1.8,.05,.05);k.line(f([(cx-102,y+28),(cx-52,y+82),(cx-3,y+122)]),1.8,.05,.05)
    for t in np.linspace(.12,.84,7):
      a=np.array([cx-113,y+34])*(1-t)+np.array([cx-14,y+134])*t;d=9;q=f([(a[0],a[1]-d),(a[0]+d,a[1]),(a[0],a[1]+d),(a[0]-d,a[1])]);[k.line([q[i],q[(i+1)%4]],1.7,.05,.05,amp=.2) for i in range(4)]
  for yy in np.arange(y+178,y+545,33):
    if y+190<yy<y+352: continue
    q=[(cx,yy-13),(cx+13,yy),(cx,yy+13),(cx-13,yy)];[k.line([q[j],q[(j+1)%4]],2,.05,.05,amp=.3) for j in range(4)]
    k.line([(cx-5,yy),(cx+5,yy)],2,.2,.2,amp=.1);k.line([(cx,yy-5),(cx,yy+5)],2,.2,.2,amp=.1)
  c=k.cross(cx,y+264,126,3.6,arm=44);k.hatch(c.intersection(Polygon([(cx+2,y+200),(cx+50,y+200),(cx+50,y+350),(cx+2,y+350)])),1.3,5,1.3,a=.1,b=.4)
if __name__=='__main__':
  frame();amice(460,104);alb(460,380);cincture(460,1000);stole(460,1336);chasuble(460,1776)
  open('v.svg','w').write(k.svg());print(len(k.svg())//1024,'KB')
