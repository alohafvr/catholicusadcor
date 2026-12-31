import sys;sys.path.insert(0,'/tmp')
from fix2 import *
import bank
from bank import BANK,TMN,TM
import subprocess
NB='\u00a0'
def fr(t): return re.sub(r' ([;:!?»])',NB+r'\1',t).replace('« ','«'+NB)
need=json.load(open('/tmp/need11.json'));NEW={l:{} for l in LG}
for ln in open('/tmp/v7.txt',encoding='utf8'):
    p=ln.rstrip('\n').split('|');la_=need[int(p[0])][0]
    for l,t in zip(LG[1:],p[1:]): NEW[l][norm(la_)]=fr(t) if l=='fr' else t
    NEW['la'][norm(la_)]=la_
def text(l,la_):
    n=norm(la_)
    if n in NEW[l]: return NEW[l][n]   # recortes e versículos novos
    return BANK[l][n]
T2={}
for ln in open('/tmp/v2.txt',encoding='utf8'):
    p=ln.rstrip('\n').split('|');la_=need[int(p[0])][0]
    for l,t in zip(('tl','hr','uk'),p[1:]): T2.setdefault(l,{})[la_]=t
def cap(t): return t[:1].upper()+t[1:]
sq=lambda t:re.sub(r'\s+',' ',t)
FN={re.sub(r'\s+',' ',k):(k,v) for k,v in FX.items()}
ADDTM={l:dict(T2.get(l,{})) for l in('tl','hr','uk')}
def rows_for(l,k):
    o=[]
    for lab,vs in FX[k]:
        la_=latin(k,lab,vs);ts=[text(l,t) for t in la_]
        if l=='la': ts=[BANK['la'].get(norm(t),t) if norm(t) in BANK['la'] else NEW['la'].get(norm(t),t) for t in la_]
        o.append((lab,' '.join(x.strip() for x in ts)))
        if l=='la' and len(la_)>1:   # versículos unidos: a tradução é a soma
            for m in('tl','hr','uk'):
                q=[TMN[m].get(norm(t)) for t in la_]
                if all(q): ADDTM[m][' '.join(x.strip() for x in ts)]=' '.join(q)
    return o
# blocos a trocar: por dia, com o índice igual nas 8 línguas
def run(dry=False):
    seen={};d=D.date(2026,1,1);cnt=collections.Counter();cap_=0
    REG=[(c,json.load(open(f'mass/reg/{c}/en.json')),{l:json.load(open(f'mass/reg/{c}/{l}.json')) for l in LG}) for c in sorted(os.listdir('mass/reg'))]
    def items():
        d=D.date(2026,1,1)
        while d.year<2029:
            s=str(d);d+=D.timedelta(1)
            G={l:groups(l,s,'OF') for l in LG}
            for gi in range(len(G['en'])): yield s,{l:G[l][gi]['b'] for l in LG}
        for c,e,A in REG:
            for s in e:
                R={l:[A[l][s]['r']]+(A[l][s]['r'].get('alt') or []) for l in LG}
                for gi in range(len(R['en'])): yield s,{l:R[l][gi]['b'] for l in LG}
    touched=set()
    for s,H in items():
        for bi,h in enumerate(H['en']):
            b=blk('en',s,h)
            if not b or b['sec'] not in('word','gospel'): continue
            refs=[sq(x['t']) for i,x in b['rows'] if x['k']=='ref']
            hit=[r for r in refs if r in FN]
            if not hit: continue
            assert len(refs)==1,(s,refs)
            k=FN[hit[0]][0]
            for l in LG:
                hh=H[l][bi]
                if (l,hh) in touched: continue
                touched.add((l,hh));B=blk(l,s,hh);R=dict(B['rows'])
                vi=[i for i,x in sorted(R.items()) if x['k']=='txt' and x.get('v')]
                a,z=vi[0],vi[-1];assert vi==[i for i in range(a,z+1) if i in R],(l,k,vi)
                w=R[a].get('w','');new=rows_for(l,k);dl=len(new)-(z-a+1)
                rows=[[i,x] for i,x in sorted(R.items()) if i<a]
                for j,(lab,t) in enumerate(new): rows.append([a+j,{'k':'txt','w':w,'v':lab,'s':[{'t':t,'r':False}]}])
                rows+=[[i+dl,x] for i,x in sorted(R.items()) if i>z]
                B['rows']=rows;B['n']+=dl;cnt[k]+=1
    print(sum(cnt.values()),len(cnt),[k for k in FX if not cnt[k]])
    return cnt
if __name__=='__main__':
    run()
    for (l,m),j in __import__('lib')._c.items():
        json.dump(j,open(f'mass/data/{l}/{m}.json','w'),ensure_ascii=False,separators=(',',':'))
    for l in('tl','hr','uk'):
        t=json.load(open(f'_build/i18n/{l}/tm.json'));n=0
        for k,v in ADDTM[l].items():
            if k not in t: t[k]=v;n+=1
        json.dump(dict(sorted(t.items())),open(f'_build/i18n/{l}/tm.json','w'),ensure_ascii=False,indent=0);print(l,'+',n)
