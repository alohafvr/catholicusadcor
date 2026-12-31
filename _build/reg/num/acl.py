import sys;sys.path.insert(0,'/tmp')
from lib import *
import re,collections
os.chdir('/home/claude/catholicusadcor')
def norm(t):
    import unicodedata
    t=unicodedata.normalize('NFD',t.lower().replace('æ','ae').replace('œ','oe').replace('j','i'));return re.sub(r'[^a-z]','',t)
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
AC={}   # (la hash) -> dict
for s,H in items():
    for bi,h in enumerate(H['la']):
        b=blk('la',s,h)
        if not b or b['sec']!='word': continue
        R=dict(b['rows'])
        if 'cclamatio' not in str(R.get(0)): continue
        v=[(i,x) for i,x in sorted(R.items()) if x['k']=='txt' and x.get('v')]
        if not v: continue
        k=tuple((x['v'],txt(x)) for i,x in v)
        e=AC.setdefault(k,{'idx':[i for i,_ in v],'H':{l:set() for l in LG},'d':set()})
        for l in LG: e['H'][l].add((s[:7],H[l][bi]))
        e['d'].add(s)
if __name__=='__main__':
    TM={l:json.load(open(f'_build/i18n/{l}/tm.json')) for l in('tl','hr','uk')}
    print(len(AC))
    W=['si ergo videritis','et ait: Ecce ego','Caro enim mea','ut omnis qui credit in ipsum','Et statim circumspic','ut Deus, Domini','et a Jesu Christo','in qua et vocavit','Verumtamen existimo','Manifestata est autem','Ideo et nos gratias','Quod autem in bonam','Et ecce homo erat in Jerusalem','Et quædam mulier','et dixit eis: Quoniam sic','ut omnes unum','quoniam quidem Deus','ut sitis sine','nos autem prædicamus','Et qui præibant','Dicit ei Jesus: Tanto','Et ego dico tibi','Adhuc eo loquente','Propter quod abjicientes','Et pax Christi']
    for w in W:
        hit=[k for k in AC if any(norm(t).startswith(norm(w)) for v,t in k)]
        print('\n@@',w,len(hit))
        done=set()
        for k in hit:
            for j,(v,t) in enumerate(k):
                if t in done: continue
                done.add(t);print(' ',v,'LA',t)
                for l in LG[1:]:
                    m,h=sorted(AC[k]['H'][l])[0];B=blk(l,m+'-01',h);r=dict(B['rows']).get(AC[k]['idx'][j]);print('    ',l,txt(r) if r else None)
                for l in TM: 
                    if t in TM[l]: print('    ',l,TM[l][t])
