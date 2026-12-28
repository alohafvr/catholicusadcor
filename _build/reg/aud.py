import json,glob,collections,re,difflib
LG='pt en es it fr de pl'.split()
norm=lambda t:re.sub(r'\W+','',re.sub(r'<[^>]+>','',t or '')).lower()
tx=lambda x:''.join(s['t'] for s in x['s']) if x.get('s') else x.get('t','')
C={l:(lambda x:x.get('blocks',x))(json.load(open(f'mass/data/{l}/core.json'))) for l in ['la']+LG}
MM={}
def mon(l,m):
  if (l,m) not in MM: MM[l,m]=json.load(open(f'mass/data/{l}/{m}.json'))
  return MM[l,m]
def blk(l,h,m):
  if len(h)>9: m='20'+h[:2]+'-'+h[2:4]
  return mon(l,m)['blocks'].get(h) or C[l].get(h)
occ={l:collections.defaultdict(lambda:collections.defaultdict(set)) for l in LG}
rev={l:collections.defaultdict(lambda:collections.defaultdict(set)) for l in LG}
def rec(tag,m,R):
  G={l:[R[l]]+(R[l].get('alt') or []) for l in R}
  for gi,g in enumerate(G['la']):
    for bi,h in enumerate(g['b']):
      a=blk('la',h,m)
      if not a or a['sec'] not in('word','gospel'): continue
      la=dict(a['rows']);ref=next((x['t'] for i,x in a['rows'] if x['k']=='ref'),'')
      for l in LG:
        o=blk(l,G[l][gi]['b'][bi],m)
        if not o: continue
        for i,x in o['rows']:
          if x['k']!='txt' or not x.get('v') or i not in la: continue
          p,q=norm(tx(la[i])),norm(tx(x))
          if len(p)>20 and len(q)>20:
            occ[l][q][p].add((tag,ref,x['v']));rev[l][p][q].add((tag,ref,x['v']))
for m in sorted({f[-12:-5] for f in glob.glob('mass/data/pt/20*.json')}):
  for d,r in mon('la',m)['days'].items():
    for f in r:
      pass
      rec(f+' '+d,m,{l:mon(l,m)['days'][d][f] for l in ['la']+LG})
for c in 'BR PT US DE AT CH FR IT ES MX PL'.split():
  X={l:json.load(open(f'mass/reg/{c}/{l}.json')) for l in ['la']+LG}
  for d in X['la']: rec(c+' '+d,d[:7],{l:X[l][d]['r'] for l in ['la']+LG})
sim=lambda a,b:difflib.SequenceMatcher(None,a[:140],b[:140],autojunk=False).ratio()
bad=[]
for l in LG:
  for t,A in occ[l].items():
    if len(A)<2: continue
    ks=sorted(A,key=lambda a:-len(A[a]))
    for a in ks[1:]:
      if sim(ks[0],a)<0.5 and ks[0][:15] not in a and a[:15] not in ks[0]: bad.append((l,t[:60],ks[0][:45],sorted(A[ks[0]])[:2],a[:45],sorted(A[a])[:4],len(A[a])))
print('mesma tradução, latim diferente:',len(bad))
for x in bad[:40]: print(x)
b2=[]
for l in LG:
  for p,Q in rev[l].items():
    if len(Q)<2: continue
    ks=sorted(Q,key=lambda q:-len(Q[q]))
    for q in ks[1:]:
      if sim(ks[0],q)<0.3 and ks[0][:12] not in q and q[:12] not in ks[0]: b2.append((l,p[:40],ks[0][:50],sorted(Q[ks[0]])[:1],q[:50],sorted(Q[q])[:3],len(Q[q])))
print('mesmo latim, tradução muito diferente:',len(b2))
for x in b2[:60]: print(x)
