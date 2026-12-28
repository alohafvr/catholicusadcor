import io,contextlib,sys as S
with contextlib.redirect_stdout(io.StringIO()):
  from need4 import *
miss=[]
def coll(r):
  for f in('first_reading','responsorial_psalm','gospel_acclamation','gospel'):
    if not r.get(f): continue
    p=parse_en(r[f])
    if not p or p[1] is None: print('??',r[f]);continue
    for c,v in expand(p[0],p[1]):
      kk=(NAME['la'][p[0]],f'{c}:{v}')
      if any(kk not in VM[l] for l in LG) and (p[0],c,v) not in miss: miss.append((p[0],c,v))
if __name__=='__main__':
  if S.argv[1]=='reg': L=sorted(NEED)
  else:
    for d,t,k,r in MEM: coll(r)
    L=[x for x in miss if x not in NEED]
  json.dump(L,open(f'/tmp/reg/miss_{S.argv[1]}.json','w'))
  a,b=int(S.argv[2]),int(S.argv[3])
  for i,(bk,c,v) in enumerate(L):
    if a<=i<b: print(i,bk,f'{c}:{v}',latv(bk,c,v))
