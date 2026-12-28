# integridade: blocos existentes, alinhamento entre línguas, q válido
import json,glob
LG='la pt en es it fr de pl'.split();bad=0;n=0;qmis=0
F={}
def mon(l,m):
  if (l,m) not in F:F[l,m]=json.load(open(f'mass/data/{l}/{m}.json'))
  return F[l,m]
C={l:(lambda x:x.get('blocks',x))(json.load(open(f'mass/data/{l}/core.json'))) for l in LG}
def blk(l,h):
  if len(h)>9: return mon(l,'20'+h[:2]+'-'+h[2:4])['blocks'].get(h)
  return C[l].get(h)
def rec(tag,rs):
  global bad,n,qmis
  G={l:[r]+(r.get('alt') or []) for l,r in rs.items()}
  for gi in range(len(G['la'])):
    ks=[len(G[l][gi]['b']) for l in LG]
    if len(set(ks))>1: bad+=1;print('nb',tag,ks)
    for bi in range(ks[0]):
      B=[blk(l,G[l][gi]['b'][bi]) for l in LG];n+=1
      if any(b is None for b in B): bad+=1;print('falta bloco',tag,gi,bi,[l for l,b in zip(LG,B) if b is None])
      elif len({b['sec'] for b in B})>1: bad+=1;print('sec',tag,bi)
    q=[sorted((G[l][gi].get('q')or{}).items()) for l in LG]
    if len({tuple(k for k,_ in x) for x in q})>1: bad+=1;print('q',tag)
    for bi,_ in q[0]:
      if blk('la',G['la'][gi]['b'][int(bi)])['sec']!='word': bad+=1;print('q sec',tag)
for m in sorted({f[-12:-5] for f in glob.glob('mass/data/pt/20*.json')}):
  for d in mon('pt',m)['days']: rec(d,{l:mon(l,m)['days'][d]['OF'] for l in LG})
for c in 'BR PT US DE AT CH FR IT ES MX PL'.split():
  X={l:json.load(open(f'mass/reg/{c}/{l}.json')) for l in LG}
  for d in X['pt']: rec(c+d,{l:X[l][d]['r'] for l in LG})
print(n,'blocos; erros',bad)
