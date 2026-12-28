"""ajustes finais nos dados: palavras da consagração como se ouvem no Brasil e em Portugal; rito da paz com a oração e a saudação do povo"""
import json,glob
dump=lambda o,f:json.dump(o,open(f,'w'),ensure_ascii=False,separators=(',',':'))
C1='TOMAI, TODOS, E COMEI: ISTO É O MEU CORPO, QUE SERÁ ENTREGUE POR VÓS.'
C2='TOMAI, TODOS, E BEBEI: ESTE É O CÁLICE DO MEU SANGUE, O SANGUE DA NOVA E ETERNA ALIANÇA, QUE SERÁ DERRAMADO POR VÓS E POR TODOS PARA REMISSÃO DOS PECADOS. FAZEI ISTO EM MEMÓRIA DE MIM.'
n=0
for f in sorted(glob.glob('mass/data/pt/*.json')):
  x=json.load(open(f));ch=0
  for b in x.get('blocks',x).values():
    if isinstance(b,dict) and b.get('sec')=='eucharist':
      for i,r in b['rows']:
        if r['k']!='conse': continue
        t=C1 if 'MEU CORPO' in r['t'] else C2 if 'CÁLICE' in r['t'] else None
        assert t,(f,r['t'])
        if r['t']!=t: r['t']=t;ch+=1
  if ch: dump(x,f);n+=ch
print('consagração:',n)
PAZ={
'la':('297a271e2','Sacerdos pro pace et unitate Ecclesiæ clara voce orat:','Dómine Jesu Christe, qui dixísti Apóstolis tuis: Pacem relínquo vobis, pacem meam do vobis: ne respícias peccáta nostra, sed fidem Ecclésiæ tuæ; eámque secúndum voluntátem tuam pacificáre et coadunáre dignéris. Qui vivis et regnas in sǽcula sæculórum.','Omnes sibi invicem pacem significant, dicentes:','Pax Dómini sit semper tecum.'),
'pt':('c41ad34f9','O sacerdote reza em voz alta pela paz e pela unidade da Igreja:','Senhor Jesus Cristo, que dissestes aos vossos Apóstolos: Eu vos deixo a paz, eu vos dou a minha paz; não olheis os nossos pecados, mas a fé da vossa Igreja, e dai-lhe, segundo a vossa vontade, a paz e a unidade. Vós que viveis e reinais pelos séculos dos séculos.','Cada um saúda quem está ao seu lado, dizendo:','A paz de Cristo!'),
'it':('1d5cac8fc','Il sacerdote prega ad alta voce per la pace e l’unità della Chiesa:','Signore Gesù Cristo, che hai detto ai tuoi Apostoli: Vi lascio la pace, vi do la mia pace; non guardare ai nostri peccati, ma alla fede della tua Chiesa, e secondo la tua volontà donale pace e unità. Tu che vivi e regni nei secoli dei secoli.','Ciascuno saluta chi gli sta accanto, dicendo:','La pace sia con te.'),
'en':('2d64b0b32','The priest prays aloud for the peace and unity of the Church:','Lord Jesus Christ, you said to your Apostles: Peace I leave you, my peace I give you. Do not regard our sins, but the faith of your Church, and in keeping with your will be pleased to give her peace and gather her into one. You live and reign for ever and ever.','All greet those around them, saying:','Peace be with you.'),
'fr':('70f71db5d','Le prêtre prie à haute voix pour la paix et l’unité de l’Église :','Seigneur Jésus Christ, tu as dit à tes Apôtres : Je vous laisse la paix, je vous donne ma paix. Ne regarde pas nos péchés, mais la foi de ton Église ; selon ta volonté, donne-lui la paix et rassemble-la dans l’unité. Toi qui vis et règnes pour les siècles des siècles.','Chacun salue ses voisins en disant :','La paix du Christ.'),
'de':('cb8dcc89c','Der Priester betet laut um Frieden und Einheit der Kirche:','Herr Jesus Christus, du hast zu deinen Aposteln gesagt: Frieden hinterlasse ich euch, meinen Frieden gebe ich euch. Schau nicht auf unsere Sünden, sondern auf den Glauben deiner Kirche, und schenke ihr nach deinem Willen Frieden und Einheit. Der du lebst und herrschst in alle Ewigkeit.','Alle geben den Umstehenden den Friedensgruß und sagen:','Der Friede sei mit dir.'),
'pl':('98139a709','Kapłan modli się na głos o pokój i jedność Kościoła:','Panie Jezu Chryste, Ty powiedziałeś swoim Apostołom: Pokój zostawiam wam, pokój mój daję wam. Nie patrz na nasze grzechy, lecz na wiarę swojego Kościoła, i według swojej woli obdarz go pokojem i jednością. Ty, który żyjesz i królujesz na wieki wieków.','Każdy pozdrawia stojących obok, mówiąc:','Pokój z tobą.'),
'es':('4dc946c56','El sacerdote ora en voz alta por la paz y la unidad de la Iglesia:','Señor Jesucristo, que dijiste a tus Apóstoles: La paz os dejo, mi paz os doy; no mires nuestros pecados, sino la fe de tu Iglesia, y según tu voluntad concédele la paz y la unidad. Tú que vives y reinas por los siglos de los siglos.','Cada uno saluda a quienes tiene al lado, diciendo:','La paz sea contigo.')}
txt=lambda w,t:{'k':'txt','w':w,'s':[{'t':t,'r':False}]}
rub=lambda t:{'k':'rub','t':t}
for l,(h,r1,p,r2,a) in PAZ.items():
  f=f'mass/data/{l}/core.json';x=json.load(open(f));B=x.get('blocks',x);b=B[h];R=dict(b['rows'])
  assert b['sec']=='communion'
  if b['n']==6:
    assert R[1]['k']=='rub' and R[5]['w']=='P',(l,R)
    N=[R[0],rub(r1),txt('P',p),R[2],R[3],R[4],R[5],rub(r2),txt('A',a)]
    b['rows']=[[i,r] for i,r in enumerate(N)];b['n']=9;dump(x,f)
print('rito da paz: 8 línguas')
