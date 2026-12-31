import sys;sys.path.insert(0,'/tmp')
from fix import *
L11=LG+['tl','hr','uk']
def allb(l):
    o={}
    for f in glob.glob(f'mass/data/{l}/*.json'):
        if f.endswith('/d.json'): continue
        j=json.load(open(f));o.update(j if 'core' in f else j['blocks'])
    return o
BANK={l:{} for l in LG}
def fill():
    d=D.date(2026,1,1);done=set()
    src=[]
    while d.year<2029:
        s=str(d);d+=D.timedelta(1)
        G={l:groups(l,s,'OF') for l in LG}
        for gi,g in enumerate(G['la']):
            for bi,h in enumerate(g['b']):
                if h in done: continue
                done.add(h);src.append((s,{l:G[l][gi]['b'][bi] for l in LG}))
        for f in('EF',):
            G={l:groups(l,s,f) for l in LG}
            for gi,g in enumerate(G['la']):
                for bi,h in enumerate(g['b']):
                    if h in done: continue
                    done.add(h)
                    try: src.append((s,{l:G[l][gi]['b'][bi] for l in LG}))
                    except IndexError: pass
    for s,H in src:
        a=blk('la',s,H['la'])
        if not a: continue
        ra={i:x for i,x in a['rows'] if x['k']=='txt' and x.get('v')}
        if not ra: continue
        for l in LG:
            b=blk(l,s,H[l])
            if not b: continue
            rb=dict(b['rows'])
            for i,x in ra.items():
                y=rb.get(i)
                if y and y['k']=='txt': BANK[l].setdefault(norm(txt(x)),txt(y))
fill()
TM={l:json.load(open(f'_build/i18n/{l}/tm.json')) for l in('tl','hr','uk')}
TMN={l:{norm(k):v for k,v in TM[l].items()} for l in TM}
if __name__=='__main__':
    miss=collections.OrderedDict()
    for k,L in F.items():
        bk=re.match(r'^((?:\d )?[A-Za-z]+)',k)[1]
        for lab,vs in L:
            for t in lat(bk,vs):
                n=norm(t);m=[l for l in LG if n not in BANK[l]]
                if m: miss[n]=(k,lab,vs,t,m)
    print(len(miss))
    for n,(k,lab,vs,t,m) in miss.items(): print(k,lab,vs,m if len(m)<8 else 'todas','|',t)
