from build import *
log=collections.Counter()
KEEP=r'Timothy and Titus|Barnabas|Martha|Beheading|Passion of Saint John|Sorrows|Guardian Angels|Immaculate Heart|Mother of the Church|Joachim|Rosary|Presentation of the Blessed'
PSF={'04-25':'Psalm 89:2-3, 6-7, 16-17','02-22':'Psalm 23:1-3a, 4, 5, 6','05-03':'Psalm 19:2-3, 4-5','05-14':'Psalm 113:1-2, 3-4, 5-6, 7-8','07-03':'Psalm 117:1, 2','01-25':'Psalm 117:1, 2'}
AE=[('01-07','Psalm 2:7-8, 10-12a'),('01-08','Psalm 72:1-2, 3-4, 7-8'),('01-09','Psalm 72:1-2, 10, 12-13'),('01-10','Psalm 72:1-2, 14, 15bc, 17')]
MEMF=[]
for d in days(D.date(2027,1,1)):
  ds=str(d);o=cal('en',ds[:7])[ds]['OF'];R=None
  if o[1].startswith('Memorial') and not re.search(KEEP,o[0]):
    k,R=fer(d)
    if not R or lent(d): continue
  elif ds[5:] in PSF and (d.weekday()!=6) and ('Psalm' in o[3][1]) and not re.search(r'\d,',o[3][1]):
    pass
  elif ds[5:] in dict(AE) and 'Christmas Time' in o[0]: pass
  else: continue
  try:
    if R:
      for l in LG: 
        for r in(R[0],R[1],R[4]): verses(l,r)
      for l in LG: swap_readings(l,d,R)
      for l in CL: cal(l,ds[:7])[ds]['OF'][3]=[fmt(l,R[0]),fmt(l,R[1]),fmt(l,R[4])]
      b=lect_src(R[4]);MEMF.append((ds,R[4],b));log['mem']+=1
    else:
      p=PSF.get(ds[5:]) or dict(AE)[ds[5:]]
      for l in LG:
        rec=day(l,ds)['OF'];n=[]
        for h in rec['b']:
          b=blk(l,ds,h);R0=[x['t'] for i,x in b['rows'] if x['k']=='ref']
          if b['sec']=='word' and dict(b['rows']).get(0,{}).get('t')==sample(l)['hp']: n.append(put_block(l,ds[:7],rd_block(l,'p',p)))
          elif b['sec']=='refs':
            c=copy.deepcopy(b)
            for i,x in c['rows']:
              if i==2:
                q=x['t'].split(' · ');q[1]=fmt(l,p);x['t']=' · '.join(q)
            n.append(put_block(l,ds[:7],c))
          else: n.append(h)
        rec['b']=n
      for l in CL: cal(l,ds[:7])[ds]['OF'][3][1]=fmt(l,p)
      log['salmo']+=1
  except Falta as e: log['falta']+=1;print('falta',ds,o[0][:30],e);[day(l,ds)['OF']['meta'].update(fer=[fmt(l,R[0]),fmt(l,R[1]),fmt(l,R[4])]) for l in LG if R]
# day(l,ds)['OF']['meta']['fer']=[fmt(l,R[0]),fmt(l,R[1]),fmt(l,R[4])]
print(dict(log));print([m for m in MEMF if not m[2] or m[2][0]<.99])
# lectio dos dias mudados
for ds,g,b in MEMF:
  for l in LG:
    p=f'lectio/data/{l}/{ds}.json';j=json.load(open(p));src=json.load(open(f'lectio/data/{l}/{b[1]}.json'))[b[2]]
    j['OF']['g']=lect_g(l,g);j['OF']['x']=src['x'];json.dump(j,open(p,'w'),ensure_ascii=False,separators=(',',':'))
# títulos
n=0
for l in LG[1:]:
  for f in sorted(glob.glob(f'{B}{l}/20*.json')):
    j=load(l,os.path.basename(f)[:-5])
    for rec in j['days'].values():
      if 'OF' in rec:
        for g in [rec['OF']]+rec['OF'].get('alt',[]):
          for k in('title','sub'):
            t=fixt(l,g['meta'][k]);n+=t!=g['meta'][k];g['meta'][k]=t
  for ym in sorted({str(d)[:7] for d in days()}):
    for v in cal(l,ym).values():
      if 'OF' in v: v['OF'][0]=fixt(l,v['OF'][0]);v['OF'][1]=fixt(l,v['OF'][1])
  for f in glob.glob(f'lectio/data/{l}/*.json'):
    if 'index' in f: continue
    s=open(f).read();j=json.loads(s);m=j.get('OF',{}).get('m')
    if m:
      a=(m['title'],m.get('sub'));m['title']=fixt(l,m['title']);m['sub']=fixt(l,m.get('sub') or '')
      if (m['title'],m['sub'])!=a: json.dump(j,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('títulos',n)
def save():
  for (l,m),j in lib._c.items(): json.dump(j,open(f'{B}{l}/{m}.json','w'),ensure_ascii=False,separators=(',',':'))
  for (l,m),j in CAL.items(): json.dump(j,open(f'mass/cal/{l}/{m}.json','w'),ensure_ascii=False,separators=(',',':'))
save()
