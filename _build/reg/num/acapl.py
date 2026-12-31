import sys;sys.path.insert(0,'/tmp')
from acl import *
NB='\u00a0'
def fr(t): return re.sub(r' ([;:!?»])',NB+r'\1',t).replace('« ','«'+NB)
TMF={l:json.load(open(f'_build/i18n/{l}/tm.json')) for l in('tl','hr','uk')}
L11=LG+['tl','hr','uk']
HAND={};cur=None
for ln in open('/tmp/acc11.txt',encoding='utf8'):
    ln=ln.rstrip('\n')
    if ln.startswith('#'): cur=ln[1:];HAND[cur]={}
    elif ln:
        l,t=ln.split('|',1);HAND[cur][l]=[x.strip() for x in t.split('‖')]
LAB={'si ergo videritis':['6:63','6:68'],'et ait: Ecce ego':['3:9','6:68'],'ut omnis qui credit in ipsum':['3:14-15'],'Ego sum panis vivus':['6:51']}
COL1=['At ille dixit: Quinimmo','Deinde dicit Thom','Deinde dicit discipulo','Dic ad eos','Dicebat ergo Jesus ad eos','Dicit ei Jesus: Ego sum via','Dicit mater','Dixit autem Maria','Dixit autem eis Jesus: Ego sum panis','Dixit ei Jesus: Ego sum resurrectio','Dixit ei Jesus: Quia vidisti','Et dixerunt ad invicem','Et ingressus angelus','Exinde cœpit','In illo tempore respondens','Iterum ergo locutus','Media autem nocte','Respondit Jesus, et dixit ei','Respondit ei Nathana','dicentes: Benedictus','et ait illis','et dicens: Quoniam','et dixit eis Jesus: Venite','ut adimpleretur']
COL2=['Accepit autem omnes timor','Qui respondens dixit: Scriptum est','sicut scriptum est in libro']
LAST=['Nihil horum timeas','Ait enim','ipsum solum manet','Expurgate vetus']
st=lambda t,L:any(norm(t).startswith(norm(w)) for w in L)
def cut(t,n):
    for _ in range(n):
        i=t.find(':');assert i>=0,t;t=t[i+1:].strip(' '+NB)
    return t
def sents(t): return [x for x in re.split(r'(?<=[.!?])\s+',t) if x]
def cap(t): return t[:1].upper()+t[1:]
def endp(t): return re.sub(r'[\s'+NB+r']*[,;:]$','.',t) if re.search(r'[,;:]$',t) else (t if re.search(r'[.!?»)”"’]$',t) else t+'.')
BAD=[]
def new(l,k,old):
    """k: textos latinos; old: textos na língua l -> novos"""
    a=k[0];o=list(old)
    hk=next((h for h in HAND if h[0]!='2' and norm(a).startswith(norm(h))),None)
    if len(k)==2 and norm(a).startswith(norm('et a Jesu Christo')): hk='2et a Jesu Christo'
    if len(k)==2 and norm(a).startswith(norm('Dicit ei Jesus: Ego sum via')): hk='2Dicit ei Jesus: Ego sum via'
    if hk:
        n=HAND[hk][l];assert len(n)==len(o),(hk,l)
        o=[cap(cut(x,1)) if y=='@colon' else (fr(y) if l=='fr' else y) for x,y in zip(o,n)]
    elif st(a,COL1):
        try: o[0]=cut(o[0],1)
        except AssertionError: BAD.append((l,a[:40],o[0][:90]));return None
        if norm(a).startswith('dixitautemmaria'): o[0]=sents(o[0])[0]
        if norm(a).startswith(norm('Dixit ei Jesus: Ego sum resurrectio')): o[1]=' '.join(sents(o[1])[:-1])
    elif st(a,COL2):
        try: o[0]=cut(o[0],1 if norm(a).startswith('accepitautem') and l not in('la','en','fr','tl') else 2)
        except AssertionError: BAD.append((l,a[:40],o[0][:120]));return None
    elif st(a,LAST): o[0]=sents(o[0])[-1]
    if l=='la': o[0]=re.sub(r'^(Quoniam impletum|Quia propheta)',lambda m:{'Quoniam impletum':'Impletum','Quia propheta':'Propheta'}[m[1]],o[0])
    o[0]=cap(o[0]);o[-1]=endp(o[-1]);return o
def lab(k,v):
    a=k[0]
    for h,L in LAB.items():
        if norm(a).startswith(norm(h)) and len(L)==len(v): return L
    return v
if __name__=='__main__':
    dry='dry' in sys.argv;chg=0;add={l:{} for l in TMF};out=[]
    for k,e in sorted(AC.items(),key=lambda x:x[0][0][1]):
        T=[t for v,t in k];V=[v for v,t in k];nl=lab(T,V);R={}
        for l in LG:
            for h in sorted({h for m,h in e['H'][l]}):
                m=min(m for m,q in e['H'][l] if q==h)
                B=blk(l,m+'-01',h);D_=dict(B['rows']);old=[txt(D_[i]) for i in e['idx']]
                n=new(l,T,old)
                if n is None: continue
                R[l]=(old,n)
                if not dry and (n!=old or nl!=V):
                    for i,x,v in zip(e['idx'],n,nl): D_[i]['s']=[{'t':x,'r':False}];D_[i]['v']=v
                    chg+=1
        for l in TMF:
            old=[TMF[l].get(t) for t in T]
            hand=any(norm(T[0]).startswith(norm(h)) for h in HAND if h[0]!='2') or (len(T)==2 and norm(T[0]).startswith(norm('Dicit ei Jesus: Ego sum via')))
            if not all(old) and not hand: continue
            n=new(l,T,[o or '' for o in old]) if not(not all(old) and '@colon' in str([HAND[h].get(l) for h in HAND if h=='2Dicit ei Jesus: Ego sum via']) and len(T)==2 and norm(T[0]).startswith(norm('Dicit ei Jesus: Ego sum via'))) else None
            if n is None: continue
            R[l]=(old,n)
            for a,b in zip(R['la'][1],n):
                if a not in TMF[l]: add[l][a]=b
        if R.get('la') and R['la'][0]!=R['la'][1]:
            out.append((T[0][:50],{l:' ‖ '.join(R[l][1]) for l in R},not any(norm(T[0]).startswith(norm(h.lstrip('2'))) for h in HAND)))
    print('mudam',len(out),'BAD',len(BAD));[print('  ',b) for b in BAD]
    if dry:
        for a,r,auto in out:
            if auto: print('\n##',a);[print('   ',l,t[:170]) for l,t in r.items()]
    else:
        import lib
        for (l,m),j in lib._c.items(): json.dump(j,open(f'mass/data/{l}/{m}.json','w'),ensure_ascii=False,separators=(',',':'))
        for l in TMF:
            t=TMF[l];t.update(add[l]);json.dump(dict(sorted(t.items())),open(f'_build/i18n/{l}/tm.json','w'),ensure_ascii=False,indent=0);print(l,'+',len(add[l]))
        print('blocos',chg)
