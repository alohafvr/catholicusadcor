"""Copia para a Lectio Divina o Evangelho (texto, versículos, referência e título do dia) que está na Missa.
Assim uma correção feita em mass/data chega também em lectio/data. Chamado pelo ver.py.
Uso: python3 _build/lectio_sync.py [-n]   (-n só mostra o que mudaria)"""
import json,glob,os,re,sys,difflib,collections
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
LANGS='la en pt es it fr de pl'.split()
# cântico evangélico cantado como salmo responsorial: não é o Evangelho do dia; saem também os comentários dele
NOTG={'403.2','404.1','417.0','418.0'}
sp=lambda s:re.sub(r'[ \t\n]+',' ',s).strip()
dg=lambda s:re.findall(r'\d+',s)
def load(l):
    B=json.load(open(f'{ROOT}/mass/data/{l}/core.json'));D={}
    for f in sorted(glob.glob(f'{ROOT}/mass/data/{l}/20??-??.json')):
        j=json.load(open(f));B.update(j['blocks']);D.update(j['days'])
    return B,D
def parts(g,B):
    """[referência, [[versículo, texto]...], seção] de cada leitura com referência"""
    out=[]
    for b in g['b']:
        cur=None
        for i,o in B[b]['rows']:
            k=o['k']
            if k=='ref': cur=[o['t'],[],B[b].get('sec')];out.append(cur)
            elif k in('head','sub'): cur=None
            elif k=='txt' and cur is not None:
                if o.get('w'):
                    if cur[1]: cur=None
                else: cur[1].append([o.get('v','').split(':')[-1],sp(' '.join(s['t'] for s in o['s'] if not s.get('r')))])
    return [s for s in out if s[1]]
def one(l,log=None):
    B,D=load(l);n=0;st=collections.Counter()
    for f in sorted(glob.glob(f'{ROOT}/lectio/data/{l}/20*.json')):
        raw=open(f,encoding='utf-8').read();j=json.loads(raw);o=json.dumps(j,ensure_ascii=False);d=os.path.basename(f)[:10]
        for form,x in j.items():
            m=D.get(d,{}).get(form)
            if not m: continue
            for k in('title','sub','color'):
                if k in x.get('m',{}) and m['meta'].get(k) is not None: x['m'][k]=m['meta'][k]
            S=parts(m,B);used=set();keep=[];gone=False
            for g in x.get('g',[]):
                c=[q for q,s in enumerate(S) if dg(s[0])==dg(g['ref'])]
                new=[q for q in c if q not in used]
                if c and not new: gone=True;st[form,'repetido']+=1;continue      # o mesmo Evangelho duas vezes
                if not c: keep.append(g);st[form,'fica como está']+=1;(log is not None and log.append((l,d,form,g['ref'],[s[0] for s in S if s[2]=='gospel'])));continue
                old=' '.join(v[1] for v in g['v'])[:400]
                q=max(new,key=lambda q:(S[q][2]=='gospel',len(' '.join(v[1] for v in S[q][1]))>250,difflib.SequenceMatcher(None,old,' '.join(v[1] for v in S[q][1])[:400]).ratio()))
                s=S[q];used.add(q);tx=' '.join(v[1] for v in s[1])
                if s[2] not in('gospel',) and (form=='OF' or len(tx)<600) and any(z[2]=='gospel' for z in S): gone=True;st[form,'não é Evangelho']+=1;(log is not None and log.append((l,d,form,'SAI',s[0],tx[:50])));continue
                g['ref']=s[0];g['v']=[list(v) for v in s[1]];keep.append(g)
            x['g']=keep
            if gone and form=='OF': x['x']=[c for c in x['x'] if c['id'] not in NOTG]
        if json.dumps(j,ensure_ascii=False)!=o:
            n+=1
            if '-n' not in sys.argv: open(f,'w',encoding='utf-8').write(json.dumps(j,ensure_ascii=False,separators=(',',':') if '": ' not in raw[:200] else (', ',': ')))
    return n,dict(st)
def run(log=None): return {l:one(l,log) for l in LANGS}
if __name__=='__main__':
    lg=[]
    for l,r in run(lg).items(): print(l,r)
    if '-v' in sys.argv:
        for x in lg: print('  ',x)
