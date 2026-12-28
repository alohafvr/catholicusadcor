"""Vigília Pascal completa (forma ordinária): luz, Palavra, Batismo e Eucaristia. Textos em vig/*.txt; roda por último."""
import json,hashlib,copy
LG='la pt en es it fr de pl'.split();DAYS={'2026-04':'2026-04-04','2027-03':'2027-03-27','2028-04':'2028-04-15'}
NIGHT={'la':(('in hac potíssimum die','in hac potíssimum nocte'),('diem sacratíssimum celebrántes','noctem sacratíssimam celebrántes')),
'pt':(('neste dia, em que','nesta noite, em que'),('o dia santíssimo da','a noite santíssima da')),
'it':(('in questo giorno, nel quale','in questa notte, nella quale'),('il giorno santissimo della','la notte santissima della')),
'en':(('on this day most of all','on this night most of all'),('the most holy day of','the most holy night of')),
'fr':(('en ce jour, où','en cette nuit, où'),('le jour très saint de','la nuit très sainte de')),
'de':(('an diesem Tag aber','in dieser Nacht aber'),('den hochheiligen Tag der','die hochheilige Nacht der')),
'pl':(('zwłaszcza tego dnia, kiedy','zwłaszcza tej nocy, kiedy'),('najświętszy dzień zmartwychwstania','najświętszą noc zmartwychwstania')),
'es':(('en este día, en que','en esta noche, en que'),('el día santísimo de','la noche santísima de'))}
load=lambda f:json.load(open(f));dump=lambda o,f:json.dump(o,open(f,'w'),ensure_ascii=False,separators=(',',':'))
tx=lambda r:r.get('t') or ''.join(x['t'] for x in r.get('s',[]))
Q=None
for l in LG:
  T=dict(x.split('|',1) for x in open(f'/tmp/reg/vig/{l}.txt').read().splitlines() if x)
  X=load(f'mass/data/{l}/core.json');C=X.get('blocks',X)
  M={m:load(f'mass/data/{l}/{m}.json') for m in DAYS};B=dict(C)
  for m in M.values(): B.update(m['blocks'])
  H=M['2027-03']['days']['2027-03-28']['OF']['b']
  R=lambda i:{k:copy.deepcopy(v) for k,v in B[H[i]]['rows']}
  txt=lambda w,t:{'k':'txt','w':w,'s':[{'t':t,'r':False}]};rub=lambda k:{'k':'rub','t':T[k]};head=lambda k:{'k':'head','t':T[k]};src={'k':'src','t':T['s']}
  IN,KY,GL,CO,PF=R(0),R(2),R(3),R(4),dict(copy.deepcopy(B['ofp-pd']['rows']))
  amen=CO[4];orem=CO[1];proper=lambda k:{**CO[3],'t':T[k]}
  assert CO[3]['k']=='proper' and amen['w']=='A' and orem['w']=='P' and GL[1]['w']=='A'
  new=M['2026-04']['blocks']
  def put(sec,rows,n=None):
    b={'sec':sec,'n':n or len(rows),'rows':rows if n else [[i,r] for i,r in enumerate(rows)]}
    h='2604'+hashlib.md5(('vig'+l+json.dumps(b,ensure_ascii=False)).encode()).hexdigest()[:9];new[h]=b;return h
  P=lambda k:txt('P',T[k]);A=lambda k:txt('A',T[k]);D=lambda k:txt('D',T[k]);V=lambda k:txt('V',T[k])
  L=[put('light',[head('a.h'),rub('a.r1'),IN[2],IN[3],IN[4],IN[5],rub('a.r2'),orem,P('a.f'),amen,src]),
     put('light',[head('c.h'),rub('c.r1'),P('c.1'),rub('c.r2'),P('c.2'),rub('c.r3'),P('c.3')]),
     put('light',[head('p.h'),rub('p.r1'),D('p.v'),A('p.a'),rub('p.r2')]),
     put('light',[head('x.h'),rub('x.r1'),D('x.1'),D('x.2'),D('x.3'),rub('x.r4'),D('x.4'),*[{**PF[i],'w':'D' if PF[i]['w']=='P' else 'A'} for i in range(1,7)],*[txt('',T[f'x.{i}']) for i in range(5,23)],amen,src])]
  W0=put('word',[rub('w.r')]);PR=put('word',[orem,proper('o.t'),amen])
  G=put('gloria',[GL[0],rub('g.r'),GL[1]]);CL=put('gloria',[CO[i] for i in range(5)])
  y=[put('baptism',[head('b.h'),rub('b.r'),*[KY[i] if KY[i]['w']=='A' else {**KY[i],'w':'V'} for i in range(1,7)],V('l.1'),A('l.a'),V('l.2'),A('l.a'),V('l.3'),A('l.a'),V('l.4'),A('l.b'),V('l.5'),A('l.c'),V('l.6'),A('l.6'),V('l.7'),A('l.7')]),
     put('baptism',[head('q.h'),rub('q.r1'),proper('q.t'),amen,rub('q.r2'),A('q.a'),rub('q.r3')]),
     put('baptism',[head('n.h'),rub('n.r'),P('n.1'),A('n.a'),P('n.2'),A('n.a'),P('n.3'),A('n.a'),P('n.4'),A('n.c'),P('n.5'),A('n.c'),P('n.6'),A('n.c'),P('n.7'),amen,src]),
     put('baptism',[head('v.h'),rub('v.r1'),A('v.a'),rub('v.r2')])]
  def night(h,i,ab):
    b=copy.deepcopy(B[h])
    for k,r in b['rows']:
      if k==i:
        s=r['s'][0];assert s['t'].count(ab[0])==1,(l,ab,s['t'][:200]);s['t']=s['t'].replace(*ab)
    return put(b['sec'],b['rows'],b['n'])
  pf=night(H[17],8,NIGHT[l][0]);ep=night(H[19],11,NIGHT[l][1])
  for m,d in DAYS.items():
    o=M[m]['days'][d]['OF'];b=o['b'];assert len(b)==20 and B[b[0]]['n']==1,(l,d,len(b))
    al=B[b[16]];AL=put('word',[r for i,r in al['rows'][:3]])
    n=[*L,W0];mp={}
    for i in range(1,15):
      mp[i]=len(n);n.append(b[i])
      if i%2==0: n.append(PR)
    n+=[G,CL];mp[15]=len(n);n+=[b[15],AL];mp[17]=len(n);n+=[b[17],b[18],H[11],*y,H[13],*H[14:17],pf,H[18],ep,*H[20:26],b[19]]
    o['b']=n
    if 'q' in o: o['q']={str(mp[int(k)]):v for k,v in o['q'].items()};Q=o['q']
  if 'q' not in M['2026-04']['days']['2026-04-04']['OF']: M['2026-04']['days']['2026-04-04']['OF']['q']=dict(Q)
  for m,x in M.items(): dump(x,f'mass/data/{l}/{m}.json')
  print(l,'ok',len(n))
