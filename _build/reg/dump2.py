import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
  from build import *
SMALL=['2027-01-21','2027-08-27','2027-09-13','2028-02-23','2028-06-01','2028-06-05','2028-09-23','2028-01-24','2027-06-21','2027-06-28','2027-09-30','2027-09-20','2027-06-01','2027-12-13','2027-01-28','2028-11-17']
KEEP=r'Timothy and Titus|Barnabas|Martha|Beheading|Passion of Saint John|Sorrows|Guardian Angels|Immaculate Heart|Mother of the Church|Joachim|Rosary|Presentation of the Blessed'
def need(dl):
  L=[]
  for ds in dl:
    k,R=fer(D.date.fromisoformat(ds))
    for r in(R[0],R[1],R[4]):
      p=parse_en(r)
      for c,v in expand(*p[:2]):
        kk=(NAME['la'][p[0]],f'{c}:{v}')
        if (p[0],c,v) in VM_SKIP or (p[0],c,v) in L: continue
        if any(kk not in VM[l] for l in LG) and latv(p[0],c,v): L.append((p[0],c,v))
  return L
A=need(SMALL)
json.dump(A,open('/tmp/reg/miss_memA.json','w'))
REST=[]
for d in days(D.date(2027,1,1)):
  ds=str(d);o=cal('en',ds[:7])[ds]['OF']
  if o[1].startswith('Memorial') and not re.search(KEEP,o[0]) and not lent(d) and ds not in SMALL: REST.append(ds)
Bx=[x for x in need(REST) if x not in A];json.dump(Bx,open('/tmp/reg/miss_memB.json','w'))
print(len(A),len(Bx))
for i,(b,c,v) in enumerate(A): print(i,b,f'{c}:{v}',latv(b,c,v))
