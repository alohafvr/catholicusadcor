import sys;sys.path.insert(0,'/tmp')
from fix2 import *
sq=lambda t:re.sub(r'\s+',' ',t)
FN={sq(k) for k in FX};M={l:{} for l in LG};d=D.date(2026,1,1)
while d.year<2029:
    s=str(d);d+=D.timedelta(1);G={l:groups(l,s,'OF') for l in LG}
    for gi,g in enumerate(G['en']):
        for bi,h in enumerate(g['b']):
            b=blk('en',s,h)
            if not b or b['sec']!='gospel': continue
            r=[sq(x['t']) for i,x in b['rows'] if x['k']=='ref']
            if not r or r[0] not in FN: continue
            for l in LG:
                B=blk(l,s,G[l][gi]['b'][bi]);rf=[x['t'] for i,x in B['rows'] if x['k']=='ref'][0]
                M[l][sq(rf)]=[(x['v'],txt(x)) for i,x in sorted(B['rows']) if x['k']=='txt' and x.get('v')]
print(list(M['en']))
n=collections.Counter()
def walk(o,l,f):
    ch=0
    if isinstance(o,dict):
        if 'ref' in o and 'v' in o and isinstance(o['v'],list) and sq(str(o['ref'])) in M[l]:
            old=o['v'];new=M[l][sq(o['ref'])]
            colon=any(':' in str(a[0]) for a in old);c0=new[0][0].split(':')[0]
            nv=[[v if colon and v.split(':')[0]!=c0 else v.split(':')[1],t] for v,t in new]
            if nv!=old:
                if n['ex',l]<2 and l=='en': print(f,o['ref'],[a[0] for a in old],'=>',[a[0] for a in nv]);n['ex',l]+=1
                o['v']=nv;ch=1
        for v in o.values(): ch|=walk(v,l,f)
    elif isinstance(o,list):
        for v in o: ch|=walk(v,l,f)
    return ch
for l in LG:
    for f in sorted(glob.glob(f'lectio/data/{l}/*.json'))+sorted(glob.glob(f'mass/reg/*/{l}.json')):
        s=open(f,encoding='utf8').read();j=json.loads(s)
        if f.startswith('mass/reg'):
            c=0
            for x in j.values():
                if x.get('l'): c|=walk(x['l'],l,f)
        else: c=walk(j,l,f)
        if c:
            sep=(',',':') if '": ' not in s[:200] else (', ',': ')
            assert json.dumps(json.loads(s),ensure_ascii=False,separators=sep)==s.rstrip('\n'),f
            open(f,'w',encoding='utf8').write(json.dumps(j,ensure_ascii=False,separators=sep)+('\n' if s.endswith('\n') else ''));n[l]+=1
print({k:v for k,v in n.items() if isinstance(k,str)})
