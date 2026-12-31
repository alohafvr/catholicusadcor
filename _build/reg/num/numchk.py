import sys;sys.path.insert(0,'/tmp')
from lib import *
import re,csv,collections,subprocess
os.chdir('/home/claude/catholicusadcor')
def words(t): return set(re.sub(r'(eth|est|ing|ed|s)$','',w) for w in re.findall(r"[a-z]+",t.lower()) if len(w)>3)
def sim(a,b):
    a,b=words(a),words(b);return len(a&b)/max(1,min(len(a),len(b))) if a and b else 0
A={}
for f in('ASV','KJVA'):
    t=open(f'/tmp/ext/{f}.csv',encoding='utf8') if os.path.exists(f'/tmp/ext/{f}.csv') else None
    if t is None: continue
    for r in csv.reader(t):
        if len(r)==4:
            b=re.sub(r'^III ','3 ',r[0]);b=re.sub(r'^II ','2 ',b);b=re.sub(r'^I ','1 ',b);b={'Psalms':'Psalm','Song of Solomon':'Song of Songs','Revelation of John':'Revelation'}.get(b,b)
            if r[2].isdigit(): A.setdefault((b,int(r[1]),int(r[2])),r[3])
if __name__=='__main__':
    seen={};use=collections.defaultdict(list);d=D.date(2026,1,1)
    while d.year<2029:
        s=str(d);d+=D.timedelta(1)
        for g in groups('en',s,'OF'):
            for h in g['b']:
                b=blk('en',s,h)
                if b['sec'] not in('word','gospel'): continue
                bk=None
                for i,x in sorted(b['rows']):
                    if x['k']=='ref':
                        m=re.match(r'^(.*?) \d+',x['t']);bk=m[1] if m else None
                    if x['k']=='txt' and x.get('v') and bk:
                        m=re.match(r'^(\d+):(\d+)',x['v'])
                        if m: k=(bk,int(m[1]),int(m[2]));seen.setdefault(k,txt(x));use[k].append((s,h))
    print(len(seen));nob=collections.Counter(k[0] for k in seen if not any(a[0]==k[0] for a in A));print('sem comparação',nob)
    bad=collections.defaultdict(list)
    for (b,c,v),t in seen.items():
        s0=sim(t,A.get((b,c,v),''));n=[(sim(t,A.get((b,c,v+j),'')),j) for j in(-3,-2,-1,1,2,3)];m=max(n)
        if m[0]>s0+0.2: bad[b,c].append((v,m[1],round(s0,2),round(m[0],2)))
    for k in sorted(bad): print(k,sorted(bad[k]))
