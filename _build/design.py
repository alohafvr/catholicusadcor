# Desenho comum do site: põe o css/design.css por último em todas as páginas, iguala os tamanhos de letra a uma
# escala única e acerta o cabeçalho. Roda no começo do ver.py; pode repetir à vontade.
#   Escala: 14 · 17 · 19 · 23 · 30 · 40. Ao escrever páginas novas, qualquer tamanho serve: aqui ele vai para o mais próximo.
import glob,hashlib,re
def esc(v):
  for lim,t in((14.99,14),(17.99,17),(20.99,19),(25.99,23),(35.99,30)):
    if v<=lim:return t
  return 40
RX=re.compile(r'(font-size:\s*(?:calc\()?)([\d.]+)(px)|(\bfont:\s*(?:italic )?(?:\d00 )?)([\d.]+)(px)')
def sizes(s):
  def f(m):
    a,v,b=(m[1],m[2],m[3]) if m[1] else (m[4],m[5],m[6]);return f'{a}{esc(float(v))}{b}'
  return RX.sub(f,s)
def css(s):   # o texto dentro do mapa dos ritos é em unidades do desenho, não em px da tela
  return ''.join(x if '.map' in x.split('{')[0] else sizes(x) for x in re.split(r'(?<=\})',s))
# nome curto no celular: Missa, Ofício, Lectio, Ano, Ritos
W={'en':'Mass|Office|Lectio|Year|Rites','pt':'Missa|Ofício|Lectio|Ano|Ritos','es':'Misa|Oficio|Lectio|Año|Ritos','it':'Messa|Ufficio|Lectio|Anno|Riti','fr':'Messe|Office|Lectio|Année|Rites','de':'Messe|Stundengebet|Lectio|Jahr|Riten','pl':'Msza|Brewiarz|Lectio|Rok|Obrządki','tl':'Misa|Opisyo|Lectio|Taon|Mga Ritu','hr':'Misa|Časoslov|Lectio|Godina|Obredi','uk':'Меса|Часослов|Lectio|Рік|Обряди','vi':'Thánh Lễ|Kinh Phụng Vụ|Lectio|Năm|Nghi lễ','ja':'ミサ|教会の祈り|Lectio|典礼暦|典礼様式','ko':'미사|성무일도|Lectio|전례력|예법'}
K=(r'^/mass/|^/daily-mass/',r'^/office/|^/divine-office/',r'^/lectio',r'liturg',r'rit[eio]|obrz')
def nav(s,l):
  w=W.get(l,W['en']).split('|')
  def one(m):
    if 'data-s=' in m[1]:return m[0]
    h=re.search(r'href="([^"]*)"',m[1])[1]
    for k,n in zip(K,w):
      if re.search(k,h):return f'<a data-s="{n}{" (EN)" if "<small>(EN)" in m[2] and l not in W_LY else ""}"{m[1]}>{m[2]}</a>'
    return m[0]
  return re.sub(r'<nav class="main".*?</nav>',lambda m:re.sub(r'<a((?: [^>]*)?)>(.*?)</a>',one,m[0],flags=re.S),s,count=1,flags=re.S)
W_LY=('es','it','fr','de','pl')   # nestas só o Ano é em inglês; o aviso fica no nome longo
rd=lambda p:open(p,encoding='utf-8').read()
hh=lambda p:hashlib.md5(open(p,'rb').read()).hexdigest()[:8]
def run():
  n=0
  def wr(p,o,s):
    nonlocal n
    if s!=o:open(p,'w',encoding='utf-8').write(s);n+=1
  for p in glob.glob('css/*.css'):
    if p.endswith(('fonts.css','design.css')):continue
    o=rd(p);wr(p,o,css(o))
  for p in('share','install','entry','explain','reader'):
    p=f'js/{p}.js'
    try:o=rd(p)
    except FileNotFoundError:continue
    wr(p,o,sizes(o))
  V={f:hh(f) for f in glob.glob('css/*.css')+['js/nav.js','js/reader.js','js/share.js','js/install.js']}
  for p in glob.glob('**/*.html',recursive=True):
    if p.startswith(('_build','google')):continue
    s=o=rd(p)
    if 'http-equiv="refresh"' in s or '</head>' not in s or p.startswith('s/'):continue
    l=(re.search(r'<html[^>]*\blang="(\w\w)',s) or [0,'en'])[1]
    s=re.sub(r'(<style[^>]*>)(.*?)(</style>)',lambda m:m[1]+css(m[2])+m[3],s,flags=re.S)
    s=re.sub(r'style="[^"]*"',lambda m:sizes(m[0]),s)
    s=re.sub(r'<link rel="stylesheet" href="/css/design\.css[^>]*>\n?','',s)
    s=s.replace('</head>',f'<link rel="stylesheet" href="/css/design.css?v={V["css/design.css"]}">\n</head>',1)
    for f,v in V.items():s=re.sub(rf'/{re.escape(f)}(?:\?v=\w+)?"',f'/{f}?v={v}"',s)
    s=s.replace('<img src="c2c.png" alt="C2C">','<img src="/img/c2c-flat.svg" alt="C2C" width="56" height="36">')
    wr(p,o,nav(s,l))
  return n
if __name__=='__main__':print('páginas e arquivos alterados:',run())
