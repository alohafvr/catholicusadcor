# o latim de cada versículo é mesmo o da referência?
import sys;sys.path.insert(0,'/tmp/reg')
import base as b,json,glob,re,collections
INV={v:k for k,v in b.NAME['la'].items()}
bad=collections.OrderedDict();n=0;C=json.load(open('mass/data/la/core.json'));C=C.get('blocks',C);M={}
def mon(m):
  if m not in M:M[m]=json.load(open(f'mass/data/la/{m}.json'))
  return M[m]
def chk(tag,m,R):
  global n
  for g in [R]+(R.get('alt') or []):
    for h in g['b']:
      mm='20'+h[:2]+'-'+h[2:4] if len(h)>9 else m
      x=mon(mm)['blocks'].get(h) or C.get(h)
      if x['sec'] not in('word','gospel'): continue
      bk=None
      for i,r in x['rows']:
        if r['k']=='ref': bk=re.sub(r' \d+(?:,.*)?$','',re.split(r' \d+,',r['t'])[0]).strip();ref=r['t']
        if r['k']=='txt' and bk and re.match(r'\d+:\d+$',r.get('v') or '') and bk in INV:
          c,v=map(int,r['v'].split(':'));w=b.latv(INV[bk],c,v);n+=1
          t=b._txt(r)
          if w and not b._ok(t,w): bad.setdefault((bk,r['v'],t[:40]),(tag,ref,w[:40]))
for f in sorted(glob.glob('mass/data/la/20*.json')):
  m=f[-12:-5]
  for d,r in mon(m)['days'].items(): chk(d,m,r['OF'])
for f in glob.glob('mass/reg/*/la.json'):
  for d,x in json.load(open(f)).items(): chk(f.split('/')[2]+d,d[:7],x['r'])
print(n,len(bad))
for k,v in list(bad.items())[:60]: print(k,v)
