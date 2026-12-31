import os,sys,hashlib,copy
sys.path.insert(0,'/tmp/reg')
from base import *
import lib
from need2 import ferial,EAS,DOW,adv1
from spec import *
from names import NM,CO,C as CC,GD
from titles2 import fix as fixt
os.chdir('/home/claude/catholicusadcor')
CAL={}
def cal(l,ym):
  if (l,ym) not in CAL: CAL[l,ym]=json.load(open(f'mass/cal/{l}/{ym}.json'))
  return CAL[l,ym]
CL=['pt','en','es','it','fr','de','pl']
D1,D2=D.date(2026,1,1),D.date(2028,12,31)
def days(a=D1,b=D2):
  while a<=b: yield a;a+=D.timedelta(1)
# ---------- 0. traduções novas no mapa de versículos
def addtr(tag):
  L=json.load(open(f'/tmp/reg/miss_{tag}.json'))
  for l in LG[1:]:
    p=f'/tmp/reg/tr/{tag}_{l}.txt'
    if not os.path.exists(p): continue
    for ln in open(p):
      ln=ln.rstrip('\n')
      if not ln: continue
      i,t=ln.split('|',1);i=int(i)
      if i>=len(L): continue
      b,c,v=L[i]
      if b=='Judith': continue
      k=(NAME['la'][b],f'{c}:{v}');VM[l].setdefault(k,t.strip());VM['la'].setdefault(k,latv(b,c,v))
if os.path.exists('/tmp/reg/miss_reg.json'): addtr('reg')
for f in sorted(glob.glob('/tmp/reg/miss_mem*.json')): addtr(os.path.basename(f)[5:-5])
JU={l:{int(a):b for a,b in (x.rstrip('\n').split('|',1) for x in open(f'/tmp/reg/tr/reg_{l}.txt') if x.strip())} for l in LG[1:]}
JU['la']={50:'Benedicta es tu, filia, a Domino Deo excelso, præ omnibus mulieribus super terram.',51:'Benedictus Dominus, qui creavit cælum et terram, qui te direxit in vulnera capitis principis inimicorum nostrorum;',120:'quia hodie nomen tuum ita magnificavit, ut non recedat laus tua de ore hominum, qui memores fuerint virtutis Domini in æternum.'}
JN={'la':'Iudith','pt':'Judite','en':'Judith','es':'Judit','it':'Giuditta','fr':'Judith','de':'Judit','pl':'Księga Judyty'}
P1={'la':'Laudate Dominum, omnes gentes; laudate eum, omnes populi.','pt':'Louvai o Senhor, todas as nações; louvai-o, todos os povos.','en':'O praise the Lord, all you nations: praise him, all you people.','es':'Alabad al Señor, todas las naciones; alabadlo, todos los pueblos.','it':'Lodate il Signore, genti tutte; lodatelo, popoli tutti.','fr':'Louez le Seigneur, toutes les nations ; louez-le, tous les peuples.','de':'Lobt den Herrn, alle Völker; lobt ihn, alle Nationen.','pl':'Chwalcie Pana, wszystkie narody; wysławiajcie Go, wszystkie ludy.'}
A13={'la':'Laudate, pueri, Dominum; laudate nomen Domini.','pt':'Louvai, servos, o Senhor; louvai o nome do Senhor.','en':'Praise the Lord, you children: praise the name of the Lord.','es':'Alabad, siervos, al Señor; alabad el nombre del Señor.','it':'Lodate, servi, il Signore; lodate il nome del Signore.','fr':'Louez, enfants, le Seigneur ; louez le nom du Seigneur.','de':'Lobt, ihr Kinder, den Herrn; lobt den Namen des Herrn.','pl':'Chwalcie, słudzy, Pana; chwalcie imię Pana.'}
for l in LG: VM[l].setdefault(('Psalmus','117:1'),P1[l]);VM[l].setdefault(('Psalmus','113:1'),A13[l])
#ajuste_la
VM['la'][NAME['la']['Sirach'],'51:1']='Confitebor tibi, Domine rex, et collaudabo te Deum salvatorem meum.'
VM['la'][NAME['la']['Numbers'],'24:17']='Videbo eum, sed non modo: intuebor illum, sed non prope. Orietur stella ex Jacob, et consurget virga de Israël.'
VM['la'][NAME['la']['Psalm'],'16:1']='Conserva me, Domine, quoniam speravi in te.'
VM['la'][NAME['la']['Revelation'],'12:12']='Propterea lætamini cæli, et qui habitatis in eis.'
VM_SKIP={('Psalm',72,1),('Psalm',100,1)}
# ---------- blocos
def H(b): return hashlib.md5(json.dumps(b,ensure_ascii=False,sort_keys=True).encode()).hexdigest()[:9]
def put_block(l,ym,b):
  h=ym[2:4]+ym[5:7]+H(b);load(l,ym)['blocks'].setdefault(h,b);return h
SMP={}
def sample(l):
  """textos fixos por língua, tirados dos blocos existentes"""
  if l in SMP: return SMP[l]
  s={}
  r=groups(l,'2027-12-08','OF')[0]
  B=[blk(l,'2027-12-08',h) for h in r['b']]
  w=[b for b in B if b['sec']=='word']
  s['h1'],s['hp'],s['h2'],s['ha']=[dict(b['rows'])[0]['t'] for b in w]
  R=dict(w[0]['rows']);n=w[0]['n'];s['src'],s['e1'],s['e2']=R[n-3],R[n-2],R[n-1]
  s['al']=dict(w[3]['rows'])[1]
  q=[blk(l,'2027-03-04',h) for h in groups(l,'2027-03-04','OF')[0]['b']]
  s['lent']=dict([b for b in q if b['sec']=='word'][2]['rows'])[1]
  s['gos']={}
  for d in days(D.date(2027,1,11),D.date(2027,12,31)):
    ds=str(d)
    for hh in groups(l,ds,'OF')[0]['b']:
      b=blk(l,ds,hh)
      if b['sec']=='gospel' and b['n']>8 and any(x['k']=='ref' for i,x in b['rows']):
        G=dict(b['rows']);en=[x['t'] for i,x in blk('en',ds,groups('en',ds,'OF')[0]['b'][groups(l,ds,'OF')[0]['b'].index(hh)])['rows'] if x['k']=='ref'][0]
        ev=en.split(' ')[0]
        if ev in('Matthew','Mark','Luke','John') and ev not in s['gos'] and G[4]['k']=='txt':
          s['gos'][ev]=[G[0],G[1],G[2],G[4],G[5],G[b['n']-2],G[b['n']-1]]
    if len(s['gos'])==4: break
  SMP[l]=s;return s
def fmt(l,en):
  en=en.split('|')[0].strip()
  m=re.match(r'^(?:Cf\.? )?((?:[1-3] )?[A-Z][A-Za-z ]*?) (\d.*)$',en);bk,r=m[1],m[2]
  nm=JN[l] if bk=='Judith' else NAME[l][bk]
  r=r.replace(' and ',', ').replace('–','-').replace('—','-')
  r=re.sub(r'(\d[a-z]*)-(\d+):(\d)',r'\1 – \2:\3',r)
  r=re.sub(r', ',r'. ',r);r=re.sub(r':',', ',r)
  return f'{nm} {r}'
class Falta(Exception): pass
def verses(l,en):
  en=en.split('|')[0].strip()
  if en.startswith('Judith'): return [('13:23',JU[l][50]),('13:24',JU[l][51]),('13:25',JU[l][120])]
  p=parse_en(en)
  if not p or p[1] is None: raise Falta('ref '+en)
  bk=NAME['la'][p[0]];o=[]
  for c,v in expand(*p[:2]):
    if (p[0],c,v) in VM_SKIP: continue
    k=(bk,f'{c}:{v}')
    if k not in VM[l] and latv(p[0],c,v) is None: continue
    if k not in VM[l]: raise Falta(f'{l} {p[0]} {c}:{v}')
    o.append((f'{c}:{v}',VM[l][k]))
  X=expand(*p[:2])
  if p[0]=='Psalm' and (16,11) in X and (16,10) not in X:   #16:11 está na Vulgata dentro do v. 10
    t=VM[l][('Psalmus','16:10')];o.append(('16:11',re.split(r'(?<=[.!]) ',t,maxsplit=1)[1]))
  if not o: raise Falta('vazio '+en)
  return o
T=lambda t,w='',v=None: ({'k':'txt','w':w,'v':v,'s':[{'t':t,'r':False}]} if v else {'k':'txt','w':w,'s':[{'t':t,'r':False}]})
def rd_block(l,kind,en,lent=False):
  s=sample(l)
  if kind=='a':
    x=s['lent'] if lent else s['al'];rows=[{'k':'head','t':s['ha']},x]
    if en:
      try: rows+=[T(t,'V',v) for v,t in verses(l,en)]
      except Falta: pass
    rows.append(x)
  elif kind=='g':
    ev=en.split(' ')[0].replace('Cf.','');g=s['gos'][ev]
    rows=[g[0],g[1],g[2],{'k':'ref','t':fmt(l,en)},g[3],g[4]]+[T(t,'',v) for v,t in verses(l,en)]+[s['src'],g[5],g[6]]
  else:
    rows=[{'k':'head','t':s[{'1':'h1','p':'hp','2':'h2'}[kind]]},{'k':'ref','t':fmt(l,en)}]+[T(t,'',v) for v,t in verses(l,en)]+[s['src']]
    if kind!='p': rows+=[s['e1'],s['e2']]
  rows=copy.deepcopy(rows);return {'sec':'gospel' if kind=='g' else 'word','n':len(rows),'rows':[[i,x] for i,x in enumerate(rows)]}
def refs_block(l,base,list_en):
  b=copy.deepcopy(base)
  for i,x in b['rows']:
    if x['k']=='src' and i==2: x['t']=x['t'].split(':')[0].rstrip()+(' : ' if ' :' in x['t'][:16] else ': ')+' · '.join(fmt(l,r) for r in list_en if r)
  return b
CORE={}
def core_ids(l):
  if l in CORE: return CORE[l]
  def find(d,test):
    for h in groups(l,d,'OF')[0]['b']:
      if test(blk(l,d,h)): return h
  CORE[l]=dict(gloria=groups(l,'2027-12-08','OF')[0]['b'][3],
    creed=find('2027-12-08',lambda b:b['sec']=='gospel' and b['n']==6),
    homF=find('2027-01-18',lambda b:b['sec']=='gospel' and b['n']==2),homS=find('2027-12-08',lambda b:b['sec']=='gospel' and b['n']==1),
    pref=find('2027-12-08',lambda b:b['sec']=='eucharist' and b['n']==8))
  return CORE[l]
def lent(d): E=EAS[d.year];return E-D.timedelta(46)<=d<E-D.timedelta(2)
def compose(l,d,R,cat,meta):
  """R=(1ª, salmo, 2ª, aclamação, evangelho) em inglês; cat: ''/M/F/S/L"""
  ds=str(d);ym=ds[:7];c=core_ids(l);base=None
  for q in (d,)+tuple(d+D.timedelta(k) for k in(1,-1,2,-2,3)):
    if str(q) in load(l,str(q)[:7])['days'] if D1<=q<=D2 else False:
      g=groups(l,str(q),'OF')[0]
      if len([1 for h in g['b'] if blk(l,str(q),h)['sec']=='word'])>=3: base=(str(q),g['b']);break
  qs,bb=base;Bk=[(h,blk(l,qs,h)) for h in bb]
  L=lent(d);out=[]
  intro=[h for h,b in Bk if b['sec']=='intro' and h!=c['gloria']]
  if cat in('F','S','L'): intro=intro[:-1]+[c['gloria']]+intro[-1:]
  out+=intro
  for k,r in zip(('1','p','2','a','g'),R):
    if k=='a' or r: out.append(put_block(l,ym,rd_block(l,k,r,L)))
  sun=d.weekday()==6
  if cat in('S',) or sun: out+=[c['homS'],c['creed']]
  else: out.append(c['homF'])
  up=[h for h,b in Bk if b['sec']=='gospel' and b['n']==3];out+=up[:1]
  rest=[h for h,b in Bk if b['sec'] not in('intro','word','gospel','refs')]
  if cat in('F','S','L'):   # prefácio próprio da festa
    rest=[c['pref'] if blk(l,qs,h)['sec']=='eucharist' and blk(l,qs,h)['n'] in(8,9) else h for h in rest]
  out+=rest
  own=blk(l,ds,groups(l,ds,'OF')[0]['b'][-1])
  out.append(put_block(l,ym,refs_block(l,own,[R[0],R[1],R[2],R[4]])))
  return {'meta':meta,'b':out}
def swap_readings(l,d,R):
  """troca só as leituras do registo existente"""
  ds=str(d);ym=ds[:7];rec=day(l,ds)['OF'];n=[];j=0;ks=['1','p','a'];L=lent(d);W=[]
  for h in rec['b']:
    b=blk(l,ds,h)
    if b['sec']=='word':
      if j<3: W.append(ks[j])
      j+=1
      if j==1:
        n+=[put_block(l,ym,rd_block(l,'1',R[0],L)),put_block(l,ym,rd_block(l,'p',R[1],L)),put_block(l,ym,rd_block(l,'a',R[3],L))]
      continue
    if b['sec']=='gospel' and any(x['k']=='ref' for i,x in b['rows']): n.append(put_block(l,ym,rd_block(l,'g',R[4])));continue
    if b['sec']=='refs': n.append(put_block(l,ym,refs_block(l,b,[R[0],R[1],'',R[4]])));continue
    n.append(h)
  rec['b']=n
def RF(r): return (r['first_reading'],r['responsorial_psalm'],'',(r.get('gospel_acclamation') or '').split('|')[0].split(';')[0].replace('Cf. ','').replace('cf. ',''),r['gospel'])
def fer(d):
  k,r=ferial(d)
  if r and 'year_a' in r: r=r['year_c' if '2027-11-28'<=str(d)<'2028-12-03' else 'year_b']
  return k,(RF(r) if r else None)
# ---------- lectio: Evangelho + Padres
LX={}
def lect_index():
  if LX: return LX
  for f in sorted(glob.glob('lectio/data/en/*.json')):
    s=os.path.basename(f)[:-5];j=json.load(open(f))
    for F in('OF','BYZ'):
      if F in j and len(j[F]['g'])==1 and j[F]['x']:
        r=j[F]['g'][0]['ref'];m=re.match(r'^(\w+) (\d+), (.*)$',r)
        if not m: continue
        vs={x[0] for x in j[F]['g'][0]['v']};LX[s,F]=(m[1],m[2],vs)
  return LX
def lect_src(en):
  X=lect_index();p=parse_en(en.split('|')[0]);S={(c,v) for c,v in expand(*p[:2])};ch=str(p[1][0][0]);V={str(v) for c,v in S if str(c)==ch}
  best=None
  for (s,F),(b,c,vs) in X.items():
    if b!=p[0] or c!=ch: continue
    i=len(V&vs);u=len(V|vs)
    if i and (best is None or i/u>best[0] or (i/u==best[0] and F=='OF' and best[2]!='OF')): best=(i/u,s,F)
  return best
def lect_g(l,en): return [{'ref':fmt(l,en),'v':[[v.split(':')[1],t] for v,t in verses(l,en)]}]
