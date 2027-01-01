# Gera as páginas dos domingos e festas a partir de mass/data. Uso: python3 _build/feasts.py  (na raiz do site)
import json,re,os,html,glob,datetime as D,unicodedata,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import arte as AR;import pascha as PA  # anúncio da Páscoa (Epifania)
# páginas para quem vai à Missa em outra língua: link em cada domingo
PAIRL={'en':('/polish-mass-in-english/','Polish Mass with English translation'),'pt':('/pt/missa-em-alemao/','Missa em alemão com tradução'),'es':('/es/misa-en-ingles/','Misa en inglés con traducción')}
# endereços antigos que passaram a outro: fica uma página que leva ao novo
MOVED={2027:{'fr':{'ier-dimanche-de-careme':'1er-dimanche-de-careme','ier-dimanche-de-l-avent':'1er-dimanche-de-l-avent'},'it':{'sacra-famiglia-di-gesu-maria-e-giuseppe':'santa-famiglia-di-gesu-maria-e-giuseppe'}}}
YEAR=int(sys.argv[1]) if len(sys.argv)>1 else 2027
B='mass/data/';SITE='https://catholicusadcor.com'
L7=['en','pt','es','it','fr','de','pl'];LX=['tl','hr']  # LX: só Forma Ordinária, só os dias já traduzidos (ready.json)
LG=L7+LX
DIR={'en':'daily-mass','pt':'pt/missa-diaria','es':'es/misa-de-hoy','it':'it/messa-del-giorno','fr':'fr/messe-du-jour','de':'de/messe-des-tages','pl':'pl/msza-dnia','tl':'tl/misa-ngayon','hr':'hr/danasnja-misa'}
HL={'pt':'pt'}
RDY={l:json.load(open(f'_build/i18n/{l}/ready.json'))['ranges'] for l in LX}
ok=lambda l,s:l not in RDY or any(a<=s<=b for a,b in RDY[l])
_c={}
def load(l,m):
  if (l,m) not in _c: _c[l,m]=json.load(open(f'{B}{l}/{m}.json'))
  return _c[l,m]
def blk(l,d,h):
  c=load(l,'core')
  if h in c: return c[h]
  b=load(l,d[:7])['blocks']
  if h in b: return b[h]
  return load(l,f'20{h[:2]}-{h[2:4]}')['blocks'][h]
def groups(l,s,f):
  r=load(l,s[:7])['days'][s].get(f);return [r]+r.get('alt',[]) if r else []
txt=lambda x:''.join(s['t'] for s in x.get('s',[]) if not s.get('r'))
e=lambda s:html.escape(s,quote=True)
FE={2027:['01-01','01-06','02-02','02-10','03-19','03-25','03-26','03-27','04-05','05-06','05-27','06-04','06-24','06-29','08-06','09-14','11-01','11-02','11-09','12-08','12-25']}
def dates():
  o={f'{YEAR}-{x}' for x in FE[YEAR]};d=D.date(YEAR,1,1)
  while d.year==YEAR:
    if d.weekday()==6: o.add(str(d))
    d+=D.timedelta(1)
  return sorted(o)
DS=dates()
DSL={l:[s for s in DS if ok(l,s)] for l in LG}
MOV={2027:{'2027-01-03':'2027-01-06','2027-01-06':'2027-01-03','2027-05-09':'2027-05-06','2027-05-06':'2027-05-09','2027-05-30':'2027-05-27','2027-05-27':'2027-05-30'}}[YEAR]
ADV={2027:'2027-11-28'}[YEAR];CY={2027:('B','C')}[YEAR]
cyc=lambda s:CY[1] if s>=ADV else CY[0]
FIXED={'01-01','01-06','02-02','02-10','03-19','03-25','03-26','04-05','06-24','06-29','09-14','11-01','11-02','11-09','12-08','12-25'}
W={'en':'Monday Tuesday Wednesday Thursday Friday Saturday Sunday','pt':'segunda-feira terça-feira quarta-feira quinta-feira sexta-feira sábado domingo','es':'lunes martes miércoles jueves viernes sábado domingo','it':'lunedì martedì mercoledì giovedì venerdì sabato domenica','fr':'lundi mardi mercredi jeudi vendredi samedi dimanche','de':'Montag Dienstag Mittwoch Donnerstag Freitag Samstag Sonntag','pl':'poniedziałek wtorek środa czwartek piątek sobota niedziela','tl':'Lunes Martes Miyerkules Huwebes Biyernes Sabado Linggo','hr':'ponedjeljak utorak srijeda četvrtak petak subota nedjelja'}
M={'en':'January February March April May June July August September October November December','pt':'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro','es':'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre','it':'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre','fr':'janvier février mars avril mai juin juillet août septembre octobre novembre décembre','de':'Januar Februar März April Mai Juni Juli August September Oktober November Dezember','pl':'stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia','tl':'Enero Pebrero Marso Abril Mayo Hunyo Hulyo Agosto Setyembre Oktubre Nobyembre Disyembre','hr':'siječnja veljače ožujka travnja svibnja lipnja srpnja kolovoza rujna listopada studenoga prosinca'}
def dm(l,s):
  d=D.date.fromisoformat(s);m=M[l].split()[d.month-1]
  return {'en':f'{d.day} {m}','pt':f'{d.day}{"º" if d.day==1 else ""} de {m}','es':f'{d.day} de {m}','it':f'{"1º" if d.day==1 else d.day} {m}','fr':f'{"1er" if d.day==1 else d.day} {m}','de':f'{d.day}. {m}','pl':f'{d.day} {m}','tl':f'{m} {d.day}','hr':f'{d.day}. {m}'}[l]
def wd(l,s): return W[l].split()[D.date.fromisoformat(s).weekday()]
# in Italia Ascensione e Corpus Domini si celebrano la domenica: nelle pagine italiane la data italiana viene prima
ITD={2027:{'2027-05-06':'2027-05-09','2027-05-27':'2027-05-30'}}.get(YEAR,{})
def dfull(l,s): return f'{full(l,ITD[s])} (in Italia)' if l=='it' and s in ITD else full(l,s)
def ddm(l,s): return dm(l,ITD[s]) if l=='it' and s in ITD else dm(l,s)
def full(l,s):
  y=s[:4];return {'en':f'{wd(l,s)} {dm(l,s)} {y}','pt':f'{wd(l,s)}, {dm(l,s)} de {y}','es':f'{wd(l,s)}, {dm(l,s)} de {y}','it':f'{wd(l,s)} {dm(l,s)} {y}','fr':f'{wd(l,s)} {dm(l,s)} {y}','de':f'{wd(l,s)}, {dm(l,s)} {y}','pl':f'{wd(l,s)}, {dm(l,s)} {y}','tl':f'{wd(l,s)}, {dm(l,s)}, {y}','hr':f'{wd(l,s)}, {dm(l,s)} {y}.'}[l]
COL={'#5B2C6F':'v','#E8DFC9':'w','#A31621':'r','#D88FA8':'p'}
CN={'en':dict(v='violet',w='white',r='red',p='rose',g='green'),'pt':dict(v='roxo',w='branco',r='vermelho',p='rosa',g='verde'),'es':dict(v='morado',w='blanco',r='rojo',p='rosa',g='verde'),'it':dict(v='viola',w='bianco',r='rosso',p='rosa',g='verde'),'fr':dict(v='violet',w='blanc',r='rouge',p='rose',g='vert'),'de':dict(v='Violett',w='Weiß',r='Rot',p='Rosa',g='Grün'),'pl':dict(v='fioletowy',w='biały',r='czerwony',p='różowy',g='zielony'),'tl':dict(v='lila',w='puti',r='pula',p='rosas',g='berde'),'hr':dict(v='ljubičasta',w='bijela',r='crvena',p='ružičasta',g='zelena')}
T={
'en':dict(tt='{t} {y}{c}: Mass readings',cy=' (Year {})',ye='Year {}',col='Liturgical colour: {}',de='Mass readings for {d}: {r}. Full text, line by line.',ix='Sundays and feasts of {y}: Mass readings',ixd='Mass readings for every Sunday and great feast of {y}, in full, with the 1962 Missal and the Byzantine rite.',ixs='Every Sunday and great feast, with the readings in full',mass='Today’s Mass',open='Follow the whole Mass of this day →',opens='The whole rite, line by line, with a translation under each line.',rd='The readings of the Mass',gc=['The Gloria and the Creed are said.','The Gloria is said; the Creed is not.','The Gloria is not said; the Creed is.','Neither the Gloria nor the Creed is said.'],len='In Lent the Alleluia is replaced by another acclamation.',gf='Today there is no Mass: the Church celebrates the Lord’s Passion with a liturgy of its own.',ot='The same day in the other forms',ef='1962 Missal (Traditional Latin Mass)',byz='Byzantine rite',lec='Lectio Divina on the Gospel, with the Church Fathers',off='Divine Office of the day',src='The passages are those of the day’s lectionary. The English text is C2C’s own translation from the Vulgate, so the wording you hear in church will differ.',of='Official texts',prev='Before',next='Next',mv='In some countries ({c}) {a} is celebrated on {b}. See the readings: ',on='on {}',all='All Sundays and feasts of {y}',upd='',feasts='Great feasts',sundays='Sundays',about='About the feast',home='Sundays and feasts of {y}',homet='The readings of each Sunday and great feast on a page of their own, ready to read ahead or share.'),
'pt':dict(tt='{t} {y}{c}: leituras e Evangelho',cy=' (Ano {})',ye='Ano {}',col='Cor litúrgica: {}',de='Leituras da Missa de {d}: {r}. Texto completo.',ix='Domingos e festas de {y}: leituras da Missa',ixd='As leituras da Missa de todos os domingos e grandes festas de {y}, completas, com o Missal de 1962 e o rito bizantino.',ixs='Todos os domingos e grandes festas, com as leituras completas',mass='Missa de hoje',open='Acompanhar a Missa inteira deste dia →',opens='Todo o rito, linha a linha, com a tradução embaixo de cada linha.',rd='As leituras da Missa',gc=['Dizem-se o Glória e o Creio.','Diz-se o Glória; não se diz o Creio.','Não se diz o Glória; diz-se o Creio.','Não se dizem o Glória nem o Creio.'],len='Na Quaresma, outra aclamação toma o lugar do Aleluia.',gf='Hoje não há Missa: a Igreja celebra a Paixão do Senhor com uma liturgia própria.',ot='O mesmo dia nas outras formas',ef='Missal de 1962 (Missa tridentina)',byz='Rito bizantino',lec='Lectio Divina do Evangelho, com os Padres da Igreja',off='Ofício Divino do dia',src='As passagens são as do lecionário do dia. O texto em português é uma tradução própria do C2C, feita da Vulgata, e por isso difere um pouco do que se ouve na igreja.',of='Textos oficiais',prev='Antes',next='Depois',mv='Em alguns países ({c}), {a} é celebrada {b}. Veja as leituras: ',all='Todos os domingos e festas de {y}',feasts='Grandes festas',sundays='Domingos',about='Sobre a festa',home='Domingos e festas de {y}',homet='As leituras de cada domingo e de cada grande festa numa página própria, para ler com antecedência ou compartilhar.'),
'es':dict(tt='{t} {y}{c}: lecturas y Evangelio',cy=' (Ciclo {})',ye='Ciclo {}',col='Color litúrgico: {}',de='Lecturas de la Misa del {d}: {r}. Texto completo.',ix='Domingos y fiestas de {y}: lecturas de la Misa',ixd='Las lecturas de la Misa de todos los domingos y grandes fiestas de {y}, completas, con el Misal de 1962 y el rito bizantino.',ixs='Todos los domingos y grandes fiestas, con las lecturas completas',mass='Misa de hoy',open='Seguir la Misa entera de este día →',opens='Todo el rito, línea por línea, con la traducción debajo de cada línea.',rd='Las lecturas de la Misa',gc=['Se dicen el Gloria y el Credo.','Se dice el Gloria; no se dice el Credo.','No se dice el Gloria; se dice el Credo.','No se dicen el Gloria ni el Credo.'],len='En Cuaresma, otra aclamación ocupa el lugar del Aleluya.',gf='Hoy no hay Misa: la Iglesia celebra la Pasión del Señor con una liturgia propia.',ot='El mismo día en las otras formas',ef='Misal de 1962 (Misa tridentina)',byz='Rito bizantino',lec='Lectio divina del Evangelio, con los Padres de la Iglesia',off='Oficio divino del día',src='Los pasajes son los del leccionario del día. El texto español es una traducción propia de C2C hecha desde la Vulgata, por lo que difiere algo de lo que se oye en la iglesia.',of='Textos oficiales',prev='Antes',next='Después',mv='En algunos países ({c}), {a} se celebra {b}. Ver las lecturas: ',all='Todos los domingos y fiestas de {y}',feasts='Grandes fiestas',sundays='Domingos',about='Sobre la fiesta',home='Domingos y fiestas de {y}',homet='Las lecturas de cada domingo y de cada gran fiesta en su propia página, para leerlas con antelación o compartirlas.'),
'it':dict(tt='{t} {y}{c}: letture e Vangelo',cy=' (Anno {})',ye='Anno {}',col='Colore liturgico: {}',de='Letture della Messa di {d}: {r}. Testo completo.',ix='Domeniche e feste del {y}: letture della Messa',ixd='Le letture della Messa di tutte le domeniche e le grandi feste del {y}, complete, con il Messale del 1962 e il rito bizantino.',ixs='Tutte le domeniche e le grandi feste, con le letture complete',mass='Messa di oggi',open='Segui tutta la Messa di questo giorno →',opens='Tutto il rito, riga per riga, con la traduzione sotto ogni riga.',rd='Le letture della Messa',gc=['Si dicono il Gloria e il Credo.','Si dice il Gloria; non si dice il Credo.','Non si dice il Gloria; si dice il Credo.','Non si dicono né il Gloria né il Credo.'],len='In Quaresima un’altra acclamazione prende il posto dell’Alleluia.',gf='Oggi non si celebra la Messa: la Chiesa celebra la Passione del Signore con una liturgia propria.',ot='Lo stesso giorno nelle altre forme',ef='Messale del 1962 (Messa tridentina)',byz='Rito bizantino',lec='Lectio divina del Vangelo, con i Padri della Chiesa',off='Ufficio divino del giorno',src='I brani sono quelli del lezionario del giorno. Il testo italiano è una traduzione propria di C2C, fatta dalla Vulgata, e quindi differisce un po’ da quello che si ascolta in chiesa.',of='Testi ufficiali',prev='Prima',next='Dopo',mv='In alcuni Paesi ({c}) {a} si celebra {b}. Vedi le letture: ',all='Tutte le domeniche e le feste del {y}',feasts='Grandi feste',sundays='Domeniche',about='Sulla festa',home='Domeniche e feste del {y}',homet='Le letture di ogni domenica e di ogni grande festa in una pagina propria, da leggere in anticipo o condividere.'),
'fr':dict(tt='{t} {y}{c} : lectures et Évangile',cy=' (année {})',ye='Année {}',col='Couleur liturgique : {}',de='Lectures de la messe du {d} : {r}. Texte intégral.',ix='Dimanches et fêtes de {y} : lectures de la messe',ixd='Les lectures de la messe de tous les dimanches et grandes fêtes de {y}, en entier, avec le missel de 1962 et le rite byzantin.',ixs='Tous les dimanches et les grandes fêtes, avec les lectures en entier',mass='Messe du jour',open='Suivre toute la messe de ce jour →',opens='Tout le rite, ligne par ligne, avec la traduction sous chaque ligne.',rd='Les lectures de la messe',gc=['On dit le Gloria et le Credo.','On dit le Gloria, mais pas le Credo.','On ne dit pas le Gloria, mais on dit le Credo.','On ne dit ni le Gloria ni le Credo.'],len='En Carême, une autre acclamation remplace l’Alléluia.',gf='Aujourd’hui, il n’y a pas de messe : l’Église célèbre la Passion du Seigneur par une liturgie propre.',ot='Le même jour dans les autres formes',ef='Missel de 1962 (messe tridentine)',byz='Rite byzantin',lec='Lectio divina de l’Évangile, avec les Pères de l’Église',off='Office divin du jour',src='Les passages sont ceux du lectionnaire du jour. Le texte français est une traduction propre à C2C, faite sur la Vulgate ; il diffère donc un peu de ce qu’on entend à l’église.',of='Textes officiels',prev='Avant',next='Après',mv='Dans certains pays ({c}), {a} se célèbre {b}. Voir les lectures : ',all='Tous les dimanches et fêtes de {y}',feasts='Grandes fêtes',sundays='Dimanches',about='À propos de la fête',home='Dimanches et fêtes de {y}',homet='Les lectures de chaque dimanche et de chaque grande fête sur leur propre page, à lire à l’avance ou à partager.'),
'de':dict(tt='{t} {y}{c}: Lesungen',cy=' (Lesejahr {})',ye='Lesejahr {}',col='Liturgische Farbe: {}',de='Lesungen der Messe am {d}: {r}. Vollständiger Text.',ix='Sonntage und Feste {y}: Lesungen der Messe',ixd='Die Lesungen der Messe an allen Sonntagen und großen Festen {y}, vollständig, mit dem Messbuch von 1962 und dem byzantinischen Ritus.',ixs='Alle Sonntage und großen Feste mit den vollständigen Lesungen',mass='Messe von heute',open='Die ganze Messe dieses Tages mitlesen →',opens='Der ganze Ritus, Zeile für Zeile, mit der Übersetzung unter jeder Zeile.',rd='Die Lesungen der Messe',gc=['Gloria und Credo werden gesprochen.','Das Gloria wird gesprochen, das Credo nicht.','Das Gloria entfällt, das Credo wird gesprochen.','Gloria und Credo entfallen.'],len='In der Fastenzeit tritt ein anderer Ruf an die Stelle des Halleluja.',gf='Heute wird keine Messe gefeiert: Die Kirche begeht das Leiden des Herrn mit einer eigenen Liturgie.',ot='Derselbe Tag in den anderen Formen',ef='Messbuch von 1962 (tridentinische Messe)',byz='Byzantinischer Ritus',lec='Lectio divina zum Evangelium, mit den Kirchenvätern',off='Stundengebet des Tages',src='Die Schriftstellen sind die des Tages. Der deutsche Text ist eine eigene Übersetzung von C2C aus der Vulgata und weicht deshalb etwas von dem ab, was man in der Kirche hört.',of='Offizielle Texte',prev='Davor',next='Danach',mv='In manchen Ländern ({c}) wird {a} {b} gefeiert. Zu den Lesungen: ',all='Alle Sonntage und Feste {y}',feasts='Große Feste',sundays='Sonntage',about='Zum Fest',home='Sonntage und Feste {y}',homet='Die Lesungen jedes Sonntags und jedes großen Festes auf einer eigenen Seite, zum Vorbereiten oder Teilen.'),
'pl':dict(tt='{t} {y}{c}: czytania i Ewangelia',cy=' (rok {})',ye='Rok {}',col='Kolor liturgiczny: {}',de='Czytania mszalne na {d}: {r}. Pełny tekst.',ix='Niedziele i święta {y}: czytania mszalne',ixd='Czytania mszalne na wszystkie niedziele i wielkie święta {y} roku, w całości, z Mszałem z 1962 roku i rytem bizantyjskim.',ixs='Wszystkie niedziele i wielkie święta z pełnymi czytaniami',mass='Msza na dziś',open='Śledź całą Mszę tego dnia →',opens='Cały obrzęd, wers po wersie, z tłumaczeniem pod każdym wersem.',rd='Czytania mszalne',gc=['Odmawia się Chwała i Wierzę.','Odmawia się Chwała, nie odmawia się Wierzę.','Nie odmawia się Chwała, odmawia się Wierzę.','Nie odmawia się Chwała ani Wierzę.'],len='W Wielkim Poście inna aklamacja zastępuje Alleluja.',gf='Dziś nie sprawuje się Mszy: Kościół obchodzi Mękę Pańską w osobnej liturgii.',ot='Ten sam dzień w innych formach',ef='Mszał z 1962 roku (Msza trydencka)',byz='Ryt bizantyjski',lec='Lectio divina Ewangelii z Ojcami Kościoła',off='Brewiarz na ten dzień',src='Fragmenty są takie jak w lekcjonarzu na ten dzień. Polski tekst to własny przekład C2C z Wulgaty, dlatego różni się nieco od tego, co słychać w kościele.',of='Teksty oficjalne',prev='Wcześniej',next='Później',mv='W niektórych krajach ({c}) uroczystość „{a}” obchodzi się {b}. Zobacz czytania: ',all='Wszystkie niedziele i święta {y}',feasts='Wielkie święta',sundays='Niedziele',about='O święcie',home='Niedziele i święta {y}',homet='Czytania na każdą niedzielę i każde wielkie święto na osobnej stronie, do przeczytania wcześniej lub udostępnienia.'),
'tl':dict(tt='{t} {y}{c}: mga pagbasa sa Misa',cy=' (Taon {})',ye='Taon {}',col='Kulay liturhiko: {}',de='Mga pagbasa sa Misa sa {d}: {r}. Buong teksto.',ix='Mga Linggo at kapistahan ng {y}: mga pagbasa sa Misa',ixd='Ang mga pagbasa sa Misa ng mga Linggo at dakilang kapistahan ng {y}, buo, sa Tagalog.',ixs='Bawat Linggo at dakilang kapistahan, kasama ang buong mga pagbasa',mass='Misa ngayon',open='Sundan ang buong Misa sa araw na ito →',opens='Ang buong rito, bawat linya, na may salin sa ilalim ng bawat isa.',rd='Ang mga pagbasa sa Misa',gc=['Sinasabi ang Papuri sa Diyos at ang Sumasampalataya.','Sinasabi ang Papuri sa Diyos; hindi sinasabi ang Sumasampalataya.','Hindi sinasabi ang Papuri sa Diyos; sinasabi ang Sumasampalataya.','Hindi sinasabi ang Papuri sa Diyos ni ang Sumasampalataya.'],len='Sa Kuwaresma, ibang aklamasyon ang ipinapalit sa Aleluya.',gf='Walang Misa ngayon: ipinagdiriwang ng Simbahan ang Pagpapakasakit ng Panginoon sa sarili nitong liturhiya.',ot='',ef='',byz='',lec='',off='',src='Ang mga sipi ay ang sa leksiyonaryo ng araw. Ang tekstong Tagalog ay sariling salin ng C2C mula sa Latin at hindi opisyal, kaya iba ito sa naririnig sa simbahan.',of='Opisyal na mga teksto',prev='Bago',next='Susunod',mv='Sa ilang bansa ({c}), {a} ay ipinagdiriwang {b}. Tingnan ang mga pagbasa: ',all='Lahat ng Linggo at kapistahan ng {y}',feasts='Mga dakilang kapistahan',sundays='Mga Linggo',about='Tungkol sa kapistahan',home='Mga Linggo at kapistahan ng {y}',homet='Ang mga pagbasa ng bawat Linggo at dakilang kapistahan sa sariling pahina, upang mabasa nang maaga o maibahagi.'),
'hr':dict(tt='{t} {y}.{c}: misna čitanja',cy=' (godina {})',ye='Godina {}',col='Liturgijska boja: {}',de='Misna čitanja za {d}: {r}. Cijeli tekst.',ix='Nedjelje i blagdani {y}.: misna čitanja',ixd='Misna čitanja nedjelja i velikih blagdana {y}., u cijelosti, na hrvatskom.',ixs='Sve nedjelje i veliki blagdani, s cijelim čitanjima',mass='Današnja misa',open='Prati cijelu misu ovoga dana →',opens='Cijeli obred, redak po redak, s prijevodom ispod svakoga retka.',rd='Misna čitanja',gc=['Govori se Slava i Vjerovanje.','Govori se Slava; Vjerovanje se ne govori.','Slava se ne govori; govori se Vjerovanje.','Ne govori se ni Slava ni Vjerovanje.'],len='U korizmi umjesto Aleluja dolazi drugi poklik.',gf='Danas se ne slavi misa: Crkva slavi Muku Gospodnju vlastitim obredom.',ot='',ef='',byz='',lec='',off='',src='Odlomci su iz lekcionara za taj dan. Hrvatski tekst je vlastiti, neslužbeni prijevod C2C-a s latinskoga, pa se razlikuje od onoga što se čuje u crkvi.',of='Službeni tekstovi',prev='Prije',next='Poslije',mv='U nekim zemljama ({c}) {a} slavi se {b}. Pogledajte čitanja: ',all='Sve nedjelje i blagdani {y}.',feasts='Veliki blagdani',sundays='Nedjelje',about='O blagdanu',home='Nedjelje i blagdani {y}.',homet='Čitanja svake nedjelje i svakoga velikog blagdana na vlastitoj stranici, za čitanje unaprijed ili dijeljenje.')}
ART={'en':{'01':'the Epiphany','05a':'the Ascension','05c':'Corpus Christi'},'pt':{'01':'a Epifania','05a':'a Ascensão','05c':'a solenidade de Corpus Christi'},'es':{'01':'la Epifanía','05a':'la Ascensión','05c':'la solemnidad del Corpus Christi'},'it':{'01':'l’Epifania','05a':'l’Ascensione','05c':'il Corpus Domini'},'fr':{'01':'l’Épiphanie','05a':'l’Ascension','05c':'la Fête-Dieu'},'de':{'01':'Erscheinung des Herrn','05a':'Christi Himmelfahrt','05c':'Fronleichnam'},'pl':{'01':'Objawienie Pańskie','05a':'Wniebowstąpienie Pańskie','05c':'Boże Ciało'},'tl':{'01':'ang Pagpapakita ng Panginoon','05a':'ang Pag-akyat ng Panginoon sa Langit','05c':'ang Dakilang Kapistahan ng Katawan at Dugo ni Kristo','pp':'ang Dakilang Kapistahan nina San Pedro at San Pablo','ts':'ang Dakilang Kapistahan ng Lahat ng Banal'},'hr':{'01':'Bogojavljenje','05a':'Uzašašće Gospodinovo','05c':'Tijelovo','pp':'svetkovina svetih Petra i Pavla','ts':'Svi sveti'}}
for _l,(_a,_b) in {'en': ('the solemnity of Saints Peter and Paul', 'All Saints'), 'pt': ('a solenidade de São Pedro e São Paulo', 'a solenidade de Todos os Santos'), 'es': ('la solemnidad de San Pedro y San Pablo', 'la solemnidad de Todos los Santos'), 'it': ('la solennità dei Santi Pietro e Paolo', 'la solennità di Tutti i Santi'), 'fr': ('la solennité des saints Pierre et Paul', 'la Toussaint'), 'de': ('das Hochfest Peter und Paul', 'Allerheiligen'), 'pl': ('Świętych Apostołów Piotra i Pawła', 'Wszystkich Świętych')}.items(): ART[_l].update(pp=_a,ts=_b)
# calendários dos países (mass/reg)
CC='BR PT US DE AT CH FR IT ES MX PL BE CA CM TG PH'.split()
CNM={'en':'Brazil|Portugal|United States|Germany|Austria|Switzerland|France|Italy|Spain|Mexico|Poland|Belgium|Canada|Cameroon|Togo|Philippines','pt':'Brasil|Portugal|Estados Unidos|Alemanha|Áustria|Suíça|França|Itália|Espanha|México|Polônia|Bélgica|Canadá|Camarões|Togo|Filipinas','es':'Brasil|Portugal|Estados Unidos|Alemania|Austria|Suiza|Francia|Italia|España|México|Polonia|Bélgica|Canadá|Camerún|Togo|Filipinas','it':'Brasile|Portogallo|Stati Uniti|Germania|Austria|Svizzera|Francia|Italia|Spagna|Messico|Polonia|Belgio|Canada|Camerun|Togo|Filippine','fr':'Brésil|Portugal|États-Unis|Allemagne|Autriche|Suisse|France|Italie|Espagne|Mexique|Pologne|Belgique|Canada|Cameroun|Togo|Philippines','de':'Brasilien|Portugal|USA|Deutschland|Österreich|Schweiz|Frankreich|Italien|Spanien|Mexiko|Polen|Belgien|Kanada|Kamerun|Togo|Philippinen','pl':'Brazylia|Portugalia|USA|Niemcy|Austria|Szwajcaria|Francja|Włochy|Hiszpania|Meksyk|Polska|Belgia|Kanada|Kamerun|Togo|Filipiny','tl':'Brazil|Portugal|Estados Unidos|Alemanya|Austria|Switzerland|Pransiya|Italya|Espanya|Mehiko|Polonya|Belgium|Canada|Cameroon|Togo|Pilipinas','hr':'Brazil|Portugal|SAD|Njemačka|Austrija|Švicarska|Francuska|Italija|Španjolska|Meksiko|Poljska|Belgija|Kanada|Kamerun|Togo|Filipini'}
CNM={l:dict(zip(CC,v.split('|'))) for l,v in CNM.items()}
REG={c:{l:json.load(open(f'mass/reg/{c}/{l}.json')) for l in L7} for c in CC}
REG['PH']['tl']=json.load(open('mass/reg/PH/tl.json'))   # tagalo: só o calendário das Filipinas
CAL_H={'tl':'Sa bansang ito, ibang Misa ang ipinagdiriwang sa araw na ito:','en':'In these countries another Mass is celebrated on this day:','pt':'Nestes países, neste dia celebra-se outra Missa:','es':'En estos países, este día se celebra otra Misa:','it':'In questi Paesi, in questo giorno si celebra un’altra Messa:','fr':'Dans ces pays, on célèbre ce jour-là une autre messe :','de':'In diesen Ländern wird an diesem Tag eine andere Messe gefeiert:','pl':'W tych krajach tego dnia odprawia się inną Mszę:'}
MVS={'2027-01-03':('01','2027-01-06','2027-01-03','EPI'),'2027-01-06':('01','2027-01-06','2027-01-03','EPI'),'2027-05-06':('05a','2027-05-06','2027-05-09','ASC'),'2027-05-09':('05a','2027-05-06','2027-05-09','ASC'),'2027-05-27':('05c','2027-05-27','2027-05-30','CC'),'2027-05-30':('05c','2027-05-27','2027-05-30','CC'),'2027-06-29':('pp','2027-06-29','2027-07-04','PP'),'2027-07-04':('pp','2027-06-29','2027-07-04','PP'),'2027-11-01':('ts','2027-11-01','2027-11-07','TS'),'2027-11-07':('ts','2027-11-01','2027-11-07','TS')}
def outros(l,s):
  if l in LX and l!='tl': return []  # croata: sem calendários nacionais
  return [(c,REG[c][l][s]['c'][0]) for c in (['PH'] if l=='tl' else CC) if s in REG[c][l] and REG[c][l][s].get('c') and REG[c][l][s]['c'][0]!=title(l,s)]
def onday(l,s):
  w,d=wd(l,s),dm(l,s)
  return {'en':f'{w} {d}','pt':('no ' if w in('domingo','sábado') else 'na ')+f'{w}, {d}','es':f'el {w} {d}','it':f'{w} {d}','fr':f'le {w} {d}','de':f'am {w}, {d}','pl':{'niedziela':'w niedzielę','środa':'w środę','czwartek':'w czwartek'}.get(w,w)+f' {d}','tl':f'sa {w}, {d}','hr':'u '+{'srijeda':'srijedu','subota':'subotu','nedjelja':'nedjelju'}.get(w,w)+f' {d}'}[l]
def slug(t):
  t=t.replace('ß','ss').replace('đ','d').replace('Đ','D').replace('ł','l').replace('Ł','L').replace('º','').replace('œ','oe').replace('æ','ae')
  t=unicodedata.normalize('NFD',t);t=''.join(c for c in t if not unicodedata.combining(c)).lower()
  t=re.sub(r'\((gaudete)\)','',t);t=re.sub(r"[’']",'-',t);t=re.sub(r'[^a-z0-9]+','-',t).strip('-')
  while len(t)>58: t=t.rsplit('-',1)[0]
  return t
MASS=json.loads(re.search(r'const MASS=(\{.*?\});',open('mass/index.html').read()).group(1))
GN={'2027-12-25'}
def masses(l,s):
  g=groups(l,s,'OF')
  if s.endswith('12-25'):
    v=[x for x in groups(l,s[:8]+'24','OF') if x.get('m')=='vig'];k={x.get('m'):x for x in g}
    return [(s[:8]+'24',v[0])]+[(s,k[m]) for m in('night','dawn','day')]
  return [(s,x) for x in g if x.get('m')!='vig'] or [(s,g[0])]
def title(l,s): return (groups(l,s,'OF')[0])['meta']['title']
NN={ # nome corrente (título da página e endereço)
'01-01':dict(tl='Maria, Ina ng Diyos',hr='Sveta Marija Bogorodica'),
'04-05':dict(tl='Pagpapahayag ng Panginoon',hr='Navještenje Gospodnje'),
'03-19':dict(en='Saint Joseph',pt='São José',es='San José',it='San Giuseppe',fr='Saint Joseph',de='Hl. Josef',pl='Święty Józef',tl='San Jose',hr='Sveti Josip'),
'03-25':dict(en='Holy Thursday',pt='Quinta-feira Santa',es='Jueves Santo',it='Giovedì Santo',fr='Jeudi saint',de='Gründonnerstag',pl='Wielki Czwartek',tl='Huwebes Santo',hr='Veliki četvrtak'),
'03-26':dict(en='Good Friday',pt='Sexta-feira Santa',es='Viernes Santo',it='Venerdì Santo',fr='Vendredi saint',de='Karfreitag',pl='Wielki Piątek',tl='Biyernes Santo',hr='Veliki petak'),
'03-28':dict(en='Easter Sunday',pt='Domingo de Páscoa',es='Domingo de Pascua',it='Domenica di Pasqua',fr='Dimanche de Pâques',de='Ostersonntag',pl='Wielkanoc',tl='Linggo ng Pagkabuhay',hr='Uskrs'),
'05-27':dict(en='Corpus Christi',pt='Corpus Christi',es='Corpus Christi',it='Corpus Domini',fr='Fête-Dieu',de='Fronleichnam',pl='Boże Ciało',tl='Corpus Christi',hr='Tijelovo'),
'08-15':dict(en='Assumption of Mary',pt='Assunção de Nossa Senhora',es='Asunción de la Virgen María',it='Assunzione di Maria',fr='Assomption',de='Mariä Himmelfahrt',pl='Wniebowzięcie NMP',tl='Pag-akyat kay Maria sa Langit',hr='Velika Gospa'),
'11-02':dict(en='All Souls’ Day',pt='Finados',es='Día de los Fieles Difuntos',it='Commemorazione dei defunti',fr='Commémoration des défunts',de='Allerseelen',pl='Dzień Zaduszny',tl='Araw ng mga Kaluluwa',hr='Dušni dan'),
'11-21':dict(en='Christ the King',pt='Cristo Rei',es='Cristo Rey',it='Cristo Re',fr='Christ Roi',de='Christkönig',pl='Chrystusa Króla Wszechświata',tl='Kristong Hari',hr='Krist Kralj'),
'12-08':dict(en='Immaculate Conception',pt='Imaculada Conceição',es='Inmaculada Concepción',it='Immacolata Concezione',fr='Immaculée Conception',de='Mariä Empfängnis',pl='Niepokalane Poczęcie NMP',tl='Kalinis-linisang Paglilihi',hr='Bezgrješno začeće'),
'12-25':dict(en='Christmas',pt='Natal',es='Navidad',it='Natale',fr='Noël',de='Weihnachten',pl='Boże Narodzenie',tl='Pasko',hr='Božić')}
name=lambda l,s:NN.get(s[5:],{}).get(l) or re.sub(r' \(Gaudete\)','',title(l,s))
SL={l:{s:slug(name(l,s)) for s in DSL[l]} for l in LG}
for l in LG: assert len(set(SL[l].values()))==len(DSL[l]),(l,[x for x in SL[l].values() if list(SL[l].values()).count(x)>1])
url=lambda l,s:f'/{DIR[l]}/{YEAR}/'+(SL[l][s]+'/' if s else '')
short=lambda t:re.sub(r'(\d+), .*$',r'\1',t)
def color(m): return COL.get(m['color'].upper(),'g')
SA=json.load(open('mass/saints/days.json'));SB={l:json.load(open(f'mass/saints/{l}.json')) for l in L7}
def readings(l,s,g):
  """[(título, ref, [linhas])]"""
  out=[]
  for bi,h in enumerate(g['b']):
    v=blk(l,s,h)
    if v['sec'] not in('word','gospel'): continue
    R=[x for i,x in v['rows']];hd=[x['t'] for x in R if x['k']=='head']
    if not hd: continue
    ref=[x['t'] for x in R if x['k']=='ref'];vs=[x for x in R if x['k']=='txt' and x.get('v')]
    if v['sec']=='gospel' and not vs: continue
    if ref: out.append((hd[0],ref[0],[(x['v'].split(':'),txt(x)) for x in vs],'q:'+g['q'][str(bi)] if str(bi) in g.get('q',{}) else ''))
    else:
      ls=[(x.get('v','').split(':') if x.get('v') else None,txt(x)) for x in R if x['k']=='txt']
      out.append((hd[0],'',ls,'acc'))
  return out
def rhtml(l,s,g,tag='h3'):
  o=[]
  for hd,ref,vs,k in readings(l,s,g):
    o.append(f'<{tag} class="r-h">{e(hd)}'+(f' <span>{e(ref)}</span>' if ref else '')+f'</{tag}>')
    if k=='acc': o.append('<p class="r-p">'+'<br>'.join(e(t) for v,t in vs)+'</p>');continue
    if k[:2]=='q:': o.append(f'<p class="r-p"><b style="color:#8E2433">℟.</b> <b>{e(k[2:])}</b></p>')
    ps=bool(re.match(r'^(Psalm|Psalam|Salm|Sal|Psaume)',ref));ch=None;buf=[]
    for v,t in vs:
      n=v[1] if len(v)>1 else v[0]
      if ch is not None and len(v)>1 and v[0]!=ch: n=f'{v[0]}, {v[1]}'
      if len(v)>1: ch=v[0]
      buf.append(f'<sup>{n}</sup>{e(t.strip())}')
    o.append('<p class="r-p">'+('<br>' if ps else ' ').join(buf)+'</p>')
  return '\n'.join(o)
def refs(l,s,g): return [r for h,r,v,k in readings(l,s,g) if r]
CSS='''<style>.f-w{max-width:820px}.r-h{margin:30px 0 8px!important;font-size:24px!important;color:#670009!important}.r-h span{display:block;font-size:17px;font-weight:400;font-style:italic;color:#875B39}.r-p{font-size:20px;line-height:1.6}.r-p sup{font-size:12px;color:#875B39;margin-right:3px;line-height:0}.f-m{font-size:32px!important;margin-top:44px!important}.f-meta{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:18px;color:#F3E4CF}.f-dot{display:inline-block;width:14px;height:14px;border-radius:99px;border:1.5px solid #EAB674;vertical-align:-1px;margin-right:7px}.f-bc{font-size:16px;color:#EAB674}.f-bc a{color:#EAB674!important}.f-box{background:#fff;border:1px solid #E6D3B8;border-radius:10px;padding:20px 24px;margin-top:28px;font-size:18px}.f-box ul{margin:8px 0 0;padding-left:20px}.f-box li{margin:6px 0}.f-nav{display:flex;flex-wrap:wrap;justify-content:space-between;gap:14px;margin-top:34px;font-size:18px}.f-nav span{display:block;font-size:14px;color:#875B39}.f-ix{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:10px}.f-ix a{display:block;background:#fff;border:1px solid #E6D3B8;border-left:5px solid var(--c);border-radius:8px;padding:12px 16px;height:100%}.f-ix b{display:block;color:#2A1810;font-weight:600;line-height:1.25}.f-ix span{font-size:15px;color:#875B39}@media (max-width:760px){.r-p{font-size:19px}}</style>'''
def frame(l,path,tt,desc,alts,ld,body,im=None):
  h=open(f'{DIR[l]}/index.html').read()
  u=SITE+path
  h=re.sub(r'<title>.*?</title>',lambda m:f'<title>{e(tt)}</title>',h,count=1,flags=re.S)
  h=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+e(desc),h,count=1)
  for p,v in(('og:title',tt),('og:description',desc),('og:url',u)): h=re.sub(r'(<meta property="'+p+r'" content=")[^"]*',lambda m:m[1]+e(v),h,count=1)
  if im:  # imagem de compartilhamento: a pintura da festa
    h=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda m:m[1]+SITE+im[0],h);h=re.sub(r'(<meta name="twitter:image" content=")[^"]*',lambda m:m[1]+SITE+im[0],h);h=re.sub(r'(<meta property="og:image:alt" content=")[^"]*',lambda m:m[1]+e(im[1]),h)
  for p,v in(('twitter:title',tt),('twitter:description',desc)): h=re.sub(r'(<meta name="'+p+r'" content=")[^"]*',lambda m:m[1]+e(v),h,count=1)
  h=re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?','',h)
  al=''.join(f'<link rel="alternate" hreflang="{HL.get(k,k)}" href="{SITE}{alts[k]}">\n' for k in LG if k in alts)+f'<link rel="alternate" hreflang="x-default" href="{SITE}{alts["en"]}">\n'
  h=re.sub(r'<link rel="canonical" href="[^"]*">',lambda m:al+f'<link rel="canonical" href="{u}">',h,count=1)
  h=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>',h,count=1,flags=re.S)
  a=h.index('<style');b=h.index('</head>');h=h[:a]+CSS+(f'<style>{AR.AF_CSS}</style>' if im else '')+'\n'+h[b:]
  a=h.index('</header>')+9;b=h.index('<footer');h=h[:a]+'\n'+body+'\n'+h[b:]
  # línguas do cabeçalho e rodapé apontam para a mesma página
  for k in alts:
    if k!=l: h=re.sub(r'<a href="/'+DIR[k]+r'/"( hreflang="'+k+')',lambda m:f'<a href="{alts[k]}"'+m[1],h)
  p=path.strip('/');os.makedirs(p,exist_ok=True)
  try: old=open(p+'/index.html').read()
  except FileNotFoundError: old=None
  if old!=h: open(p+'/index.html','w').write(h);CHG.add(path)
CHG=set()  # páginas que mudaram nesta execução (o sitemap só troca a data delas)
NM={'en':'English','pt':'Português (Brasil)','es':'Español','it':'Italiano','fr':'Français','de':'Deutsch','pl':'Polski','tl':'Tagalog','hr':'Hrvatski'}
def bc(l,items):
  return {'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':SITE+u} for i,(n,u) in enumerate(items)]}
def build():
  U=[]
  for l in LG:
    t=T[l]
    DL=DSL[l]
    if not DL: continue
    for k,s in enumerate(DL):
      MS=masses(l,s);g0=MS[-1][1] if s.endswith('12-25') else MS[0][1];ti=title(l,s);md=s[5:]
      c='' if md in FIXED else t['cy'].format(cyc(s))
      ty=name(l,s);sfx=' · C2C'
      tt=t['tt'].format(t=ty,y=YEAR,c=c)
      if len(tt)>66 and c: tt=t['tt'].format(t=ty,y=YEAR,c='')
      if len(tt)+len(sfx)<=66: tt+=sfx
      rr=[short(x) for x in refs(l,s,g0)]
      if md=='03-27': rr=[rr[0],rr[2],rr[4],rr[-2] if rr[-2].startswith(('Psal','Sal','Psau')) is False else rr[-3],rr[-1]]
      sep=', ';dd=dfull(l,s) if l!='pl' else re.sub(r'^(niedziel|środ|sobot)a',r'\1ę',full(l,s));desc=t['de'].format(d=dd,r=sep.join(rr))
      if len(desc)>156: desc=t['de'].format(d=dd,r=sep.join([rr[0],rr[-1]]))
      EP=md=='01-06' and YEAR in PA.YR  # Epifania: duas datas e o anúncio da Páscoa
      if EP:
        dsc=lambda r:PA.TX[l]['ds'].format(y=YEAR,r=sep.join(r),p=dm(l,PA.YR[YEAR]['d']['pas']))
        desc=dsc(rr) if len(dsc(rr))<=158 else dsc([rr[0],rr[-1]])
      T0=[x['t'] for h in g0['b'] for i,x in blk(l,s,h)['rows'] if x['k']=='head'];GH=[blk(l,'2027-01-17',h)['rows'][0][1]['t'] for h in groups(l,'2027-01-17','OF')[0]['b'] if blk(l,'2027-01-17',h)['rows'][0][1].get('t')]
      gl=GH[3] in T0;cr=any(x['k']=='tab' for h in g0['b'] for i,x in blk(l,s,h)['rows'] if blk(l,s,h)['sec']=='gospel')
      facts=[]
      if md=='03-26': facts.append(t['gf'])
      elif md!='03-27': facts.append(t['gc'][0 if gl and cr else 1 if gl else 2 if cr else 3])
      lent='2027-02-10'<=s<'2027-03-27'
      if lent and md!='03-26': facts.append(t['len'])
      cc=color(g0['meta']);cx=g0['meta']['color']
      body=['<section style="background:#670009;color:#fff"><div class="wrap" style="padding-top:40px;padding-bottom:38px;display:flex;flex-direction:column;gap:12px">',
       f'<nav class="f-bc" aria-label="breadcrumb"><a href="/{DIR[l]}/">{e(t["mass"])}</a> › <a href="{url(l,None)}">{e(t["home"].format(y=YEAR))}</a></nav>',
       (f'<span class="lbl" style="color:#EAB674">{e(ty)}</span>' if ty.lower() not in ti.lower().replace(' (gaudete)','') else '')+f'<h1 class="mh1" style="font-size:52px;line-height:1.05;color:#EAB674">{e(ti)}</h1>',
       f'<div class="f-meta"><span>{e(dfull(l,s)[0].upper()+dfull(l,s)[1:])}</span>'+(f'<span>{e("Calendario generale: "+full(l,s))}</span>' if l=='it' and s in ITD else '')+(f'<span>{e(PA.TX[l]["m"].format(d=PA.dia(l,wd(l,MVS[s][2]),dm(l,MVS[s][2]),onday(l,MVS[s][2]))))}</span>' if EP else '')+(f'<span>{e(t["ye"].format(cyc(s)))}</span>' if c else '')+f'<span><i class="f-dot" style="background:{cx}"></i>{e(t["col"].format(CN[l][cc]))}</span></div>',
       '</div></section>','<section class="wrap" style="padding-top:36px;padding-bottom:64px"><div class="f-w">',
       f'<div><a class="btn" href="/mass/?{"form=OF&amp;" if l in LX else ""}p={l}{"&amp;c=0" if outros(l,s) else ""}#{s}" style="font-size:19px">{e(t["open"])}</a><p style="margin-top:10px;color:#5E4632">{e(t["opens"])}</p></div>']
      AK=AR.key(s)   # pintura da festa ao lado do título (embaixo, no celular)
      if AK:
        body[0]='<section style="background:#670009;color:#fff"><div class="wrap f-hd" style="padding-top:40px;padding-bottom:38px"><div>'
        body[3]+='</div>'+AR.html_fig(AK,ti,e)
      if EP: body.append(f'<p style="margin-top:16px"><a class="btn out" href="#pascha">{e(PA.TX[l]["j"].format(y=YEAR))}</a></p>')
      ks=(SA.get(s) or {}).get('OF') or []
      ab=[SB[l][x] for x in ks if x in SB[l] and x!='holy-saturday'] if s!='2027-04-04' and l in SB else []
      if ab: body.append(f'<h2 class="f-m">{e(t["about"])}</h2><p class="r-p">{e(ab[0][1])}</p>')
      ot=outros(l,s)
      if s in MVS:
        key,fe,alt,_=MVS[s];cs=[c for c in CC if alt in REG[c]['en'] and REG[c]['en'][alt]['c'][0]==title('en',fe)]
        nota=t['mv'].format(a=ART[l][key],b=onday(l,alt),c=', '.join(CNM[l][c] for c in cs))
        mais=' '+PA.TX[l]['e'] if key=='01' else ''
        if s==fe: body.append(f'<p class="r-p" style="margin-top:22px;font-size:18px">{e(re.sub(r"(?<=[.]) [^.]*: ?$","",nota)+mais)}</p>')
        elif fe in SL[l]: body.append(f'<p class="r-p" style="margin-top:22px;font-size:18px">{e(nota)}<a href="{url(l,fe)}">{e(name(l,fe))}</a>.{e(mais)}</p>')
        else: body.append(f'<p class="r-p" style="margin-top:22px;font-size:18px">{e(nota)}{e(name(l,fe))}.</p>')
      if ot: body.append(f'<div class="f-box" style="margin-top:20px"><b>{e(CAL_H[l])}</b><ul>'+''.join('<li>'+', '.join(f'<a href="/mass/?{"form=OF&amp;" if l in LX else ""}p={l}&amp;c={c}#{s}">{e(CNM[l][c])}</a>' for c,x in ot if x==tt_)+f': {e(tt_)}</li>' for tt_ in dict.fromkeys(x for c,x in ot))+'</ul></div>')
      body.append(f'<h2 class="f-m">{e(t["rd"])}</h2><p class="r-p" style="font-size:18px;color:#5E4632">{e(" ".join(facts))}</p>')
      for sd,g in MS:
        if len(MS)>1:
          nm=MASS.get(g.get('m'),{}).get(l) or g['meta']['title'];body.append(f'<h3 class="f-m" style="color:#2A1810">{e(nm)}'+(f' · {e(dm(l,sd))}' if sd!=s else '')+'</h3>')
        body.append(rhtml(l,sd,g,'h4' if len(MS)>1 else 'h3').replace('<h4 class="r-h">','<h4 class="r-h" style="font-family:\'EB Garamond\',serif">'))
      lk=[x for h in g0['b'][-1:] for i,x in blk(l,s,h)['rows'] if x['k']=='link']
      body.append(f'<p style="margin-top:26px;font-size:16px;color:#875B39">{e(t["src"])}'+(f' {e(t["of"])}: <a href="{e(lk[0]["u"])}" rel="noopener">{e(lk[0].get("a") or lk[0]["t"])}</a>.' if lk and lk[0].get('u') else '')+'</p>')
      if EP: body.append(PA.html(l,YEAR,dm,e))
      cal=json.load(open(f'mass/cal/{l}/{s[:7]}.json'))[s] if l in L7 else {};li=[]
      for f,nm in(('EF',t['ef']),('BYZ',t['byz'])):
        if f in cal:
          r=cal[f][3] if len(cal[f])>3 else [];li.append(f'<li><a href="/mass/?form={f}&amp;p={l}#{s}">{e(nm)}</a>: {e(cal[f][0])}'+(f' <span style="color:#875B39">({e(" · ".join(r))})</span>' if r else '')+'</li>')
      if l in L7:
        li.append(f'<li><a href="/lectio/?p={l}#{s}">{e(t["lec"])}</a></li><li><a href="/office/?p={l}#{s}">{e(t["off"])}</a></li>')
        body.append(f'<div class="f-box"><b>{e(t["ot"])}</b><ul>{"".join(li)}</ul></div>')
      nv=[]
      if k: nv.append(f'<a href="{url(l,DL[k-1])}"><span>← {e(t["prev"])}</span>{e(title(l,DL[k-1]))}</a>')
      if k+1<len(DL): nv.append(f'<a href="{url(l,DL[k+1])}" style="text-align:right;margin-left:auto"><span>{e(t["next"])} →</span>{e(title(l,DL[k+1]))}</a>')
      body.append(f'<nav class="f-nav">{"".join(nv)}</nav><p style="margin-top:26px"><a href="{url(l,None)}">{e(t["all"].format(y=YEAR))}</a></p>'+(f'<p style="margin-top:8px"><a href="{PAIRL[l][0]}">{e(PAIRL[l][1])}</a></p>' if l in PAIRL else ''))
      body.append('<div class="e-lk" lang="mul" style="margin-top:18px;font-size:16px">'+' · '.join(f'<a href="{url(x,s)}" hreflang="{HL.get(x,x)}" lang="{x}">{NM[x]}</a>' for x in LG if x!=l and s in SL[x])+'</div></div></section>')
      p=url(l,s);ld={'@context':'https://schema.org','@graph':[{'@type':'WebPage','@id':SITE+p,'url':SITE+p,'name':tt,'description':desc,'inLanguage':HL.get(l,l),'about':{'@type':'Thing','name':ti},'isPartOf':{'@type':'WebSite','@id':SITE+'/#website','name':'Catholic to the Core','url':SITE+'/'}},bc(l,[(t['mass'],f'/{DIR[l]}/'),(t['home'].format(y=YEAR),url(l,None)),(ti,p)])]}
      frame(l,p,tt,desc,{x:url(x,s) for x in LG if s in SL[x]},ld,'\n'.join(body),(AR.og(AK),ti+(': '+AR.work(AK)[1][0] if AR.work(AK)[1][0] else '')) if AK else None);U.append(p)
    # índice
    def li(s):
      g=masses(l,s)[0][1];return f'<li><a href="{url(l,s)}" style="--c:{g["meta"]["color"]}"><b>{e(title(l,s))}</b><span>{e(dfull(l,s))}</span></a></li>'
    fe=[s for s in DL if s[5:] in {'01-01','01-06','02-10','03-21','03-25','03-26','03-27','03-28','05-06','05-16','05-23','05-27','06-04','06-24','06-29','08-15','11-01','11-02','11-21','11-28','12-08','12-25'}]
    body=['<section style="background:#670009;color:#fff"><div class="wrap" style="padding-top:40px;padding-bottom:38px;display:flex;flex-direction:column;gap:12px">',f'<nav class="f-bc" aria-label="breadcrumb"><a href="/{DIR[l]}/">{e(t["mass"])}</a></nav>',f'<h1 class="mh1" style="font-size:52px;line-height:1.05;color:#EAB674">{e(t["home"].format(y=YEAR))}</h1><p style="font-size:21px;font-style:italic;color:#F3E4CF">{e(t["ixs"])}</p></div></section>',
     f'<section class="wrap" style="padding-top:40px;padding-bottom:64px"><h2 class="f-m" style="margin-top:0!important">{e(t["feasts"])}</h2><ul class="f-ix" style="margin-top:16px">{"".join(li(s) for s in fe)}</ul>',f'<h2 class="f-m">{e(t["all"].format(y=YEAR))}</h2>']
    cur=None;o=[]
    for s in DL:
      if s[:7]!=cur:
        if cur: o.append('</ul>')
        cur=s[:7];mn=M[l].split()[int(s[5:7])-1]
        if l=='pl': mn='styczeń luty marzec kwiecień maj czerwiec lipiec sierpień wrzesień październik listopad grudzień'.split()[int(s[5:7])-1]
        o.append(f'<h3 style="margin:26px 0 10px">{e(mn[0].upper()+mn[1:])}</h3><ul class="f-ix">')
      o.append(li(s))
    body.append(''.join(o)+'</ul><div class="e-lk" lang="mul" style="margin-top:30px;font-size:16px">'+' · '.join(f'<a href="{url(x,None)}" hreflang="{HL.get(x,x)}" lang="{x}">{NM[x]}</a>' for x in LG if x!=l and DSL[x])+'</div></section>')
    p=url(l,None);tt=t['ix'].format(y=YEAR)+' · C2C';ds=t['ixd'].format(y=YEAR)
    ld={'@context':'https://schema.org','@graph':[{'@type':'CollectionPage','@id':SITE+p,'url':SITE+p,'name':tt,'description':ds,'inLanguage':HL.get(l,l),'isPartOf':{'@type':'WebSite','@id':SITE+'/#website','name':'Catholic to the Core','url':SITE+'/'}},bc(l,[(t['mass'],f'/{DIR[l]}/'),(t['home'].format(y=YEAR),p)])]}
    frame(l,p,tt,ds,{x:url(x,None) for x in LG if DSL[x]},ld,'\n'.join(body));U.append(p)
  return U
if __name__=='__main__':
  U=build();json.dump(U,open('/tmp/urls.json','w'));print(len(U),'páginas')
  # bloco nas páginas de entrada e sitemap
  for l in LG:
    if not DSL[l]: continue
    t=T[l];pick=[s for s in DSL[l] if s[5:] in('01-06','02-10','03-25','03-28','05-16','05-27','11-01','12-25')]
    b=(f'<!--feasts--><section class="wrap" style="padding-top:36px"><div class="e-box"><h2 class="e-h"><a href="{url(l,None)}">{e(t["home"].format(y=YEAR))} →</a></h2><p style="font-size:18px;color:#5E4632;margin:8px 0 14px">{e(t["homet"])}</p><div style="display:flex;flex-wrap:wrap;gap:8px">'
      +''.join(f'<a href="{url(l,s)}" style="padding:8px 14px;border:1px solid #875B39;border-radius:999px;background:#fff;color:#2A1810;font-size:16px;line-height:1.2">{e(name(l,s))} <span style="color:#875B39">{e(ddm(l,s))}</span></a>' for s in pick)+'</div></div></section><!--/feasts-->')
    f=f'{DIR[l]}/index.html';h=open(f).read();h=re.sub(r'<!--feasts-->.*?<!--/feasts-->\n?','',h,flags=re.S)
    i=h.index('</section>',h.index('id="entry"'))+10;h=h[:i]+'\n'+b+h[i:];open(f,'w').write(h)
  for l,f in(('en','liturgical-year/index.html'),('pt','pt/ano-liturgico/index.html')):
    t=T[l];h=open(f).read();h=re.sub(r'<!--feasts-->.*?<!--/feasts-->\n?','',h,flags=re.S)
    b=f'<!--feasts--><section class="wrap" style="padding-top:8px;padding-bottom:48px"><p style="font-size:20px"><a class="btn out" href="{url(l,None)}">{e(t["ix"].format(y=YEAR))} →</a></p></section><!--/feasts-->\n'
    i=h.index('<footer');open(f,'w').write(h[:i]+b+h[i:])
  for l,m in MOVED.get(YEAR,{}).items():
    for a,b in m.items():
      sd=next(k for k,v in SL[l].items() if v==b);n=f'{name(l,sd)} {YEAR}';q=f'/{DIR[l]}/{YEAR}/{b}/'
      os.makedirs(f'{DIR[l]}/{YEAR}/{a}',exist_ok=True);open(f'{DIR[l]}/{YEAR}/{a}/index.html','w',encoding='utf-8').write(f'<!DOCTYPE html>\n<html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(n)} · C2C</title><link rel="canonical" href="{SITE}{q}"><meta http-equiv="refresh" content="0;url={q}"></head><body><p><a href="{q}">{e(n)} →</a></p></body></html>\n')
  s=open('sitemap.xml').read();OLD=dict(re.findall(r'<url><loc>'+re.escape(SITE)+r'([^<]*/%d/[^<]*)</loc><lastmod>([^<]*)</lastmod>'%YEAR,s))
  s=re.sub(r'<url><loc>[^<]*/%d/[^<]*</loc>.*?</url>\n?'%YEAR,'',s)
  td=D.date.today().isoformat();add=''.join(f'<url><loc>{SITE}{u}</loc><lastmod>{td if u in CHG or u not in OLD else OLD[u]}</lastmod><priority>{"0.7" if u.endswith(f"/{YEAR}/") else "0.6"}</priority></url>\n' for u in U)
  open('sitemap.xml','w').write(s.replace('</urlset>',add+'</urlset>'))
