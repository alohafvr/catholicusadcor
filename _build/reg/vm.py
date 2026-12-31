import sys;sys.path.insert(0,'/tmp')
from lib import *
import re,collections
def allblocks(l):
  o={}
  for f in sorted(x for x in glob.glob(f'{B}{l}/*.json') if not x.endswith('/d.json')):
    j=json.load(open(f));o.update(j if 'core' in f else j['blocks'])
  return o
AB={l:allblocks(l) for l in LG}
# hash de bloco difere por língua: alinhar por dia
VM={l:{} for l in LG}  # (livro la,cap,vers)->texto
d=D.date(2026,1,1);done=set();books=collections.Counter()
while d.year<2029:
  s=str(d);d+=D.timedelta(1)
  for f in('OF','BYZ'):
    G={l:groups(l,s,f) for l in LG}
    for gi,g in enumerate(G['la']):
      for bi,h in enumerate(g['b']):
        if h in done: continue
        done.add(h)
        a=blk('la',s,h)
        if not a: continue
        bk=None
        for i,x in a['rows']:
          if x['k']=='ref': bk=re.sub(r' \d+(?:,.*)?$','',re.split(r' \d+,',x['t'])[0]).strip();books[bk]+=1
          if x['k']=='txt' and x.get('v') and bk:
            for l in LG:
              y=dict(blk(l,s,G[l][gi]['b'][bi])['rows']).get(i)
              if y and y['k']=='txt':
                k=(bk,x['v']);t=txt(y)
                if len(t)>len(VM[l].get(k,'')): VM[l][k]=t   # versão mais completa do versículo
if __name__=='__main__':
  print(books.most_common(120)); print({l:len(VM[l]) for l in LG})
