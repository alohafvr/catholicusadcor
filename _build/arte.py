# A arte dos dias de festa: gera js/arte.js (obras + dia -> obra, por forma e por país), os textos curtos mass/saints/<l>/a/<obra>.json
# e as imagens de compartilhamento img/arte/og/<obra>.jpg. Obras em _build/arte/obras.json; imagens em img/arte/<obra>.webp e <obra>-s.webp.
# Uso (na raiz): python3 _build/arte.py   -> depois _build/feasts.py e _build/ver.py
import json,re,glob,os,hashlib
J=lambda p:json.load(open(p,encoding='utf-8'))
O=J('_build/arte/obras.json')      # {chave:{f,a,t,y,m,w,h,lic?}} ou {chave:"outra chave"} (mesma obra)
OF=[(r'^Second Sunday of Easter','mercy'),(r'^Monday of the Octave of Easter','easter-mon'),(r'^Tuesday of the Octave of Easter','easter-tue'),(r'^Wednesday of the Octave of Easter','easter-wed'),(r'^Friday of the Octave of Easter','easter-fri'),(r'of the Octave of Easter','easter')]
EF=[(r'^Christmas Eve','eve'),(r'^Low Sunday','mercy'),(r'^2nd day within the Octave of Easter','easter-mon'),(r'^3rd day within the Octave of Easter','easter-tue'),(r'^4th day within the Octave of Easter','easter-wed'),(r'^6th day within the Octave of Easter','easter-fri'),(r'^5th day within the Octave of Easter|in Albis','easter'),(r'^2nd day within the Octave of Pentecost|^3rd day within the Octave of Pentecost','pentecost'),(r'Joseph the Worker','joseph-worker')]
BZ=[(r'^Nativity of the Lord|^Eve of the Nativity','bz-nativity'),(r'^Circumcision','bz-basil'),(r'Theophany of the Lord|^Eve of Theophany','bz-theophany'),(r'^The Meeting','bz-meeting'),(r'^Annunciation','bz-annunciation'),(r'^Palm Sunday','bz-palm'),(r'Holy Friday','bz-cross'),(r'^Holy Pascha|^Bright ','bz-pascha'),(r'^Ascension','bz-ascension'),(r'^Holy Pentecost','bz-pentecost'),(r'^Transfiguration','bz-transfiguration'),(r'^Dormition','bz-dormition'),(r'^Nativity of the Theotokos','bz-nativity-mary'),(r'^Exaltation','bz-exaltation'),(r'^Protection','bz-pokrov'),(r'^Entrance','bz-entrance'),(r'St John the Forerunner','bz-forerunner'),(r'^Holy Apostles Peter and Paul','bz-peter-paul'),(r'of Orthodoxy','bz-saviour')]
FER=re.compile(r'^(Mon|Tues|Wednes|Thurs|Fri|Satur)day (of|in|after) the|^(Mon|Tues|Wednes|Thurs|Fri|Satur)day after|^\d+(st|nd|rd|th) Sunday|Week of Ordinary Time|^(January|December) \d')   # dia comum: o santo é só memória facultativa ou comemoração
RT={'Our Lady of Aparecida, Patroness of Brazil':'aparecida','Our Lady of Guadalupe':'guadalupe','Our Lady of the Pillar':'pilar','Our Lady of Częstochowa':'czestochowa','Our Lady, Queen of Poland':'czestochowa','Our Lady of Mount Carmel':'carmel','Saint Casimir':'casimir','Saint Stanislaus, Bishop and Martyr, Patron of Poland':'stanislaus','Our Lord Jesus Christ, the Eternal High Priest':'high-priest','Saint Bridget, Religious':'bridget','Saints Anne and Joachim, Parents of the Blessed Virgin Mary':'joachim','Saint Rose of Lima, virgin':'rose-lima','The Five Wounds of the Lord':'good-friday','The Holy Child Jesus (Santo Niño)':'santo-nino','Jesus the Nazarene (Nuestro Padre Jesús Nazareno)':'nazareno','Saint Adalbert, Bishop and Martyr, Patron of Poland':'adalbert','Saint Stanislaus Kostka, Religious':'kostka','Saints Cyril, Monk, and Methodius, Bishop':'cyril-methodius','Saint Teresa of Jesus, Virgin':'teresa','Saint Boniface, Bishop and Martyr':'boniface','Saint Nicholas of Flüe, Hermit, Patron of Switzerland':'nicholas-flue','Saint Philip of Jesus, Martyr':'philip-jesus','Saint Andrew Bobola, Priest and Martyr':'bobola','Saints Lawrence Ruiz and Companions, Martyrs':'ruiz'}
def run():
  for k in [k for k,v in O.items() if not os.path.exists(f"img/arte/{v if isinstance(v,str) else k}.webp")]: del O[k]  # só obras com imagem pronta
  days=J('mass/saints/days.json');W=lambda k:k if k in O else ''
  rule=lambda R,t:next((k for r,k in R if re.search(r,t) and k in O),'')
  D={};T2={};cal={}
  for f in sorted(glob.glob('mass/cal/en/*.json')): cal.update(J(f))
  for d,x in cal.items():
    s=days.get(d,{});r=[]
    for F,R in(('OF',OF),('EF',EF)):
      t=(x.get(F) or [''])[0];k=rule(R,t) or ('' if FER.search(t) and not(F=='OF' and d[5:]=='05-01') else next((i for i in s.get(F,[]) if i in O),''))
      if k=='joseph' and d[5:]=='05-01': k=W('joseph-worker') or k
      if F=='OF' and d[5:]=='12-24': k=W('eve')
      if F=='OF' and k and t and not FER.search(t): T2.setdefault(t,k)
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
    Wd[k]=i if i!=k else [w['a'],w['t'],w['y'],w['m'],w['w'],w['h'],w['f']]+([w.get('lic',''),w['r']] if w.get('r') else [w['lic']] if w.get('lic') else [])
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
  miss=sorted({v.get('c',['',''])[0]+' | '+c for c in RG for d,v in J(f'mass/reg/{c}/en.json').items() if v.get('c') and re.match('Feast|Solemnity',v['c'][1] or '') and not T2.get(v['c'][0]) and not any(i in O for i in v.get('s') or [])})
  return Wd,D,RG,miss
# --- páginas fixas das festas (usado por _build/feasts.py) ---
AF_CSS=".f-hd{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:20px 56px;align-items:center}.f-hd>div{display:flex;flex-direction:column;gap:12px}.af{margin:0;min-width:0;max-width:min(520px,44vw)}.af-i{display:block;width:fit-content;max-width:100%;margin:0 auto;padding:7px;border:1px solid #C9A25E;border-radius:4px;background:#3A0005;box-shadow:0 10px 34px rgba(0,0,0,.35);line-height:0}.af-i:focus-visible{outline:3px solid #EAB674;outline-offset:3px}.af img{display:block;width:auto;height:auto;max-width:100%;max-height:min(460px,70vh);border-radius:1px}.af-r .af-i,.af-r img{border-radius:50%!important}.af figcaption{margin:12px auto 0;text-align:center;font-size:15px;line-height:1.4;color:#E5D3B3}.af cite{font-style:italic}@media(max-width:860px){.f-hd{display:flex;flex-direction:column;align-items:stretch}.af{max-width:none}.af img{max-height:72vh}}@media print{.af{display:none}}"
_R=None
def _run():
  global _R
  if _R is None: _R=run()
  return _R
def key(d,form='OF'): return (_run()[1].get(d[2:],'').split(',')+['','',''])[{'OF':0,'EF':1,'BYZ':2}[form]]
def work(k):
  W=_run()[0];w=W.get(k)
  return (w,W[w]) if isinstance(w,str) else (k,w)
def html_fig(k,alt,e):
  import urllib.parse
  i,w=work(k);v=hashlib.md5(open(f'img/arte/{i}.webp','rb').read()).hexdigest()[:8];m=round(720*min(1,w[4]/w[5]))
  c=(e(w[0]) if w[0] else '')+((', ' if w[0] else '')+f'<cite>{e(w[1])}</cite>' if w[1] else '')+(f', {e(w[2])}' if w[2] else '')+(f'. {e(w[3])}' if w[3] else '')+(f'. {e(w[7])}' if len(w)>7 and w[7] else '')
  ar='';pc=f'{50*w[4]/w[5]:.1f}%'
  if len(w)>8 and w[8]==2: ar=f' style="border-radius:50% 50% 0 0/{pc} {pc} 0 0"'
  return f'<figure class="af{" af-r" if len(w)>8 and w[8]==1 else ""}"><a class="af-i"{ar} href="https://commons.wikimedia.org/wiki/File:{urllib.parse.quote(w[6].replace(" ","_"))}" target="_blank" rel="noopener"><img{ar} src="/img/arte/{i}-s.webp?v={v}" srcset="/img/arte/{i}-s.webp?v={v} {m}w, /img/arte/{i}.webp?v={v} {w[4]}w" sizes="(max-width:860px) 92vw, 520px" width="{w[4]}" height="{w[5]}" alt="{e(alt+(": "+w[0] if w[0] else ""))}" fetchpriority="high" decoding="async"></a><figcaption>{c}</figcaption></figure>'
def og(k):
  """img/arte/og/<obra>.jpg, 1200x630: a pintura inteira, com moldura dourada, sobre o bordô do site"""
  i,w=work(k);p=f'img/arte/og/{i}.jpg';src=f'img/arte/{i}.webp'
  sig=hashlib.md5(open(src,'rb').read()).hexdigest()[:8]
  if not os.path.exists(p) or not os.path.exists('_build/arte/og.json') or J('_build/arte/og.json').get(i)!=sig:
    from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
    im=Image.open(src).convert('RGB');bg=im.resize((1200,round(1200*im.height/im.width)));t=max(0,(bg.height-630)//2)
    if bg.height<630: bg=im.resize((round(630*im.width/im.height)+1,630));bg=bg.crop(((bg.width-1200)//2,0,(bg.width-1200)//2+1200,630))
    else: bg=bg.crop((0,t,1200,t+630))
    bg=Image.blend(bg.filter(ImageFilter.GaussianBlur(28)),Image.new('RGB',(1200,630),'#670009'),.72)
    f=im.copy()
    s=min(1120/im.width,566/im.height);f=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x,y=(1200-f.width)//2,(630-f.height)//2;d=ImageDraw.Draw(bg)
    if len(w)>8 and w[8]<3:
      def sh(dr,x0,y0,x1,y1,**k):
        if w[8]==1: dr.ellipse((x0,y0,x1,y1),**k)
        else:
          import math
          R=(x1-x0)/2;pt=[(x0,y1)]+[(x0+R-R*math.cos(math.pi*i/60),y0+R-R*math.sin(math.pi*i/60)) for i in range(61)]+[(x1,y1),(x0,y1)];dr.polygon(pt,fill=k.get('fill'))
          if k.get('outline'): dr.line(pt,fill=k['outline'],width=2)
      m=Image.new('L',f.size,0);sh(ImageDraw.Draw(m),0,0,f.width-1,f.height-1,fill=255);sh(d,x-9,y-9,x+f.width+8,y+f.height+8,fill='#3A0005',outline='#C9A25E',**({'width':2} if w[8]==1 else {}));bg.paste(f,(x,y),m)
    else: d.rectangle((x-9,y-9,x+f.width+8,y+f.height+8),fill='#3A0005',outline='#C9A25E',width=2);bg.paste(f,(x,y))
    os.makedirs('img/arte/og',exist_ok=True);bg.save(p,quality=82,optimize=True,progressive=True)
    o=J('_build/arte/og.json') if os.path.exists('_build/arte/og.json') else {};o[i]=sig;json.dump(o,open('_build/arte/og.json','w'),indent=0,sort_keys=True)
  return f'/{p}?v={sig}'
if __name__=='__main__':
  W,D,R,m=run();print('obras',len(W),'dias',len(D),'js',os.path.getsize('js/arte.js'));print('festas de países sem obra:',m);print('obras não usadas:',sorted(set(O)-set(W)))
