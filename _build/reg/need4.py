import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
  from need3 import *
KEEP=r'Timothy and Titus|Barnabas|Martha|Passion of Saint John|Sorrows|Guardian Angels|Immaculate Heart|Mother of the Church|Joachim|Rosary|Presentation of the Blessed'
C={}
for y in(2027,2028):
  for m in range(1,13): C.update(json.load(open(f'mass/cal/en/{y}-{m:02d}.json')))
MEM=[]
for d,v in sorted(C.items()):
  o=v['OF']
  if not o[1].startswith('Memorial') or re.search(KEEP,o[0]): continue
  k,r=ferial(D.date.fromisoformat(d))
  if r and 'year_a' in r:
    sy='year_c' if d>='2027-11-28' and d<'2028-12-03' else 'year_b';r=r[sy]
  MEM.append((d,o[0],k,r))
if __name__=='__main__':
  seen=set()
  for d,t,k,r in MEM:
    ms=[]
    for f in('first_reading','responsorial_psalm','gospel_acclamation','gospel'):
      if not r.get(f): continue
      p=parse_en(r[f])
      if not p or p[1] is None: print('??',d,f,r[f]);continue
      for c,v in expand(p[0],p[1]):
        kk=(NAME['la'][p[0]],f'{c}:{v}')
        if any(kk not in VM[l] for l in LG): ms.append((p[0],c,v))
    n=[x for x in ms if x not in seen];seen|=set(ms)
    if n: print(d,t[:30],k,r['first_reading'],'|',r['responsorial_psalm'],'|',len(n))
  print(len(seen), sum(1 for x in seen if x in NEED))
