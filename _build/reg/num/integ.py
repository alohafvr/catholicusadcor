import sys;sys.path.insert(0,'/tmp')
from lib import *
import re
os.chdir('/home/claude/catholicusadcor')
bad=0;low=set()
def items():
    d=D.date(2026,1,1)
    while d.year<2029:
        s=str(d);d+=D.timedelta(1);G={l:groups(l,s,'OF') for l in LG}
        for gi in range(len(G['en'])): yield s,{l:G[l][gi]['b'] for l in LG}
    for c in sorted(os.listdir('mass/reg')):
        A={l:json.load(open(f'mass/reg/{c}/{l}.json')) for l in LG}
        for s in A['en']:
            R={l:[A[l][s]['r']]+(A[l][s]['r'].get('alt') or []) for l in LG}
            for gi in range(len(R['en'])): yield s,{l:R[l][gi]['b'] for l in LG}
seen=set();empt=0
for s,H in items():
    for bi in range(len(H['en'])):
        t=tuple(H[l][bi] for l in LG)
        if t in seen: continue
        seen.add(t);B={l:blk(l,s,H[l][bi]) for l in LG}
        if any(b is None for b in B.values()): print('falta bloco',s,t);bad+=1;continue
        if B['la']['sec'] not in('word','gospel'): continue
        vi={l:tuple((i,x.get('v')) for i,x in b['rows'] if x['k']=='txt' and x.get('v')) for l,b in B.items()}
        if len({b['n'] for b in B.values()})>1 or len(set(vi.values()))>1: bad+=1;print('desalinhado',s,{l:(b['n'],[v for i,v in vi[l]]) for l,b in B.items()})
        for l,b in B.items():
            for i,x in b['rows']:
                if i>=b['n']: print('idx>=n',l,s)
                if x['k']=='txt' and not txt(x).strip(): print('vazio',l,s)
            R=dict(b['rows'])
            if 'cclam' in str(R.get(0)) or 'clamação' in str(R.get(0)) or 'Ruf vor' in str(R.get(0)):
                v=[txt(x) for i,x in sorted(b['rows']) if x['k']=='txt' and x.get('v')]
                if v and (v[0][0].islower() or v[-1][-1] in ',;:'): low.add((l,v[0][:60],v[-1][-30:]))
print('blocos',len(seen),'com problema',bad);[print(x) for x in sorted(low)[:30]]
