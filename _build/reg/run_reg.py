from build import *
from need2 import NT
SUBN={'S':'2027-12-08','F':'2027-01-25','M':'2027-01-21','L':'2027-02-02'}
SUBT={l:{k:day(l,d)['OF']['meta']['sub'] for k,d in SUBN.items()} for l in LG}
RD.update({'catarina':('1 John 1:5-2:2','Psalm 103:1-2, 3-4, 8-9, 13-14, 17-18','','Matthew 11:25','Matthew 11:25-30'),
'bonifacio':('Acts 26:19-23','Psalm 117:1, 2','','John 10:14','John 10:11-16'),
'francisco':('Galatians 6:14-18','Psalm 16:1-2, 5, 7-8, 11','','Matthew 11:25','Matthew 11:25-30'),
'matias':('Acts 1:15-17, 20-26','Psalm 113:1-2, 3-4, 5-6, 7-8','','John 15:16','John 15:9-17'),
'guadalupeMX27':('Isaiah 7:10-14; 8:10','Psalm 67:2-3, 5, 7-8','Philippians 4:4-7','Luke 1:47','Luke 1:39-48'),
'guadalupeMX28':('Isaiah 7:10-14; 8:10','Psalm 67:2-3, 5, 7-8','Galatians 4:4-7','Luke 1:47','Luke 1:39-48'),
'stanislaw':('Acts 20:17-18, 28-32, 36','Psalm 100:2, 3, 5','Romans 8:31-39','John 10:14','John 10:11-16')})
W_AE={'la':'post Epiphaniam','pt':'depois da Epifania','en':'after Epiphany','es':'después de Epifanía','it':'dopo l’Epifania','fr':'après l’Épiphanie','de':'nach Erscheinung des Herrn','pl':'po Objawieniu Pańskim'}
def title_of(l,ds): return day(l,ds)['OF']['meta']['title']
# prefixos dos dias da semana por língua
PX={}
for l in LG:
  a=[title_of(l,str(D.date(2027,1,18)+D.timedelta(i))) for i in range(6)]   # 2ª semana; memórias podem trocar título
  b=[]
  for wd in range(6):
    c=[]
    for w in range(0,300,7):
      d=D.date(2027,1,18)+D.timedelta(wd+w)
      if not lent(d) and (d>D.date(2027,5,17) or d<D.date(2027,2,9)) and day('en',str(d))['OF']['meta']['title'].startswith(DOW[wd]+' of the') : c.append(title_of(l,str(d)))
    b.append(c)
  def lcp(x):
    p=os.path.commonprefix(x);return p
  P=[lcp(c) for c in b];tail={'la':'hebdomadæ','pt':'da ','en':'of ','es':'de la ','it':'della ','fr':'de la ','de':'der ','pl':''}[l]
  PX[l]=[p[:p.index(tail)].strip() if tail and tail in p else p.split(' ')[0] for p in P]
print(PX)
FT={}
for d in days():
  k,r=ferial(d)
  if not k or not r: continue
  if re.match(DOW[d.weekday()]+' of the',title_of('en',str(d))): FT.setdefault(k[:-len(DOW[d.weekday()])],(str(d),d.weekday()))
def ftitle(l,d):
  k,_=ferial(d);s,w=FT[k[:-len(DOW[d.weekday()])]];t=title_of(l,s);p=PX[l][w];assert t.startswith(p),(l,t,p);return PX[l][d.weekday()]+t[len(p):]
def fcolor(d):
  k,_=ferial(d);return W if k.startswith(('Easter','Christmas','DayAfter')) else V if k.startswith('Advent') else G
def gname(k,l):
  md=GD[k]
  for y in(2028,2027,2026):
    m=day(l,f'{y}-{md}')['OF']['meta'];e=day('en',f'{y}-{md}')['OF']['meta']
    if ': ' in e['sub']: return m['sub'].split(': ',1)[1]
    if e['sub'] and not e['title'].startswith(tuple(DOW)): return m['title']
  raise KeyError(k)
def gcolor(k):
  n=gname(k,'pt').lower();return R if re.search('mártir|apóstol|santa cruz',n) else W
def rlink(): pass
OUT={}
KN={'guadalupeUS':'guadalupe','guadalupeMX':'guadalupe','guadalupeCA':'guadalupe','ninoB':'nino','ninoC':'nino'}
SAINT={'miki':'japan-martyrs','mikiph':'japan-martyrs','paulocruz':'paul-cross','brebeufca':'north-america-martyrs','annaca':'anne','epi':'epiphany','asc':'ascension','cc':'corpus-christi','pp':'peter-paul','ass':'assumption','san':'all-saints','cirilo':'cyril-methodius','catarina':'catherine-siena','bento':'benedict','brigida':'bridget','edith':'edith-stein','carmo':'carmel','rosalima':'rose-lima','fatima':'fatima','antonio':'anthony-padua','matias':'matthias','visitacao':'visitation','bonifacio':'boniface','francisco':'francis','nicolau':'nicholas','vicente':'vincent','santiago':'james','teresa':'teresa','agueda':'agatha','cruz':'exaltation-cross','filipetiago':'philip-james','magallanes':'mexico-martyrs','porres':'porres','juandiego':'juan-diego','kazimierz':'casimir','venceslau':'wenceslaus','edviges':'hedwig','kanty':'kanty','claver':'claver','brebeuf':'north-america-martyrs','isidoro':'isidore','stanislaw':'stanislaus','elisabeth':'elizabeth-hungary','isabel':'elizabeth-portugal'}
SM={l:json.load(open(f'mass/saints/{l}.json')) for l in('pt',)}
for k,v in SAINT.items(): assert v in SM['pt'],(k,v)
def sid0(k): return SAINT.get(k)
def meta(t,s,c): return {'title':t,'sub':s,'color':c,'special':False,'pending':False}
def mk(CCODE):
  cfg=CC[CCODE];ov={}   # ds -> dict(l->rec), cal, lec, s
  def put(d,recs,refs,lec,s,note=None): ov[str(d)]=dict(r=recs,refs=refs,lec=lec,s=s,n=note)
  def alias(d,src,sid,keepalt=True):
    src=str(src);r={}
    for l in LG:
      x=copy.deepcopy(day(l,src)['OF']);x.pop('alt',None);x.pop('m',None);r[l]=x
    put(d,r,('=',src),(src,'OF',None),[sid] if sid else [])
  def fday(d,name=None,color=None,cat='',sid=None,note=None,R=None,title=None):
    """féria, ou memória com leituras da féria"""
    if R is None: k,R=fer(d)
    r={}
    for l in LG:
      m=meta(name(l),SUBT[l]['M'],color) if name else meta(title(l) if title else ftitle(l,d),'',color or fcolor(d))
      r[l]=compose(l,d,R,'',m)
    b=lect_src(R[4]);put(d,r,R,(b[1],b[2],R[4]),[sid] if sid else [],note)
  def proper(d,key,cat,name,color,sid=None):
    R=RD[key];r={}
    for l in LG: r[l]=compose(l,d,R,cat,meta(name(l),SUBT[l][cat],color))
    b=lect_src(R[4]);put(d,r,R,(b[1],b[2],R[4]),[sid] if sid else [])
  def rmvig(d):   # tira a Missa da vigília deslocada
    s=str(d);g=groups('en',s,'OF')
    if s in ov:
      for l in LG: ov[s]['r'][l].pop('alt',None);ov[s]['r'][l].pop('m',None)
      return
    if len(g)>1:
      r={}
      for l in LG: x=copy.deepcopy(day(l,s)['OF']);x.pop('alt',None);x.pop('m',None);r[l]=x
      put(d,r,('=',s),None,None)
  def addvig(d,src):
    s=str(d);g=groups('en',str(src),'OF')
    v=[i for i,x in enumerate(g) if x.get('m')=='vig']
    if not v: return
    if s not in ov:
      r={}
      for l in LG: r[l]=copy.deepcopy(day(l,s)['OF'])
      put(d,r,('=',s),None,None)
    for l in LG:
      x=ov[s]['r'][l];x['alt']=[copy.deepcopy(groups(l,str(src),'OF')[v[0]])];x['m']='own'
  one=D.timedelta(1)
  for y in(2027,2028):
    E=EAS[y];epi=D.date(y,1,6);asc=E+D.timedelta(39);cc=E+D.timedelta(60);pen=E+D.timedelta(49)
    trans=[]
    if cfg['epi']:
      n=next(D.date(y,1,k) for k in range(2,9) if D.date(y,1,k).weekday()==6)
      for i in range(6):
        d=n+D.timedelta(i+1);rr=RF(NT['DayAfterEpiphany'+DOW[i]]);rr=(rr[0],rr[1].replace('Psalm 2','Psalm 2:7-8, 10-12') if rr[1]=='Psalm 2' else rr[1],'',rr[3],rr[4])
        fday(d,R=rr,color=W,title=lambda l,i=i:PX[l][i]+' '+W_AE[l])
        md=str(d)[5:]
        if md in cfg['d'] and cfg['d'][md][1]=='M':
          k=cfg['d'][md][0];fday(d,R=rr,name=lambda l,k=k:NM[k][l],color=CO[k])
        g=day('en',str(d))['OF']['meta']['sub']
        if ': ' in g and md not in cfg['d']:
          for l in LG: ov[str(d)]['r'][l]['meta']['sub']=day(l,str(d))['OF']['meta']['sub']
      alias(n,epi,'epiphany');rmvig(epi-one);addvig(n-one,epi-one)
    if cfg['asc']:
      fday(asc);alias(asc+3*one,asc,'ascension');rmvig(asc-one);addvig(asc+2*one,asc-one)
    if cfg['cc']: fday(cc);alias(cc+3*one,cc,'corpus-christi')
    if cfg.get('pp') and D.date(y,6,29).weekday()!=6:
      p=D.date(y,6,29);fday(p);n=next(D.date(y,6,28)+k*one for k in range(7) if (D.date(y,6,28)+k*one).weekday()==6);alias(n,p,'peter-paul');rmvig(p-one);addvig(n-one,p-one)
    if cfg.get('ass') and D.date(y,8,15).weekday()!=6:
      p=D.date(y,8,15);fday(p);n=next(p+k*one for k in range(7) if (p+k*one).weekday()==6);alias(n,p,'assumption');rmvig(p-one);addvig(n-one,p-one)
    if cfg.get('san') and D.date(y,11,1).weekday()!=6:
      p=D.date(y,11,1);fday(p);n=next(p+k*one for k in range(7) if (p+k*one).weekday()==6);alias(n,p,'all-saints')
    if cfg['hp']: proper(pen+4*one,'sacerdoteB' if y==2027 else 'sacerdoteC','F',lambda l:NM['sacerdote'][l],W)
    for ds,(k,cat) in cfg.get('x',{}).items():   # datas completas (3º domingo de janeiro nas Filipinas)
      if ds[:4]==str(y): proper(D.date.fromisoformat(ds),k,cat,lambda l,k=k:NM[KN.get(k,k)][l],CO[KN.get(k,k)])
    for md,(k,cat) in sorted(cfg['d'].items()):
      d=D.date(y,int(md[:2]),int(md[3:]));sun=d.weekday()==6;g=k.startswith('=');kk=k.lstrip('=')
      ew=E-7*one<=d<=E+7*one
      if cat=='S' and d==E+7*one: d=d+one;sun=False   # domingo da oitava: passa à segunda
      elif ew: continue
      if str(d) in ov and cat not in('S',) and kk not in('filipetiago','laval','nazareno'): continue
      if sun and cat not in('S','L'): continue
      if cat=='M' and lent(d): continue
      if cat=='O':   # memória facultativa do país no lugar da do calendário geral
        fday(d,sid=sid0(kk))
        for l in LG:
          o=day(l,'2027-01-20')['OF']['meta']['sub'].split(': ')[0];ov[str(d)]['r'][l]['meta']['sub']=o+': '+NM[kk][l]
        continue
      if cat=='':
        if day('en',str(d))['OF']['meta']['sub'].split(' ')[0] in('Memorial','Feast'):
          k0,R0=fer(d)
          if md in('01-21','12-13'):  # memória facultativa nesses países
            fday(d)
            for l in LG:
              o=day(l,'2027-01-20')['OF']['meta']['sub'].split(': ')[0];ov[str(d)]['r'][l]['meta']['sub']=o+': '+title_of(l,str(d))
          else: fday(d)
        continue
      name=(lambda l,kk=kk:gname(kk,l)) if g else (lambda l,kk=kk:NM[KN.get(kk,kk)][l])
      col=gcolor(kk) if g else CO[KN.get(kk,kk)]
      sid=SAINT.get(kk)
      if kk=='visitacao': alias(d,'2027-05-31','visitation')
      elif kk=='cruz': alias(d,'2027-09-14','exaltation-cross')
      elif kk=='filipetiago': alias(d,'2027-05-03','philip-james')
      elif kk=='nicolau' or cat=='M':
        r0=day('en',str(d))['OF']['meta']
        if r0['sub'].startswith(('Feast','Solemn')): continue
        fday(d,name=name,color=col,sid=sid)
      else: proper(d,'guadalupeMX%d'%(y%100) if kk=='guadalupeMX' else kk,cat,name,col,sid)
  return ov
os.makedirs('mass/reg',exist_ok=True)
LNK={}
summary={}
SO=os.environ.get('SO','').split()   # SO='CA BE': só esses países
for cc in SO or CC:
  try: ov=mk(cc)
  except Falta as e: print(cc,'FALTA',e);raise
  summary[cc]=len(ov)
  for l in LG:
    o={}
    for ds,x in sorted(ov.items()):
      r=x['r'][l];e={'r':r}
      RX=x['refs']
      if RX[0]=='=':
        if l!='la': e['c']=[r['meta']['title'],r['meta']['sub'],r['meta']['color'],cal(l,RX[1][:7])[RX[1]]['OF'][3]]
      else: e['c']=[r['meta']['title'],r['meta']['sub'],r['meta']['color'],[fmt(l,q) for q in(RX[0],RX[1],RX[2],RX[4]) if q]]
      if x['lec']:
        sd,F,g=x['lec'];e['l']=[sd,F]+([lect_g(l,g)] if g else [])
      if x['s'] is not None: e['s']=x['s']
      o[ds]=e
    os.makedirs(f'mass/reg/{cc}',exist_ok=True)
    json.dump(o,open(f'mass/reg/{cc}/{l}.json','w'),ensure_ascii=False,separators=(',',':'))
print(summary)
for (l,m),j in lib._c.items(): json.dump(j,open(f'{B}{l}/{m}.json','w'),ensure_ascii=False,separators=(',',':'))
