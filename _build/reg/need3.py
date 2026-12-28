from need2 import *
from spec import *
NEED={}
def add(tag,r):
  for f in r:
    if not f: continue
    p=parse_en(f)
    if not p or p[1] is None: print('??',tag,f);continue
    for c,v in expand(p[0],p[1]):
      kk=(NAME['la'][p[0]],f'{c}:{v}') if p[0]!='Judith' else ('Iudith',f'{c}:{v}')
      if any(kk not in VM[l] for l in LG): NEED.setdefault((p[0],c,v),set()).add(tag)
NAME['la'].setdefault('Judith','Iudith');NAME['la'].setdefault('Esther','Esther')
for k,r in RD.items():
  if r: add(k,r)
NT_=[NT['DayAfterEpiphany'+w] for w in DOW[:6]]
for i,r in enumerate(NT_): add('epif',[r[f] for f in('first_reading','responsorial_psalm','gospel_acclamation','gospel')])
print('próprias',len(NEED));print(collections.Counter(b for b,_,_ in NEED));
a=len(NEED)
# férias descobertas
F=[]
for y in(2027,2028):
  E=EAS[y];asc=E+D.timedelta(39);cc=E+D.timedelta(60)
  F+= [asc,cc,D.date(y,6,29),D.date(y,11,1),D.date(y,5,14),D.date(y,5,31),D.date(y,11,17)]
F+=[D.date(2028,8,15),D.date(2027,5,3),D.date(2028,5,3),D.date(2027,8,23),D.date(2028,8,23)]
for d in F:
  k,r=ferial(d);print(d,k,(r or {}).get('first_reading'))
  if r: add('fer'+str(d),[r[f] for f in('first_reading','responsorial_psalm','gospel_acclamation','gospel')])
print('com férias',len(NEED)-a)
for t in sorted({x for s in NEED.values() for x in s}): print(t,[f'{b} {c}:{v}' for (b,c,v),s in sorted(NEED.items()) if t in s])
