# A arte dos dias de festa: gera js/arte.js (obras + dia -> obra, por forma e por país), os textos curtos mass/saints/<l>/a/<obra>.json
# e as imagens de compartilhamento img/arte/og/<obra>.jpg. Obras em _build/arte/obras.json; imagens em img/arte/<obra>.webp e <obra>-s.webp.
# Uso (na raiz): python3 _build/arte.py   -> depois _build/feasts.py e _build/ver.py
import json,re,glob,os,hashlib
J=lambda p:json.load(open(p,encoding='utf-8'))
O=J('_build/arte/obras.json')      # {chave:{f,a,t,y,m,w,h,lic?}} ou {chave:"outra chave"} (mesma obra)
OF=[(r'^Second Sunday of Easter','mercy'),(r'^Monday of the Octave of Easter','easter-mon'),(r'^Tuesday of the Octave of Easter','easter-tue'),(r'^Wednesday of the Octave of Easter','easter-wed'),(r'^Friday of the Octave of Easter','easter-fri'),(r'of the Octave of Easter','easter')]
EF=[(r'^Christmas Eve','eve'),(r'^Low Sunday','mercy'),(r'^2nd day within the Octave of Easter','easter-mon'),(r'^3rd day within the Octave of Easter','easter-tue'),(r'^4th day within the Octave of Easter','easter-wed'),(r'^6th day within the Octave of Easter','easter-fri'),(r'Octave of Easter|in Albis','easter'),(r'^2nd day within the Octave of Pentecost|^3rd day within the Octave of Pentecost','pentecost'),(r'Joseph the Worker','joseph-worker')]
BZ=[(r'^Nativity of the Lord|^Eve of the Nativity','bz-nativity'),(r'^Circumcision','bz-basil'),(r'Theophany of the Lord|^Eve of Theophany','bz-theophany'),(r'^The Meeting','bz-meeting'),(r'^Annunciation','bz-annunciation'),(r'^Palm Sunday','bz-palm'),(r'Holy Friday','bz-cross'),(r'^Holy Pascha|^Bright ','bz-pascha'),(r'^Ascension','bz-ascension'),(r'^Holy Pentecost','bz-pentecost'),(r'^Transfiguration','bz-transfiguration'),(r'^Dormition','bz-dormition'),(r'^Nativity of the Theotokos','bz-nativity-mary'),(r'^Exaltation','bz-exaltation'),(r'^Protection','bz-pokrov'),(r'^Entrance','bz-entrance'),(r'St John the Forerunner','bz-forerunner'),(r'^Holy Apostles Peter and Paul','bz-peter-paul'),(r'of Orthodoxy','bz-saviour')]
RT={'Our Lady of Aparecida, Patroness of Brazil':'aparecida','Our Lady of Guadalupe':'guadalupe','Our Lady of the Pillar':'pilar','Our Lady of Częstochowa':'czestochowa','Our Lady, Queen of Poland':'czestochowa','Our Lady of Mount Carmel':'carmel','Saint Casimir':'casimir','Saint Stanislaus, Bishop and Martyr, Patron of Poland':'stanislaus','Our Lord Jesus Christ, the Eternal High Priest':'high-priest','Saint Bridget, Religious':'bridget','Saints Anne and Joachim, Parents of the Blessed Virgin Mary':'joachim','Saint Rose of Lima, virgin':'rose-lima','Saint Elizabeth of Hungary, Religious':'elizabeth-hungary'}
def run():
  for k in [k for k,v in O.items() if not os.path.exists(f"img/arte/{v if isinstance(v,str) else k}.webp")]: del O[k]  # só obras com imagem pronta
  days=J('mass/saints/days.json');W=lambda k:k if k in O else ''
  rule=lambda R,t:next((k for r,k in R if re.search(r,t) and k in O),'')
  D={};T2={};cal={}
  for f in sorted(glob.glob('mass/cal/en/*.json')): cal.update(J(f))
  for d,x in cal.items():
    s=days.get(d,{});r=[]
    for F,R in(('OF',OF),('EF',EF)):
      t=(x.get(F) or [''])[0];k=rule(R,t) or next((i for i in s.get(F,[]) if i in O),'')
      if k=='joseph' and d[5:]=='05-01': k=W('joseph-worker') or k
      if F=='OF' and d[5:]=='12-24': k=W('eve')
      if F=='OF' and k and t: T2.setdefault(t,k)
      r.append(k)
    r.append(rule(BZ,(x.get('BYZ') or [''])[0]))
    if any(r): D[d[2:]]=','.join(r).rstrip(',')
  T2.update({t:k for t,k in RT.items() if k in O});RG={}
  for p in sorted(glob.glob('mass/reg/[A-Z][A-Z]/en.json')):
    c=p.split('/')[2];o={}
    for d,v in J(p).items():
      if not v.get('c'): continue
      k=next((i for i in v.get('s') or [] if i in O),'') or T2.get(v['c'][0],'')
      if k=='joseph-worker': k=''
      if k!=D.get(d[2:],'').split(',')[0]: o[d]=k
    if o: RG[c]=o
  used={k for v in D.values() for k in v.split(',') if k}|{k for o in RG.values() for k in o.values() if k}
  Wd={}
  for k in sorted(used):
    w=O[k];i=k
    while isinstance(w,str): i,w=w,O[w]
    for q in('','-s'): assert os.path.exists(f'img/arte/{i}{q}.webp'),f'falta img/arte/{i}{q}.webp'
    Wd[k]=i if i!=k else [w['a'],w['t'],w['y'],w['m'],w['w'],w['h'],w['f']]+([w.get('lic',''),1] if w.get('r') else [w['lic']] if w.get('lic') else [])
  for k,v in list(Wd.items()):          # obra usada só por outra chave
    if isinstance(v,str) and v not in Wd: w=O[v];Wd[v]=[w['a'],w['t'],w['y'],w['m'],w['w'],w['h'],w['f']]
  N={};tx={l:J(f'mass/saints/{l}.json') for l in 'en pt es it fr de pl la'.split()};EX=J('_build/arte/textos.json') if os.path.exists('_build/arte/textos.json') else {}
  for l in tx:
    for k in Wd:
      t=EX.get(k,{}).get(l) or tx[l].get(k)
      if not t: continue
      p=f'mass/saints/{l}/a/{k}.json';os.makedirs(os.path.dirname(p),exist_ok=True);s=json.dumps(t,ensure_ascii=False)
      if not os.path.exists(p) or open(p,encoding='utf-8').read()!=s: open(p,'w',encoding='utf-8').write(s)
      if l in('en','pt'): N.setdefault(l,{})[k]=t[0]
  dump=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'),sort_keys=True)
  h=hashlib.md5()
  for p in sorted(glob.glob('img/arte/*.webp')): h.update(open(p,'rb').read())
  s=open('_build/arte/arte.src.js',encoding='utf-8').read()
  for a,o in(('W',Wd),('D',D),('R',RG),('N',N)): s=s.replace(f'/*{a}*/{{}}',dump(o))
  s=s.replace('/*V*/',h.hexdigest()[:8]);open('js/arte.js','w',encoding='utf-8').write(s)
  miss=sorted({v.get('c',['',''])[0]+' | '+c for c in RG for d,v in J(f'mass/reg/{c}/en.json').items() if v.get('c') and re.match('Feast|Solemnity',v['c'][1] or '') and not T2.get(v['c'][0])})
  return Wd,D,RG,miss
if __name__=='__main__':
  W,D,R,m=run();print('obras',len(W),'dias',len(D),'js',os.path.getsize('js/arte.js'));print('festas de países sem obra:',m);print('obras não usadas:',sorted(set(O)-set(W)))
