from base import *
miss=collections.Counter();ex={}
d0=D.date(2026,1,1);done=set()
while d0.year<2029:
  s=str(d0);d0+=D.timedelta(1)
  for g in groups('en',s,'OF'):
    for h in g['b']:
      if h in done: continue
      done.add(h);b=blk('en',s,h)
      if not b or b['sec'] not in('word','gospel'): continue
      rf=[x['t'] for i,x in b['rows'] if x['k']=='ref']
      if not rf: continue
      vs={x['v'] for i,x in b['rows'] if x['k']=='txt' and x.get('v')}
      r=re.sub(r' (\d+), ',r' \1:',rf[0],count=1);r=re.sub(r'(\d[a-z]*)\. (?=\d)',r'\1, ',r);r=re.sub(r'; (\d+), ',r'; \1:',r);r=re.sub(r' – (\d+), ',r'-\1:',r)
      p=parse_en(r)
      if p is None or p[1] is None:
        miss['noparse']+=1;ex.setdefault('noparse',[]).append((s,rf[0],sorted(vs)[:3]));continue
      try: e=expand(*p[:2])
      except KeyError as x: ex.setdefault('livro',[]).append((s,rf[0]));continue
      for c,v in e:
        if f'{c}:{v}' not in vs: miss[p[0],c,v]+=1;ex.setdefault((p[0],c,v),(s,rf[0]))
print(len(miss))
for k,n in miss.most_common(200):
  if k!='noparse': print(k,n,ex[k],(latv(*k) or '')[:90])
print(ex.get('noparse'));print(ex.get('livro'))
