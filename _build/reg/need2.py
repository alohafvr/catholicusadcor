from base import *
O1=json.load(open(LC+'feriale_per_annum_I/en.json'));O2=json.load(open(LC+'feriale_per_annum_II/en.json'))
NT=json.load(open(LC+'feriale_tempus_nativitatis/en.json'));PA=json.load(open(LC+'feriale_tempus_paschatis/en.json'));AD=json.load(open(LC+'feriale_tempus_adventus/en.json'));QU=json.load(open(LC+'feriale_tempus_quadragesimae/en.json'))
#vulg: numeração da Vulgata
O1['OrdWeekday18Wednesday']['first_reading']='Numbers 13:2-3, 26-14:1, 26-29, 34-35'
O1['OrdWeekday32Wednesday']['first_reading']='Wisdom 6:2-12'
O1['OrdWeekday9Thursday']['first_reading']='Tobit 6:10-11; 7:1, 9-17; 8:4-10'
O1['OrdWeekday27Monday']['first_reading']='Jonah 1:1-2:2, 11'
EAS={2026:D.date(2026,4,5),2027:D.date(2027,3,28),2028:D.date(2028,4,16)}
DOW=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
def adv1(y):
  x=D.date(y,12,25);x-=D.timedelta((x.weekday()+1)%7 or 7);return x-D.timedelta(21)
def baptism(y):   # calendário geral
  x=D.date(y,1,7)
  while x.weekday()!=6:x+=D.timedelta(1)
  return x
def ferial(d):
  """(chave, leituras) da féria do calendário geral"""
  y=d.year;w=DOW[d.weekday()];E=EAS[y];ash=E-D.timedelta(46);pen=E+D.timedelta(49);a1=adv1(y)
  if d>=a1:
    if d.month==12 and d.day>=17: k=f'AdventWeekdayDec{d.day}'
    else: k=f'AdventWeekday{(d-a1).days//7+1}{w}'
    if d>=D.date(y,12,25): k=f'ChristmasWeekdayDec{d.day}';return k,NT.get(k)
    return k,AD.get(k)
  if d<=baptism(y): k=f'ChristmasWeekdayJan{d.day}';return k,NT.get(k)
  if d<ash: n=((d-baptism(y)).days)//7+1;k=f'OrdWeekday{n}{w}'
  elif d<E: k=None;return 'lent',None
  elif d<=pen: n=(d-E).days//7+1;k=f'EasterWeekday{n}{w}';return k,PA.get(k)
  else: n=34-((a1-D.timedelta(7)-(d-D.timedelta((d.weekday()+1)%7))).days//7);k=f'OrdWeekday{n}{w}'
  return k,(O1 if y%2 else O2).get(k)
if __name__=='__main__':
  import itertools
  print(list(NT),list(PA)[:8],list(AD)[-9:])
  KEEP=r'Timothy and Titus|Barnabas|Martha|Passion of Saint John|Sorrows|Guardian Angels|Immaculate Heart|Mother of the Church|Joachim|Rosary|Presentation of the Blessed'
  C={}
  for y in(2027,2028):
    for m in range(1,13): C.update(json.load(open(f'mass/cal/en/{y}-{m:02d}.json')))
  mis=collections.Counter();T=[];bad=[]
  for d,v in sorted(C.items()):
    o=v['OF'];k,r=ferial(D.date.fromisoformat(d))
    if not o[1].startswith('Memorial'): continue
    if re.search(KEEP,o[0]): print('mantém',d,o[0]);continue
    if not r: bad.append((d,o[0],k));continue
    T.append((d,o[0],k,r))
  print(len(T),bad)
  tot=set()
  for d,t,k,r in T:
    for f in('first_reading','responsorial_psalm','gospel_acclamation','gospel'):
      if f not in r: print('sem',f,d,k,json.dumps(r)[:200]);continue
      p=parse_en(r[f]) if r[f] else 0
      if p==0: continue

      if not p or p[1] is None: print('??',d,k,f,r[f],p);continue
      if p[0] not in NAME['la']: print('livro',p[0]);continue
      for c,v in expand(p[0],p[1]):
        kk=(NAME['la'][p[0]],f'{c}:{v}')
        if any(kk not in VM[l] for l in LG): tot.add((p[0],c,v));mis[f]+=1
  print(len(tot),mis);print(collections.Counter(x[0] for x in tot))
