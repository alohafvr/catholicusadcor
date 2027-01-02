# Gera: páginas de entrada em tagalo e croata, páginas "Missa com tradução", calendário curto tl/hr e os
# endereços de compartilhamento /s/<língua>/. Uso (na raiz do site): python3 _build/landing.py
# Rodar de novo depois de publicar novos dias em tagalo/croata (i18n/build.py): atualiza o calendário e a data "pronto até".
import json,re,glob,html,os,datetime as D
S='https://catholicusadcor.com';TODAY=str(D.date.today())
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,s):
  os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf-8').write(s)
e=lambda s:html.escape(s,quote=True)
EV=__import__('hashlib').md5(open('js/entry.js','rb').read()).hexdigest()[:8]
_c={}
def J(l,m):
  if (l,m) not in _c: _c[l,m]=json.load(open(f'mass/data/{l}/{m}.json'))
  return _c[l,m]
def blk(l,ym,h):  # um bloco pode estar no core, no mês ou no mês indicado no próprio código
  for m in('core',ym,f'20{h[:2]}-{h[2:4]}'):
    try: b=J(l,m)
    except FileNotFoundError: continue
    b=b if m=='core' else b['blocks']
    if h in b: return b[h]
  raise KeyError(h)
# --- calendário curto
def cal(l):
  days=set()
  for f in sorted(glob.glob(f'mass/data/{l}/20*.json')):
    m=json.load(open(f));o={}
    for d,r in m['days'].items():
      r=r['OF'];refs=[]
      for h in r['b']:
        b=blk(l,os.path.basename(f)[:7],h)
        if b['sec']=='refs':
          for _,x in b['rows']:
            t=x.get('t') or ''
            if x['k']=='src' and ' · ' in t and ': ' in t: refs=t.split(': ',1)[1].split(' · ');break
      o[d]={'OF':[r['meta']['title'],r['meta']['sub'],r['meta']['color'],refs]};days.add(d)
      if not refs: print('sem leituras no resumo:',l,d)
    if o: wr(f'mass/cal/{l}/'+os.path.basename(f),json.dumps(o,ensure_ascii=False,separators=(',',':')))
  d=D.date(2027,1,1)
  while str(d+D.timedelta(1)) in days: d+=D.timedelta(1)
  return d
UNTIL={l:cal(l) for l in('tl','hr','uk')}
for l in('vi','ja','ko'): cal(l)   # línguas novas: a página não diz 'pronto até'
MTL='Enero Pebrero Marso Abril Mayo Hunyo Hulyo Agosto Setyembre Oktubre Nobyembre Disyembre'.split()
MHR='siječnja veljače ožujka travnja svibnja lipnja srpnja kolovoza rujna listopada studenoga prosinca'.split()
utl=UNTIL['tl'];uhr=UNTIL['hr'];utl=f'ika-{utl.day} ng {MTL[utl.month-1]} {utl.year}';uhr=f'{uhr.day}. {MHR[uhr.month-1]} {uhr.year}.'
MUK='січня лютого березня квітня травня червня липня серпня вересня жовтня листопада грудня'.split();uuk=UNTIL['uk'];uuk=f'{uuk.day} {MUK[uuk.month-1]} {uuk.year} року.'
# --- respostas do povo (domingo comum do Ordinário): mesma posição em todas as línguas
def resp(l):
  o={}
  for i,h in enumerate(J(l,'2027-01')['days']['2027-01-10']['OF']['b']):
    b=blk(l,'2027-01',h)
    for j,r in b['rows']:
      if r['k']=='txt': o[i,j]=''.join(s['t'] for s in r['s'] if not s.get('r'))
  return o
KEYS=[(9,2),(2,2),(9,13),(12,2),(16,4),(16,6),(20,8),(22,2),(24,6)]
CUE={
'pt':['Quando o padre saúda o povo','No Kyrie','Depois do Evangelho','Nas preces','“Corações ao alto”','“Demos graças ao Senhor, nosso Deus”','No abraço da paz','Antes da comunhão','Na despedida'],
'en':['When the priest greets the people','At the Kyrie','After the Gospel','At the prayers of the faithful','“Lift up your hearts”','“Let us give thanks to the Lord our God”','At the sign of peace','Before Communion','At the dismissal'],
'es':['Cuando el sacerdote saluda al pueblo','En el Kyrie','Después del Evangelio','En la oración de los fieles','“Levantemos el corazón”','“Demos gracias al Señor, nuestro Dios”','En el saludo de la paz','Antes de la comunión','En la despedida']}
def table(p,t):
  a,b=resp(p),resp(t)
  return '<ul class="rsp">'+''.join(f'<li><span class="rq">{e(q)}</span><b lang="{p}">{e(a[k])}</b><i>{e(b[k])}</i></li>' for q,k in zip(CUE[t],KEYS))+'</ul>'
CSS='<style>.rsp{list-style:none;margin:6px 0 0;padding:0}.rsp li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr) minmax(0,1.5fr);gap:4px 22px;padding:13px 0;border-top:1px solid #E6D3B8;line-height:1.35}.rsp .rq{font-size:16px;color:#875B39}.rsp b{font-size:20px;color:#8F2937;font-weight:600}.rsp i{font-size:18px;color:#5E4632}.e-txt a{text-decoration:underline;text-underline-offset:3px}@media(max-width:640px){.rsp li{grid-template-columns:1fr}}</style>'
ES=rd('es/misa-de-hoy/index.html')
def part(s,a,b): i=s.index(a);return s[i:s.index(b,i)+len(b)]
BASE={'es':'es/misa-de-hoy/index.html','pt':'pt/missa-diaria/index.html','en':'daily-mass/index.html'}
ALL=[('en','/daily-mass/','English'),('pt','/pt/missa-diaria/','Português (Brasil)'),('es','/es/misa-de-hoy/','Español'),('it','/it/messa-del-giorno/','Italiano'),('fr','/fr/messe-du-jour/','Français'),('de','/de/messe-des-tages/','Deutsch'),('pl','/pl/msza-dnia/','Polski'),('tl','/tl/misa-ngayon/','Tagalog'),('hr','/hr/danasnja-misa/','Hrvatski'),('uk','/uk/mesa-sohodni/','Українська'),('vi','/vi/thanh-le-hom-nay/','Tiếng Việt'),('ja','/ja/kyou-no-misa/','日本語'),('ko','/ko/oneul-misa/','한국어')]
HL={'pt':'pt'}
ALT=''.join(f'<link rel="alternate" hreflang="{HL.get(l,l)}" href="{S}{u}">\n' for l,u,_ in ALL)+f'<link rel="alternate" hreflang="x-default" href="{S}/daily-mass/">\n'
LOC={'pt':'pt_BR','en':'en_US','es':'es_ES','tl':'tl_PH','hr':'hr_HR','uk':'uk_UA','vi':'vi_VN','ja':'ja_JP','ko':'ko_KR'}
def chips(v): return '<div style="display:flex;flex-wrap:wrap;gap:8px">'+''.join(f'<a href="{e(u)}" style="padding:8px 14px;border:1px solid #875B39;border-radius:999px;background:#fff;color:#2A1810;font-size:17px;line-height:1.2;text-decoration:none">{e(n)}</a>' for u,n in v)+'</div>'
def page(path,l,x,head,foot,alt=''):
  url=S+path;s=ES;h=s[:s.index('<body>')]
  h=re.sub(r'<html lang="es">',f'<html lang="{l}">',h)
  h=re.sub(r'(<link rel="alternate"[^>]*>\n)+',lambda m:alt,h)
  h=re.sub(r'<title>.*?</title>',lambda m:f'<title>{e(x["title"])}</title>',h)
  for k in('og:title','twitter:title'): h=re.sub(rf'(="{k}" content=")[^"]*',lambda m:m[1]+e(x['title']),h)
  for k in('description','og:description','twitter:description'): h=re.sub(rf'(="{k}" content=")[^"]*',lambda m:m[1]+e(x['desc']),h)
  h=h.replace(S+'/es/misa-de-hoy/',url).replace('content="es_ES"',f'content="{LOC[l]}"')
  if alt: h=re.sub(r'(<link rel="alternate" hreflang="es" href=")[^"]*',lambda m:m[1]+S+'/es/misa-de-hoy/',h)
  ld=[{"@context":"https://schema.org","@type":"WebPage","name":x['title'],"url":url,"description":x['desc'],"inLanguage":l,"isPartOf":{"@type":"WebSite","@id":S+"/#website","name":"Catholic to the Core","url":S+"/"}}]
  h=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>',h)
  if l=='uk': h=h.replace('</head>','<style>.c2c h1,.c2c h2,.c2c .lbl{font-family:"EB Garamond",Georgia,serif;font-weight:600;text-transform:none;letter-spacing:0}</style></head>')
  if l=='vi': h=h.replace('</head>','<style>.c2c h1,.c2c h2{line-height:1.3!important}</style></head>')
  if l in('ja','ko'): h=h.replace('</head>','<style>.c2c h1,.c2c h2,.c2c h3,.c2c .lbl{font-family:"EB Garamond","Hiragino Mincho ProN","Yu Mincho","Noto Serif CJK JP","AppleMyungjo","Nanum Myeongjo","Noto Serif KR",serif;font-weight:700;text-transform:none;letter-spacing:0}.c2c i,.c2c em,.c2c p,.c2c span{font-style:normal!important}'+('.c2c{word-break:keep-all;overflow-wrap:anywhere}' if l=='ko' else '')+'</style></head>')
  h=h.replace('</head>',CSS+'</head>')
  go=e(x['go'])
  b=f'''<body>
<div class="c2c">
{head}
<section style="background:#670009;color:#fff"><div class="wrap" style="padding-top:48px;padding-bottom:44px;display:flex;flex-direction:column;gap:12px">
<span class="lbl" style="color:#EAB674">{e(x['kick'])}</span>
<h1 class="mh1" style="font-size:52px;line-height:1.05;color:#EAB674">{e(x['h1'])}</h1>
<p style="font-size:21px;font-style:italic;color:#F3E4CF">{e(x['lead'])}</p>
<div style="margin-top:10px"><a class="btn gold" href="{go}" style="font-size:20px;padding:16px 30px">{e(x['btn'])}</a></div>
</div></section>
<section id="entry" data-lang="{l}" data-kind="mass" data-href="{go}" class="wrap" style="padding-top:44px">
<div class="e-box"><h2 class="e-h">{e(x['today'])}</h2><p class="e-date"></p><div class="e-l"><a data-f="OF" href="{go}"><b>{e(x['of'])}</b></a></div>
<div id="entry-w" hidden style="margin-top:26px"><h3>{e(x['next'])}</h3><ul id="entry-week"></ul></div></div></section>
'''
  for hd,body in x['secs']:
    b+=f'<section class="wrap e-txt" style="padding-top:44px;max-width:920px;display:flex;flex-direction:column;gap:16px"><h2 class="e-h">{e(hd)}</h2>{body}</section>\n'
  b+=f'<section class="wrap e-faq" style="padding-top:44px;padding-bottom:56px;max-width:920px">\n<h2 class="e-h">{e(x["faqh"])}</h2>'+''.join(f'<h3>{e(q)}</h3><p>{a}</p>' for q,a in x['faq'])+'</section>\n'
  b+=f'<section style="background:#F3E4CF;border-top:1px solid #D4B794"><div class="wrap" style="padding-top:28px;padding-bottom:32px;display:flex;flex-direction:column;gap:14px">\n<div class="e-lk"><b>{e(x["also"][0])}</b>'+''.join(f'<a href="{u}"{h}>{e(n)}</a>' for u,n,h in x['also'][1])+f'</div><div class="e-lk"><b>{e(x["ol"])}</b>'+''.join(f'<a href="{u}" hreflang="{c}" lang="{c}">{n}</a>' for c,u,n in ALL if c!=l)+'</div></div></section>\n'
  b+=f'<script src="/js/entry.js?v={EV}" defer></script>\n<script src="/js/share.js?v=4" defer></script>\n{foot}\n</div>\n<script src="/js/install.js?v=6a4d7817" defer></script>\n</body>\n</html>\n'
  wr(path.strip('/')+'/index.html',h+b)
P=lambda *t:''.join(f'<p>{x}</p>' for x in t)
hdr=lambda l:part(rd(BASE[l]),'<header','</header>');ftr=lambda l:part(rd(BASE[l]),'<footer','</footer>')
en=' hreflang="en"'
# --- Missa com tradução
PAIR=[
('/pt/missa-em-alemao/','pt',dict(title='Missa em alemão com tradução em português · C2C',desc='Acompanhe no celular a Missa em alemão com a tradução em português embaixo de cada linha: leituras do dia, orações e respostas do povo.',kick='Alemão · Português',h1='Missa em alemão, com tradução em português',lead='Para quem vive na Alemanha, na Áustria ou na Suíça e reza em português',go='/mass/?form=OF&p=de&t=pt',btn='Abrir a Missa de hoje →',today='Hoje',of='Alemão com português →',next='Os próximos dias',
 secs=[('Cada linha em alemão, com o português embaixo',P('A Missa inteira aparece como será rezada em alemão, do sinal da cruz à despedida, com as leituras e o Evangelho do dia. Embaixo de cada linha vem o português. Assim você sabe em que parte a Missa está, entende o que ouve e responde com todos.','Deixe o celular no silencioso e com o brilho baixo.')),('O que o povo responde',P('Estas são as respostas mais comuns. Vale a pena aprendê-las antes de ir.')+table('de','pt'))],
 faqh='Perguntas',faq=[('As palavras são as mesmas que vou ouvir na igreja?','Nas respostas do povo, sim, na maior parte. As leituras são as do dia, mas numa tradução própria do C2C, não oficial: na igreja você ouvirá palavras um pouco diferentes.'),('O calendário é o da Alemanha?','O C2C sugere o país pelo fuso horário do aparelho, e você pode trocá-lo na página da Missa. Alemanha, Áustria e Suíça estão incluídas. As dioceses têm ainda festas próprias, que não estão aqui.'),('Posso inverter, com o português em cima?','Sim. Na página da Missa, o botão ⇅ troca as duas línguas.'),('Preciso pagar ou me cadastrar?','Não. O C2C é grátis e abre no navegador, sem cadastro.')],
 also=('Também no C2C:',[('/pt/missa-diaria/','A Missa de hoje em português',''),('/pt/lectio-divina/','O Evangelho do dia com os Padres da Igreja','')]),ol='Em outras línguas:')),
('/polish-mass-in-english/','en',dict(title='Polish Mass with English translation · C2C',desc='Follow the Mass in Polish on your phone with the English beneath each line: the readings of the day, the prayers and the people’s responses.',kick='Polish · English',h1='The Mass in Polish, with English beneath',lead='For Polish parishes abroad, mixed families and visitors to Poland',go='/mass/?form=OF&p=pl&t=en',btn='Open today’s Mass →',today='Today',of='Polish with English →',next='The next days',
 secs=[('Every line in Polish, with the English under it',P('The whole Mass appears in Polish, from the sign of the cross to the dismissal, with the readings and the Gospel of the day. The English sits beneath each line, so you know where you are, understand what you hear and can answer with everyone else.','Keep your phone on silent and the screen dim.')),('What the people answer',P('These are the most common responses. They are worth learning before you go.')+table('pl','en'))],
 faqh='Questions',faq=[('Are these the words I will hear in church?','For the people’s responses, mostly yes. The readings are those of the day, but in C2C’s own unofficial translation, so the wording in church will differ a little.'),('Does it follow the Polish calendar?','C2C suggests the country from your device’s time zone. If you attend a Polish parish elsewhere, the Mass usually follows the calendar of the country you are in. You can change the country on the Mass page.'),('Can I put the English on top?','Yes. On the Mass page, the ⇅ button swaps the two languages.'),('Do I need to pay or sign up?','No. C2C is free and opens in the browser, with no account.')],
 also=('Also on C2C:',[('/daily-mass/','Today’s Mass in English',''),('/lectio-divina/','Today’s Gospel with the Fathers of the Church','')]),ol='In other languages:')),
('/es/misa-en-ingles/','es',dict(title='Misa en inglés con traducción al español · C2C',desc='Sigue en el móvil la Misa en inglés con la traducción al español debajo de cada línea: lecturas del día, oraciones y respuestas del pueblo.',kick='Inglés · Español',h1='La Misa en inglés, con traducción al español',lead='Para quien vive o viaja donde la Misa es en inglés y reza en español',go='/mass/?form=OF&p=en&t=es',btn='Abrir la Misa de hoy →',today='Hoy',of='Inglés con español →',next='Los próximos días',
 secs=[('Cada línea en inglés, con el español debajo',P('La Misa entera aparece en inglés, desde la señal de la cruz hasta la despedida, con las lecturas y el Evangelio del día. Debajo de cada línea está el español. Así sabes en qué parte va la Misa, entiendes lo que oyes y respondes con todos.','Pon el móvil en silencio y baja el brillo.')),('Lo que responde el pueblo',P('Estas son las respuestas más comunes. Vale la pena aprenderlas antes de ir.')+table('en','es'))],
 faqh='Preguntas',faq=[('¿Son las mismas palabras que oiré en la iglesia?','En las respuestas del pueblo, sí, en su mayor parte. Las lecturas son las del día, pero en una traducción propia de C2C, no oficial: en la iglesia oirás palabras algo distintas.'),('¿Sigue el calendario de Estados Unidos?','Sí. El país se sugiere por la zona horaria del dispositivo, y puedes cambiarlo en la página de la Misa. Para otros países de habla inglesa se usa el calendario general.'),('¿Puedo poner el español arriba?','Sí. En la página de la Misa, el botón ⇅ intercambia los dos idiomas.'),('¿Hay que pagar o registrarse?','No. C2C es gratis y se abre en el navegador, sin registro.')],
 also=('También en C2C:',[('/es/misa-de-hoy/','La Misa de hoy en español',''),('/es/lectio-divina/','El Evangelio de hoy con los Padres de la Iglesia','')]),ol='En otros idiomas:'))]
for p,l,x in PAIR: page(p,l,x,hdr(l),ftr(l))
# --- tagalo e croata
def hf(l,u,n):
  "cabeçalho e rodapé a partir da página espanhola; n = textos"
  h=hdr('es');f=ftr('es');me=l.upper()
  nav=''.join(f'<a href="{a}"{en if x else ""}>{t}{" <small>(EN)</small>" if x else ""}</a>' for a,t,x in n['nav'])
  h=re.sub(r'<nav class="main".*?</nav>',lambda m:f'<nav class="main" aria-label="{n["main"]}">{nav}</nav>',h,flags=re.S).replace('/es/misa-de-hoy/',u)
  f=re.sub(r'<nav aria-label="Explorar">.*?</nav>',lambda m:f'<nav aria-label="{n["exp"]}"><span class="lbl">{n["exp"]}</span>'+''.join(f'<a href="{a}"{en if x else ""}>{t}{" (EN)" if x else ""}</a>' for a,t,x in n['nav'][:4])+'</nav>',f,flags=re.S)
  f=f.replace('Acerca de (EN)',n['about']+' (EN)').replace('Contacto (EN)',n['contact']+' (EN)')
  r=lambda s:s.replace('aria-current="true">ES</b>',f'aria-current="true">{me}</b>')
  return r(h),r(f)
NTL=dict(main='Pangunahing menu',exp='Tuklasin',about='Tungkol sa C2C',contact='Makipag-ugnayan',nav=[('/mass/?form=OF&amp;p=tl','Misa ngayon',0),('/divine-office/','Banal na Oras',1),('/lectio-divina/','Lectio Divina',1),('/rites/','Mga Ritu',1),('/contact/','Makipag-ugnayan',1)])
NHR=dict(main='Glavni izbornik',exp='Istraži',about='O C2C-u',contact='Kontakt',nav=[('/mass/?form=OF&amp;p=hr','Današnja misa',0),('/divine-office/','Časoslov',1),('/lectio-divina/','Lectio Divina',1),('/rites/','Obredi',1),('/contact/','Kontakt',1)])
g=lambda p,t:f'/mass/?form=OF&p={p}&t={t}'
XTL=dict(title='Misa ngayon sa Tagalog: mga pagbasa at Ebanghelyo · C2C',desc='Libre, sa cellphone: ang Misa ngayon sa Tagalog, linya por linya, kasama ang mga pagbasa at ang Ebanghelyo, na may salin sa ibang wika.',kick='Misa sa araw-araw · Tagalog',h1='Ang Misa ngayon sa Tagalog',lead='Nasaan ka man, lagi kang nasa tahanan: iisang Simbahan, iisang pananampalataya',go='/mass/?form=OF&p=tl',btn='Buksan ang Misa ngayon →',today='Ngayon',of='Karaniwang Anyo →',next='Mga susunod na araw',
 secs=[('Nasa ibang bansa ka ba?',P('Maaari mong sundan ang Misa sa wika ng bansang kinaroroonan mo, na may salin sa Tagalog sa ilalim ng bawat linya. Piliin ang wika ng Misa:')+chips([(g('en','tl'),'Ingles + Tagalog'),(g('it','tl'),'Italyano + Tagalog'),(g('es','tl'),'Espanyol + Tagalog'),(g('de','tl'),'Aleman + Tagalog'),(g('fr','tl'),'Pranses + Tagalog')])),
  ('Ang buong Misa, hindi lamang ang mga pagbasa',P('Makikita mo ang bawat linya ng Misa, mula sa tanda ng krus hanggang sa paghayo, kasama ang buong mga pagbasa ng araw. Ilagay sa silent mode ang cellphone bago magsimula ang Misa.'))],
 faqh='Mga tanong',faq=[('Opisyal ba ang salin?','Hindi. Ang mga teksto sa Tagalog ay salin ng C2C mula sa Latin. Maaaring bahagyang iba ang mga salitang maririnig mo sa simbahan. Papalitan ang mga ito ng opisyal na salin kapag ipinahintulot ng Simbahan.'),('Aling mga araw ang handa na?',f'Handa na sa Tagalog ang bawat araw hanggang {utl}. Unti-unti naming idinaragdag ang iba pang mga araw.'),('May bayad ba?','Wala. Libre ang C2C at bumubukas ito sa browser, nang hindi kailangang magrehistro.')],
 also=('Nasa C2C rin (sa Ingles):',[('/divine-office/','Lauds, Vespers and Compline for today',en),('/lectio-divina/','Today’s Gospel with the Fathers of the Church',en)]),ol='Sa ibang wika:')
XHR=dict(title='Današnja misa: čitanja i evanđelje dana · C2C',desc='Besplatno, na mobitelu: današnja misa na hrvatskom, redak po redak, s čitanjima i evanđeljem dana te prijevodom na drugi jezik.',kick='Dnevna misa · Hrvatski',h1='Današnja misa na hrvatskom',lead='Gdje god bio, uvijek si kod kuće: jedna Crkva, jedna vjera',go='/mass/?form=OF&p=hr',btn='Otvori današnju misu →',today='Danas',of='Redoviti oblik →',next='Sljedeći dani',
 secs=[('Živiš li u inozemstvu?',P('Misu možeš pratiti na jeziku zemlje u kojoj živiš, s hrvatskim prijevodom ispod svakog retka. Odaberi jezik mise:')+chips([(g('de','hr'),'Njemački + hrvatski'),(g('en','hr'),'Engleski + hrvatski'),(g('it','hr'),'Talijanski + hrvatski'),(g('fr','hr'),'Francuski + hrvatski'),(g('es','hr'),'Španjolski + hrvatski')])),
  ('Cijela misa, a ne samo čitanja',P('Pred tobom je svaki redak mise, od znaka križa do otpusta, s cjelovitim čitanjima dana. Prije mise stišaj mobitel.'))],
 faqh='Pitanja',faq=[('Je li prijevod službeni?','Nije. Hrvatski tekstovi prijevod su C2C-a s latinskoga. U crkvi ćeš čuti ponešto drukčije riječi. Zamijenit će ih službeni prijevod kad to Crkva dopusti.'),('Koji su dani spremni?',f'Na hrvatskom je spreman svaki dan do {uhr} Ostale dane dodajemo postupno.'),('Plaća li se?','Ne. C2C je besplatan i otvara se u pregledniku, bez registracije.')],
 also=('Također na C2C-u (na engleskom):',[('/divine-office/','Lauds, Vespers and Compline for today',en),('/lectio-divina/','Today’s Gospel with the Fathers of the Church',en)]),ol='Na drugim jezicima:')
XUK=dict(title='Меса сьогодні українською: читання та Євангеліє дня · C2C',desc='Безкоштовно, на телефоні: сьогоднішня Меса українською, рядок за рядком, з читаннями та Євангелієм дня і перекладом іншою мовою.',kick='Щоденна Меса · Українська',h1='Сьогоднішня Меса українською',lead='Де б ти не був, ти завжди вдома: одна Церква, одна віра',go='/mass/?form=OF&p=uk',btn='Відкрити сьогоднішню Месу →',today='Сьогодні',of='Звичайна форма →',next='Наступні дні',
 secs=[('Живете за кордоном?',P('Ви можете стежити за Месою мовою країни, де живете, з українським перекладом під кожним рядком. Виберіть мову Меси:')+chips([(g('de','uk'),'Німецька + українська'),(g('pl','uk'),'Польська + українська'),(g('it','uk'),'Італійська + українська'),(g('en','uk'),'Англійська + українська'),(g('es','uk'),'Іспанська + українська'),(g('pt','uk'),'Португальська + українська'),(g('fr','uk'),'Французька + українська')])),
  ('Уся Меса, а не лише читання',P('Перед вами кожен рядок Меси, від хресного знака до відпусту, з повними читаннями дня. Перед Месою вимкніть звук телефона.'))],
 faqh='Запитання',faq=[('Це Божественна Літургія греко-католиків?','Ні. Українською тут подано Месу римського обряду, у звичайній формі. Божественна Літургія святого Йоана Золотоустого за календарем УГКЦ також є на C2C, але поки що грецькою та іншими мовами, без української.'),('Чи це офіційний переклад?','Ні. Українські тексти — це переклад C2C з латини. У церкві ви почуєте дещо інші слова. Його замінить офіційний переклад, коли це дозволить Церква.'),('Які дні готові?',f'Українською готовий кожен день до {uuk} Інші дні додаємо поступово.'),('Чи треба платити?','Ні. C2C безкоштовний і відкривається в браузері, без реєстрації.')],
 also=('Також на C2C (англійською):',[('/divine-office/','Lauds, Vespers and Compline for today',en),('/lectio-divina/','Today’s Gospel with the Fathers of the Church',en)]),ol='Іншими мовами:')
NUK=dict(main='Головне меню',exp='Досліджуйте',about='Про C2C',contact='Контакт',nav=[('/mass/?form=OF&amp;p=uk','Меса сьогодні',0),('/divine-office/','Часослов',1),('/lectio-divina/','Lectio Divina',1),('/rites/','Обряди',1),('/contact/','Контакт',1)])
# --- vietnamita, japonês e coreano
XVI=dict(title='Thánh Lễ hôm nay: bài đọc và Tin Mừng trong ngày · C2C',desc='Miễn phí, trên điện thoại: Thánh Lễ hôm nay bằng tiếng Việt, từng dòng một, với các bài đọc, Tin Mừng trong ngày và bản dịch sang ngôn ngữ khác.',kick='Thánh Lễ hằng ngày · Tiếng Việt',h1='Thánh Lễ hôm nay bằng tiếng Việt',lead='Dù ở nơi đâu, bạn vẫn luôn ở nhà: một Hội Thánh, một đức tin',go='/mass/?form=OF&p=vi',btn='Mở Thánh Lễ hôm nay →',today='Hôm nay',of='Hình thức thông thường →',next='Những ngày tới',
 secs=[('Bạn đang sống ở nước ngoài?',P('Bạn có thể theo dõi Thánh Lễ bằng ngôn ngữ của nước bạn đang sống, với bản dịch tiếng Việt dưới mỗi dòng. Hãy chọn ngôn ngữ của Thánh Lễ:')+chips([(g('en','vi'),'Tiếng Anh + tiếng Việt'),(g('ja','vi'),'Tiếng Nhật + tiếng Việt'),(g('ko','vi'),'Tiếng Hàn + tiếng Việt'),(g('de','vi'),'Tiếng Đức + tiếng Việt'),(g('fr','vi'),'Tiếng Pháp + tiếng Việt'),(g('pl','vi'),'Tiếng Ba Lan + tiếng Việt')])),
  ('Trọn Thánh Lễ, không chỉ các bài đọc',P('Trước mắt bạn là từng dòng của Thánh Lễ, từ dấu thánh giá đến lời chúc bình an ra về, cùng với trọn các bài đọc trong ngày. Xin tắt chuông điện thoại trước Thánh Lễ.'))],
 faqh='Câu hỏi',faq=[('Đây có phải là bản dịch chính thức không?','Không. Các câu thưa của cộng đoàn theo cách đọc đang dùng tại Việt Nam, nhưng các bài đọc và nhiều lời nguyện là bản dịch của C2C từ tiếng Latinh. Ở nhà thờ, bạn sẽ nghe những lời hơi khác. Bản chính thức sẽ thay thế khi Hội Thánh cho phép.'),('Những ngày nào đã có?','Tiếng Việt mới được thêm vào và chúng tôi đang bổ sung dần từng ngày. Ngày nào chưa có, trang Thánh Lễ sẽ báo cho bạn biết.'),('Lịch phụng vụ là của nước nào?','Ứng dụng gợi ý quốc gia theo múi giờ của thiết bị, và bạn có thể đổi trên trang Thánh Lễ. Lịch Việt Nam mừng lễ Hiển Linh, lễ Thăng Thiên và lễ Mình Máu Thánh Chúa vào Chúa Nhật; các lễ riêng của Việt Nam chưa được thêm vào.'),('Có phải trả tiền không?','Không. C2C miễn phí và mở ngay trong trình duyệt, không cần đăng ký.')],
 also=('Cũng có trên C2C (tiếng Anh):',[('/divine-office/','Lauds, Vespers and Compline for today',en),('/lectio-divina/','Today’s Gospel with the Fathers of the Church',en)]),ol='Ngôn ngữ khác:')
NVI=dict(main='Trình đơn chính',exp='Khám phá',about='Giới thiệu C2C',contact='Liên hệ',nav=[('/mass/?form=OF&amp;p=vi','Thánh Lễ hôm nay',0),('/divine-office/','Kinh Phụng Vụ',1),('/lectio-divina/','Lectio Divina',1),('/rites/','Các nghi lễ',1),('/contact/','Liên hệ',1)])
XJA=dict(title='今日のミサ：朗読と福音 · C2C',desc='無料でスマートフォンから。今日のミサを日本語で一行ずつ、その日の朗読と福音、ほかの言語の翻訳とともに。',kick='毎日のミサ · 日本語',h1='今日のミサを日本語で',lead='どこにいても、あなたの家がある。一つの教会、一つの信仰',go='/mass/?form=OF&p=ja',btn='今日のミサを開く →',today='今日',of='通常形式 →',next='これからの日々',
 secs=[('日本で外国語のミサに、または海外でミサにあずかる方へ',P('ミサのことばの一行ごとに、日本語の訳を下に表示できます。ミサの言語を選んでください。')+chips([(g('en','ja'),'英語＋日本語'),(g('pt','ja'),'ポルトガル語＋日本語'),(g('es','ja'),'スペイン語＋日本語'),(g('tl','ja'),'タガログ語＋日本語'),(g('vi','ja'),'ベトナム語＋日本語'),(g('it','ja'),'イタリア語＋日本語')])),
  ('朗読だけでなく、ミサ全体を',P('十字架のしるしから派遣まで、ミサのすべての行と、その日の朗読の全文が表示されます。ミサの前に、携帯電話の音をお切りください。'))],
 faqh='よくある質問',faq=[('公式の翻訳ですか。','いいえ。会衆の応答は日本の教会で用いられていることばに従っていますが、朗読と多くの祈りはC2Cがラテン語から訳したものです。教会で聞くことばとは少し異なります。教会の許可が得られれば、公式の訳に替えます。'),('どの日が用意されていますか。','日本語は加わったばかりで、少しずつ日を増やしています。まだない日は、ミサのページでお知らせします。'),('どの国の典礼暦ですか。','端末の時間帯から国を推定し、ミサのページで変更できます。日本の暦では、主の公現、主の昇天、キリストの聖体を主日に祝います。日本固有の祝日・記念日はまだ含まれていません。'),('料金はかかりますか。','いいえ。C2Cは無料で、登録なしにブラウザで開けます。')],
 also=('C2Cのほかのページ（英語）：',[('/divine-office/','Lauds, Vespers and Compline for today',en),('/lectio-divina/','Today’s Gospel with the Fathers of the Church',en)]),ol='ほかの言語：')
NJA=dict(main='メインメニュー',exp='見る',about='C2Cについて',contact='お問い合わせ',nav=[('/mass/?form=OF&amp;p=ja','今日のミサ',0),('/divine-office/','教会の祈り',1),('/lectio-divina/','Lectio Divina',1),('/rites/','典礼様式',1),('/contact/','お問い合わせ',1)])
XKO=dict(title='오늘의 미사: 독서와 복음 · C2C',desc='휴대 전화에서 무료로. 오늘의 미사를 한국어로 한 줄씩, 그날의 독서와 복음, 다른 언어 번역과 함께 따라가세요.',kick='매일 미사 · 한국어',h1='한국어로 드리는 오늘의 미사',lead='어디에 있든 당신은 언제나 집에 있습니다. 하나인 교회, 하나인 신앙',go='/mass/?form=OF&p=ko',btn='오늘의 미사 열기 →',today='오늘',of='통상 양식 →',next='다가오는 날들',
 secs=[('외국에 살고 계신가요?',P('지금 사는 나라의 언어로 미사를 따라가면서, 줄마다 아래에 한국어 번역을 볼 수 있습니다. 미사의 언어를 고르세요.')+chips([(g('en','ko'),'영어 + 한국어'),(g('ja','ko'),'일본어 + 한국어'),(g('vi','ko'),'베트남어 + 한국어'),(g('de','ko'),'독일어 + 한국어'),(g('es','ko'),'스페인어 + 한국어'),(g('pt','ko'),'포르투갈어 + 한국어')])),
  ('독서만이 아니라 미사 전체를',P('십자 성호부터 파견까지 미사의 모든 줄이 그날 독서 전문과 함께 나옵니다. 미사 전에 휴대 전화를 무음으로 해 주십시오.'))],
 faqh='자주 묻는 질문',faq=[('공식 번역인가요?','아닙니다. 교우들의 응답은 한국 교회에서 쓰는 말을 따르지만, 독서와 많은 기도는 C2C가 라틴어에서 옮긴 것입니다. 성당에서 듣는 말과 조금 다릅니다. 교회가 허락하면 공식 번역으로 바꾸겠습니다.'),('어느 날이 준비되어 있나요?','한국어는 이제 막 더해졌으며, 날마다 조금씩 늘려 가고 있습니다. 아직 없는 날은 미사 페이지에서 알려 드립니다.'),('어느 나라의 전례력인가요?','기기의 시간대로 나라를 제안하며, 미사 페이지에서 바꿀 수 있습니다. 한국 전례력에서는 주님 공현, 주님 승천, 성체 성혈 대축일을 주일에 지냅니다. 한국 고유 축일은 아직 들어 있지 않습니다.'),('돈을 내야 하나요?','아닙니다. C2C는 무료이며 가입 없이 브라우저에서 열립니다.')],
 also=('C2C의 다른 페이지(영어):',[('/divine-office/','Lauds, Vespers and Compline for today',en),('/lectio-divina/','Today’s Gospel with the Fathers of the Church',en)]),ol='다른 언어:')
NKO=dict(main='주 메뉴',exp='둘러보기',about='C2C 소개',contact='연락처',nav=[('/mass/?form=OF&amp;p=ko','오늘의 미사',0),('/divine-office/','성무일도',1),('/lectio-divina/','Lectio Divina',1),('/rites/','예법',1),('/contact/','연락처',1)])
for l,u,x,n in(('tl','/tl/misa-ngayon/',XTL,NTL),('hr','/hr/danasnja-misa/',XHR,NHR),('uk','/uk/mesa-sohodni/',XUK,NUK),('vi','/vi/thanh-le-hom-nay/',XVI,NVI),('ja','/ja/kyou-no-misa/',XJA,NJA),('ko','/ko/oneul-misa/',XKO,NKO)):
  page(u,l,x,*hf(l,u,n),alt=ALT)
  wr(f'{l}/index.html',f'<!DOCTYPE html>\n<html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(x["h1"])} · C2C</title><link rel="canonical" href="{S}{u}"><meta http-equiv="refresh" content="0;url={u}"></head><body><p><a href="{u}">{e(x["h1"])} →</a></p></body></html>\n')
# --- /s/<língua>/: prévia do WhatsApp na língua certa, e segue para a Missa
for l,u,_ in ALL:
  s=rd(u.strip('/')+'/index.html');t=re.search(r'<title>(.*?)</title>',s)[1];d=re.search(r'name="description" content="([^"]*)',s)[1]
  loc=re.search(r'og:locale" content="([^"]*)',s)[1]
  wr(f's/{l}/index.html',f'''<!DOCTYPE html>
<html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{t}</title><meta name="robots" content="noindex"><meta name="description" content="{d}"><meta name="theme-color" content="#670009">
<meta property="og:site_name" content="Catholic to the Core"><meta property="og:type" content="website"><meta property="og:locale" content="{loc}"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{S}/s/{l}/"><meta property="og:image" content="{S}/img/c2c-share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<script>location.replace("/mass/"+(location.search||"?form=OF&p={l}")+location.hash)</script></head><body style="background:#FBF5EC;font-family:Georgia,serif;padding:24px"><p><a href="/mass/?form=OF&amp;p={l}">{t} →</a></p></body></html>
''')
# --- ligações nas páginas que já existem
FILES=['index.html','pt/index.html']+[u.strip('/')+'/index.html' for l,u,_ in ALL if l not in('tl','hr','uk','vi','ja','ko')]
PL={'en':[('/polish-mass-in-english/','Polish Mass with English translation')],'pt':[('/pt/missa-em-alemao/','Missa em alemão com tradução')],'es':[('/es/misa-en-ingles/','Misa en inglés con traducción')]}
for f in FILES:
  s=rd(f);l=re.search(r'<html lang="(..)',s)[1]
  if 'href="/uk/mesa-sohodni/"' not in s: s=re.sub(r'(<a href="/hr/danasnja-misa/" hreflang="hr" lang="hr"([^>]*)>Hrvatski(: Današnja misa)?</a>)',lambda m:m[1]+f'<a href="/uk/mesa-sohodni/" hreflang="uk" lang="uk"{m[2]}>Українська'+(': Меса сьогодні' if m[3] else '')+'</a>',s)
  for a,c,u,n,t in(('uk','vi','/vi/thanh-le-hom-nay/','Tiếng Việt','Thánh Lễ hôm nay'),('vi','ja','/ja/kyou-no-misa/','日本語','今日のミサ'),('ja','ko','/ko/oneul-misa/','한국어','오늘의 미사')):
    if f'lang="{c}"' not in s: s=re.sub(rf'(<a href="/{a}/[^"]*" hreflang="{a}" lang="{a}"([^>]*)>[^<:]*(:[^<]*)?</a>)',lambda m:m[1]+f'<a href="{u}" hreflang="{c}" lang="{c}"{m[2]}>{n}'+(f': {t}' if m[3] else '')+'</a>',s)
  for c,u in(('tl','/tl/misa-ngayon/'),('hr','/hr/danasnja-misa/'),('uk','/uk/mesa-sohodni/'),('vi','/vi/thanh-le-hom-nay/'),('ja','/ja/kyou-no-misa/'),('ko','/ko/oneul-misa/')):
    s=s.replace(f'href="/mass/?form=OF&amp;p={c}" hreflang="{c}"',f'href="{u}" hreflang="{c}"')
    if f not in('index.html','pt/index.html') and f'rel="alternate" hreflang="{c}"' not in s: s=s.replace('<link rel="alternate" hreflang="x-default"',f'<link rel="alternate" hreflang="{c}" href="{S}{u}">\n<link rel="alternate" hreflang="x-default"',1)
  s=re.sub(r'/js/entry\.js\?v=\w+','/js/entry.js?v='+EV,s)
  s=s.replace('/js/share.js?v=3','/js/share.js?v=4')
  if '/js/share.js' not in s: s=re.sub(r'<script src="/js/install\.js',lambda m:'<script src="/js/share.js?v=4" defer></script>\n'+m[0],s,count=1)
  for u,n in PL.get(l,[]):
    if u not in s: s=re.sub(r'(<div class="e-lk"><b>[^<]*</b>)',lambda m:m[1]+f'<a href="{u}">{n}</a>',s,count=1)
  wr('./'+f,s)
s=rd('mass/index.html')
if '/js/share.js' not in s: s=s.replace('<footer><div class="wrap" id="foot">','<script src="/js/share.js?v=4"></script>\n<footer><div class="wrap" id="foot">',1);wr('./mass/index.html',s)
# --- sitemap
s=rd('sitemap.xml')
for u,p in[(f'/{x}/','0.8') for x in('tl/misa-ngayon','hr/danasnja-misa','uk/mesa-sohodni','vi/thanh-le-hom-nay','ja/kyou-no-misa','ko/oneul-misa')]+[(p,'0.8') for p,_,_ in PAIR]:
  s=re.sub(rf'<url><loc>{re.escape(S+u)}</loc>.*?</url>\n?','',s,flags=re.S)
  s=s.replace('</urlset>',f'<url><loc>{S}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n</urlset>')
wr('./sitemap.xml',s);print('pronto até',UNTIL)
# --- páginas de domingos e festas de 2027 (feasts.py): entram em tagalo e croata os dias já prontos
import subprocess;subprocess.run(['python3','_build/feasts.py','2027'],check=True)
