"""forma ordinária em português: 'por todos' na consagração do cálice (uso litúrgico do Brasil e de Portugal); EF e bizantino ficam 'por muitos'"""
import json,glob
n=0
for f in sorted(glob.glob('mass/data/pt/*.json')):
  x=json.load(open(f));ch=0
  for b in x.get('blocks',x).values():
    if isinstance(b,dict) and b.get('sec')=='eucharist':
      for i,r in b['rows']:
        if r['k']=='conse' and 'POR VÓS E POR MUITOS' in r['t']: r['t']=r['t'].replace('POR VÓS E POR MUITOS','POR VÓS E POR TODOS');ch+=1
  if ch: json.dump(x,open(f,'w'),ensure_ascii=False,separators=(',',':'));n+=ch
print('por todos:',n)
