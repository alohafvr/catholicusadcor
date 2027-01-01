"""Atualiza mass/cal/<língua>/AAAA-MM.json (nome, classe, cor e Evangelho de cada dia, usados no resumo da home,
no calendário e nas páginas das festas) a partir de mass/data. Chamado pelo ver.py.
Uso: python3 _build/cal.py [-n]   (-n só conta)"""
import json,glob,os,re,sys
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
LANGS='la en pt es it fr de pl'.split()
def one(l):
    B=json.load(open(f'{ROOT}/mass/data/{l}/core.json'));D={}
    for f in glob.glob(f'{ROOT}/mass/data/{l}/20??-??.json'):
        j=json.load(open(f));B.update(j['blocks']);D.update(j['days'])
    n=0;rf=0
    for f in sorted(glob.glob(f'{ROOT}/mass/cal/{l}/20??-??.json')):
        raw=open(f,encoding='utf-8').read();C=json.loads(raw)
        for d,x in C.items():
            for form,v in x.items():
                m=D.get(d,{}).get(form)
                if not m: continue
                v[0],v[1],v[2]=m['meta']['title'],m['meta'].get('sub') or '',m['meta']['color']
                if form=='EF':
                    r=[]
                    for b in m['b']:
                        if B[b].get('sec')=='gospel':
                            for i,o in B[b]['rows']:
                                if o['k']=='ref' and o['t'] not in r: r.append(o['t'])
                    if r and len(v)>3 and v[3]!=r: v[3]=r;rf+=1
        t=json.dumps(C,ensure_ascii=False,separators=(',',':'))
        if t!=raw:
            n+=1
            if '-n' not in sys.argv: open(f,'w',encoding='utf-8').write(t)
    return n,rf
def run(): return {l:one(l) for l in LANGS}
if __name__=='__main__': print(run())
