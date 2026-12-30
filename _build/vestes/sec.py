import re,hashlib,html
h=lambda f:hashlib.md5(open(f,'rb').read()).hexdigest()[:8]
EN=dict(id='what-the-priest-wears',t='What the priest wears and why',s='Amice, alb, cincture, stole and chasuble, and the colors of the year',
lead='At the altar the priest acts in the person of Christ, not in his own name. So he covers his own clothes with signs, and for each one there is an old prayer that says what it means. Here they are, in the order in which he puts them on, each with its prayer.',
alt='Engraving in a niche, from the top down, in the order of vesting: amice with its ribbons, white alb with lace, knotted cincture with tassels, stole with crosses, and chasuble',
items=[('Amice','A linen cloth laid on the shoulders, and in earlier times first on the head, like a hood. It asks the priest to guard his eyes and thoughts, so that his mind stays with Christ.','Helmet of salvation','Ephesians 6, 17'),
('Alb','The long white tunic recalls the garment of baptism and the robes washed in the blood of the Lamb. As he puts it on, he asks for a clean heart: it is Christ who makes him worthy to come to the altar.','A heart made white','Revelation 7, 14'),
('Cincture','The cord that ties the alb at the waist. In the Bible, people belt their clothes when they are about to work or set out. The priest asks for purity, and stands ready to serve.','Purity and readiness','Luke 12, 35'),
('Stole','The sign of the ordained minister. The prayer calls it the “stole of immortality”, lost with Adam. It is like the best robe that the father gives back to the prodigal son.','Life given back','Luke 15, 22'),
('Chasuble','The outer vestment, worn over all the others. It covers everything, as charity does, and rests on the shoulders like the yoke of Jesus, which grows lighter the more we love him.','The yoke of Christ','Matthew 11, 30')],
pr=['Lord, place on my head the helmet of salvation, to overcome the assaults of the devil.','Make me white, Lord, and cleanse my heart, so that, made white in the blood of the Lamb, I may have joy without end.','Gird me, Lord, with the belt of purity, and quench the fire of desire in me, so that self-control and chastity may stay with me.','Give me back, Lord, the stole of immortality, which I lost through the sin of our first parent; and though I come unworthy to your holy mystery, let me gain everlasting joy.','Lord, you said: My yoke is easy, and my burden light. Let me carry it in such a way that I obtain your grace.'],
ch='The color speaks too',cols=[('white','White','Light and joy','Christmas, Easter, Mary, and saints who were not martyrs'),('red','Red','Blood and fire','The Passion, Pentecost, apostles and martyrs'),('green','Green','Hope that grows','Ordinary Time'),('violet','Violet','Penance and waiting','Advent and Lent; also Masses for the dead'),('rose','Rose','Joy along the way','Third Sunday of Advent and Fourth of Lent, where it is the custom')],
note='The amice may be left out when the alb covers the neck, and the cincture when the alb fits without it. In the Missal of 1962 the priest also wears the maniple on his left arm, a sign of tears and of work. The vesting prayers come from that Missal and are optional today; the translation is by C2C. Based on the General Instruction of the Roman Missal, nos. 335-347, and on <a href="https://www.vatican.va/content/benedict-xvi/en/homilies/2007/documents/hf_ben-xvi_hom_20070405_messa-crismale.html">Benedict XVI’s homily at the Chrism Mass of 2007</a>.')
PT=dict(id='o-que-o-sacerdote-veste',t='O que o sacerdote veste e por quê',s='Amito, alva, cíngulo, estola e casula, e as cores do ano',
lead='No altar, o sacerdote age na pessoa de Cristo, não em nome próprio. Por isso cobre a sua roupa com sinais, e para cada um há uma oração antiga que diz o que ele significa. Aqui estão, na ordem em que ele os veste, cada um com a sua oração.',
alt='Gravura num nicho, de cima para baixo, na ordem em que se vestem: amito com as fitas, alva branca com renda, cíngulo com nó e borlas, estola com cruzes e casula',
items=[('Amito','Pano de linho posto sobre os ombros e, antigamente, primeiro sobre a cabeça, como um capuz. Pede ao sacerdote que guarde os olhos e os pensamentos, para que a mente fique com Cristo.','Capacete da salvação','Efésios 6, 17'),
('Alva','A túnica branca e comprida lembra a veste do batismo e as vestes lavadas no sangue do Cordeiro. Ao vesti-la, ele pede um coração puro: é Cristo quem o torna digno de se aproximar do altar.','Um coração branco','Apocalipse 7, 14'),
('Cíngulo','O cordão que prende a alva na cintura. Na Bíblia, cinge a roupa quem vai trabalhar ou partir em viagem. O sacerdote pede a pureza e se põe pronto para servir.','Pureza e prontidão','Lucas 12, 35'),
('Estola','O sinal do ministro ordenado. A oração a chama de “estola da imortalidade”, perdida com Adão. É como a melhor veste que o pai devolve ao filho pródigo.','A vida devolvida','Lucas 15, 22'),
('Casula','A veste de fora, posta sobre todas as outras. Cobre tudo, como a caridade, e pousa nos ombros como o jugo de Jesus, que fica mais leve quanto mais o amamos.','O jugo de Cristo','Mateus 11, 30')],
pr=['Senhor, ponde na minha cabeça o capacete da salvação, para vencer os assaltos do demônio.','Tornai-me branco, Senhor, e purificai o meu coração, para que, branqueado no sangue do Cordeiro, eu goze das alegrias eternas.','Cingi-me, Senhor, com o cíngulo da pureza e apagai em mim o fogo da paixão, para que permaneçam em mim a continência e a castidade.','Devolvei-me, Senhor, a estola da imortalidade, que perdi pelo pecado do primeiro pai; e, ainda que eu me aproxime indigno do vosso santo mistério, que eu mereça a alegria eterna.','Senhor, que dissestes: O meu jugo é suave, e o meu fardo é leve, fazei que eu o carregue de modo a alcançar a vossa graça.'],
ch='A cor também fala',cols=[('white','Branco','Luz e alegria','Natal, Páscoa, Maria e santos que não foram mártires'),('red','Vermelho','Sangue e fogo','Paixão, Pentecostes, apóstolos e mártires'),('green','Verde','Esperança que cresce','Tempo Comum'),('violet','Roxo','Penitência e espera','Advento e Quaresma; também Missas pelos falecidos'),('rose','Rosa','Alegria no caminho','3º Domingo do Advento e 4º da Quaresma, onde é costume')],
note='O amito pode ser dispensado quando a alva cobre o pescoço, e o cíngulo quando a alva se ajusta sem ele. No Missal de 1962 o sacerdote usa ainda o manípulo no braço esquerdo, sinal das lágrimas e do trabalho. As orações de paramentação vêm desse Missal e hoje são facultativas; a tradução é do C2C. Com base na Instrução Geral do Missal Romano, nn. 335-347, e na <a href="https://www.vatican.va/content/benedict-xvi/pt/homilies/2007/documents/hf_ben-xvi_hom_20070405_messa-crismale.html">homilia de Bento XVI na Missa do Crisma de 2007</a>.')
POS=[(82.6,9.6),(68.6,33.2),(77.6,42.9),(66.6,59.4),(83.2,79.6)]
def sec(x):
  e=html.escape;v=h('img/vestments.webp')
  o=f'<!-- vs --><details class="xm-dt" id="{x["id"]}"><summary><div><h3 class="xm-h">{x["t"]}</h3><p>{x["s"]}</p></div><i aria-hidden="true"></i></summary><div class="xm-in"><p class="xm-vl">{x["lead"]}</p><figure class="xm-cx xm-vs"><div class="xm-cxa"><div class="xm-cxi"><img src="/img/vestments.webp?v={v}" width="920" height="2484" loading="lazy" alt="{e(x["alt"])}">'
  o+=''.join(f'<span class="n" style="left:{a}%;top:{b}%" aria-hidden="true">{i+1}</span>' for i,(a,b) in enumerate(POS))+'</div></div><figcaption><ol class="xm-cxl">'
  for i,(n,p,s,r) in enumerate(x['items']): o+=f'<li><h4><i aria-hidden="true">{i+1}</i>{n}</h4><p>{p}</p><p class="xm-vp">“{x["pr"][i]}”</p><div class="xm-tg"><span class="xm-po">{s}</span><span class="xm-rf">{r}</span></div></li>'
  o+=f'</ol></figcaption></figure><h4 class="xm-vh">{x["ch"]}</h4><ul class="xm-vc">'
  for k,n,s,p in x['cols']: o+=f'<li><img src="/img/vest-{k}.webp?v={h(f"img/vest-{k}.webp")}" width="260" height="250" loading="lazy" alt=""><div><b>{n}</b><em>{s}</em><p>{p}</p></div></li>'
  return o+f'</ul><p class="xm-note xm-cr">{x["note"]}</p></div></details><!-- /vs -->'
CSS='''
/* vs: what the priest wears (same hand-drawn engraving as the altar section) */
.xm-vl{font-size:19px;line-height:1.5;color:#5E4632;max-width:820px;margin:4px 0 20px!important}
.xm-vs .xm-cxl{gap:22px;align-content:space-between;height:100%}
.xm-vs .xm-tg{margin-top:11px}
.xm-cxl .xm-vp{font-style:italic;color:#8F2937;border-left:3px solid #EAB674;padding-left:14px!important;margin-top:9px!important}
.xm .xm-vh{margin:32px 0 16px;font-size:25px;color:#670009}
.xm-vc{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}
.xm-vc li{background:#FFF6EB;border:1px solid #E6D3B8;border-radius:14px;padding:16px 14px 18px;text-align:center}
.xm-vc img{display:block;width:100%;max-width:118px;height:auto;margin:0 auto 12px}
.xm-vc b{display:block;font-size:20px;line-height:1.2;color:#2A1810}
.xm-vc em{display:block;font-size:17px;line-height:1.3;color:#8F2937;margin-top:3px}
.xm-vc p{font-size:16px;line-height:1.35;color:#5E4632;margin-top:8px}
@media(max-width:900px){.xm-vc{grid-template-columns:minmax(0,1fr);gap:10px}.xm-vc li{display:grid;grid-template-columns:84px minmax(0,1fr);gap:16px;align-items:center;text-align:left;padding:12px 16px 12px 12px}.xm-vc img{margin:0}.xm-vc p{margin-top:4px}.xm-vl{padding:0 6px!important}}
'''
s=open('css/explain.css').read();s=re.sub(r'\n/\* vs: .*?(?=\n/\* home style|\Z)','',s,flags=re.S);s=s.rstrip('\n')+CSS;open('css/explain.css','w').write(s)
for f,x in(('index.html',EN),('pt/index.html',PT)):
  s=open(f).read();s=re.sub(r'\n?<!-- vs -->.*?<!-- /vs -->','',s,flags=re.S);assert s.count('<!-- /cx -->')==1
  s=s.replace('<!-- /cx -->','<!-- /cx -->\n'+sec(x));s=re.sub(r'explain\.css\?v=[a-z0-9]+','explain.css?v='+h('css/explain.css'),s);open(f,'w').write(s)
