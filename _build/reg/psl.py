import json,glob,re,collections
L={}
def core(l):return json.load(open(f'mass/data/{l}/core.json'))
idx=collections.OrderedDict()
def scan(l='pt'):
  C=core(l);CB=C.get('blocks',C)
  for f in sorted(glob.glob(f'mass/data/{l}/202[78]-*.json')):
    M=json.load(open(f));B={**CB,**M['blocks']}
    G[f[-12:-5]]=M['blocks'];
    for d,r in M['days'].items(): yield d,r['OF'],'base'
G={}
def rec_iter(l):
  yield from scan(l)
  for f in sorted(glob.glob('mass/reg/*/'+l+'.json')):
    for d,x in json.load(open(f)).items(): yield d,x['r'],f.split('/')[2]
def block(h,l,C):
  if len(h)>9:
    ym='20'+h[:2]+'-'+h[2:4]
    if ym not in G:G[ym]=json.load(open(f'mass/data/{l}/{ym}.json'))['blocks']
    if h in G[ym]:return G[ym][h]
  return C.get(h)
if __name__=='__main__':
  C=core('pt');C=C.get('blocks',C)
  out=collections.OrderedDict()
  for d,r,src in list(rec_iter('pt')):
    import datetime
    sub=r['meta'].get('sub') or ''
    big=datetime.date.fromisoformat(d).weekday()==6 or re.match('Solen|Festa',sub) 
    for g in [dict(b=r['b'],meta=r['meta'],m=r.get('m'))]+list(r.get('alt') or []):
      for h in g['b']:
        b=block(h,'pt',C)
        if not b: continue
        if b['sec']!='word' and b['sec']!='psalm': continue
        hd=dict(b['rows']).get(0,{}).get('t','');
        if 'almo' not in hd and 'ântico' not in hd: continue
        ref=dict(b['rows']).get(1,{}).get('t','')
        k=(ref);o=out.setdefault(k,{'big':0,'d':[], 'h':set()});o['h'].add(h);o['big']|=bool(big)
        if big or len(o['d'])<2:o['d'].append((d,src,(g.get('meta')or r['meta']).get('title','')[:38]))
  print(len(out),sum(o['big'] for o in out.values()))
  json.dump({k:{'big':int(o['big']),'d':o['d'],'h':sorted(o['h'])} for k,o in out.items()},open('/tmp/reg/psalms.json','w'),ensure_ascii=False)
