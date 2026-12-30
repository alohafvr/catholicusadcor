from ink import *
def mir(P,c): return [(2*c-x,y) for x,y in P]
def mini(col,seed):
  k=Ink(260,250,seed);cx,y=130,18;f=.40
  p=lambda P:[(cx+a*f,y+b*f) for a,b in P]
  R=[(50,8),(116,32),(196,96),(250,190),(276,300),(284,392)];B=[(284,392),(262,430),(226,452),(190,492),(146,508),(104,540),(52,546),(0,560)]
  m=lambda P:[(-a,b) for a,b in P]
  V=[(50,8),(26,50),(0,66),(-26,50),(-50,8)]
  segs=[p(m(R)),p(m(B)),p(B[::-1]),p(R[::-1]),p(V)]
  g=k.shape(segs,5,draw=False)
  # cor um pouco fora do registro, como gravura pintada à mão
  X=np.concatenate([k.spline(q) for q in segs])+np.array([3.5,3]);k.fill(X,col)
  k.shape([p([(-50,8),(0,-12),(50,8)]),p(V)],2.6);k.hatch(Polygon(p([(-42,8),(0,-6),(42,8),(22,44),(0,58),(-22,44)])),.04,4.2,1.7,a=.05,b=.05)
  for q in segs[:4]: k.raw(k.spline(q),4,.02,.02,tip=.8)
  dark=INK
  for s in(1,-1):
    h=(lambda P:P) if s==1 else m
    for P,n in(([(130,70),(188,180),(222,310),(226,446)],3),([(92,120),(130,220),(146,340),(146,500)],3),([(196,130),(244,230),(264,330),(262,420)],2),([(66,300),(72,420),(60,540)],2)): k.fold(p(h(P)),2.6,n,5,1 if s==1 else -1,reg=g,hw=1.4)
    k.line(p(h([(134,44),(84,92),(30,152),(29,300),(31,550)])),2.6,.03,.03);k.line(p(h([(92,23),(46,78),(0,114)])),2.6,.03,.03)
  c=[(-9,-40),(9,-40),(9,-10),(36,-10),(36,8),(9,8),(9,62),(-9,62),(-9,8),(-36,8),(-36,-10),(-9,-10)];q=p([(a,b+268) for a,b in c]);k.fill(np.array(q),'#FFF6EC')
  for i in range(12): k.line([q[i],q[(i+1)%12]],2.2,.05,.05,amp=.2)
  return k.svg().replace(f'<rect width="100%" height="100%" fill="{PAPER}"/>','')
for n,c in(('white','#FFFFFF'),('red','#CF4A48'),('green','#6E9E74'),('violet','#9378B4'),('rose','#EDB4BE')): open(f'm-{n}.svg','w').write(mini(c,3))
