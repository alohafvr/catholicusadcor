"""refrões do salmo: grava 'q' = {índice do bloco: refrão} em cada formulário (base 2026-12-28 em diante e países)"""
import json,glob,re,collections,sys
sys.path.insert(0,'/tmp/reg')
from refr_map import D,O
LG='la pt en es it fr de pl'.split();R={}
for l in open('/tmp/reg/refr.txt'):
  p=l.rstrip('\n').split('|');R[p[0]]=dict(zip(LG,p[1:]))
P=json.load(open('/tmp/reg/psalms.json'));IX={k:i for i,k in enumerate(P)}
IX['Salmo 89']=348
J=json.load
X={'Salmo 78, 1-2. 34-35. 36-37. 38': 'p78_7', 'Salmo 89, 2-3. 6-7. 16-17': 'p89_2', 'Tobias 13, 2. 6efgh. 7. 8': 'tb13', 'Salmo 105, 1. 5. 8-9. 24-25. 26-27': 'p105_8', 'Salmo 106, 6-7ab. 13-14. 21-22. 23': 'p106_4', 'Salmo 66, 1-3a. 5. 8. 16-17': 'p66_9', 'Salmo 146, 5-6ab. 6c-7. 8-9a. 9bc-10': 'p146_1', 'Salmo 128, 1b-2. 3. 4. 5': 'p128_4', 'Salmo 102, 16-18. 19-21. 29. 22-23': 'p102_17', 'Jonas 2, 3. 4. 5. 8': 'jn2_7', 'Salmo 82, 3-4. 6-7': 'p82_8', 'Salmo 119, 89. 90. 91. 130. 135. 175': 'p119_89', 'Salmo 19, 2-3. 4-5ab': 'p19_2', 'Daniel 3, 62. 63. 64. 65. 66. 67': 'dn3_59', 'Salmo 119, 33. 34. 35. 36. 37. 40': 'p119_33', 'Salmo 69, 5. 8-10. 14': 'p69_14', 'Salmo 119, 29. 72. 89. 101. 104. 163': 'p119_105', 'Salmo 88, 10bc-11. 12-13. 14-15': 'p88_3'}
used=collections.Counter();miss=collections.defaultdict(list);log=[]
C={};M={}
def core(l):
  if l not in C:
    x=J(open(f'mass/data/{l}/core.json'));C[l]=x.get('blocks',x)
  return C[l]
def blk(h,l):
  if len(h)>9:
    k=(l,'20'+h[:2]+'-'+h[2:4])
    if k not in M:M[k]=J(open(f'mass/data/{l}/{k[1]}.json'))['blocks']
    if h in M[k]:return M[k][h]
  return core(l).get(h)
PSX=[]  # por (src,data,grupo): {bi:id}
SEL={}
def plan(d,g,src):
  out={}
  for bi,h in enumerate(g['b']):
    b=blk(h,'pt')
    if not b or b['sec']!='word':continue
    r=dict(b['rows']);t=r.get(1,{}).get('t','');hd=r.get(0,{}).get('t','')
    if 'almo' not in hd and 'ântico' not in hd:continue
    if t in X: out[str(bi)]=X[t];used[X[t]]+=1;log.append((d,src,t,X[t]));continue
    if t not in IX: miss['ref nova '+t].append((src,d));continue
    i=IX[t];rid=O.get((i,d),D.get(i,''))
    if rid and rid in R: out[str(bi)]=rid;used[rid]+=1;log.append((d,src,t,rid))
    else: miss[f'{i} {t}'].append((src,d))
  return out
dump=lambda o,f:json.dump(o,open(f,'w'),ensure_ascii=False,separators=(',',':'))
def groups(rec): return [rec]+(rec.get('alt') or [])
# base
for f in sorted(glob.glob('mass/data/pt/202[678]-*.json')):
  ym=f[-12:-5]
  if ym<'2026-12':continue
  pt=J(open(f));PL={}
  for d,r in pt['days'].items():
    if d<'2026-12-28':continue
    PL[d]=[plan(d,g,'base') for g in groups(r['OF'])]
  for l in LG:
    fl=f'mass/data/{l}/{ym}.json';x=J(open(fl))
    for d,ps in PL.items():
      for g,q in zip(groups(x['days'][d]['OF']),ps):
        g.pop('q',None)
        if q:g['q']={k:R[v][l] for k,v in q.items()}
    dump(x,fl)
for f in sorted(glob.glob('mass/reg/*/pt.json')):
  c=f.split('/')[2];pt=J(open(f));PL={d:[plan(d,g,c) for g in groups(x['r'])] for d,x in pt.items()}
  for l in LG:
    fl=f'mass/reg/{c}/{l}.json';x=J(open(fl))
    for d,ps in PL.items():
      for g,q in zip(groups(x[d]['r']),ps):
        g.pop('q',None)
        if q:g['q']={k:R[v][l] for k,v in q.items()}
    dump(x,fl)
print('com refrão',len(log),'sem',sum(map(len,miss.values())));
for k,v in miss.items(): print(' ',k,v[:4],len(v))
print('não usados',[k for k in R if not used[k]]);print('ids sem texto',{v for v in list(D.values())+list(O.values()) if v and v not in R})
json.dump(log,open('/tmp/reg/refr_log.json','w'),ensure_ascii=False)
