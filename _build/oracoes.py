"""Orações próprias da forma ordinária com o mesmo latim do Missal de 1962 (coleta, sobre as oferendas, depois da comunhão).
Uso (na raiz do site): python3 -B _build/oracoes.py   → depois i18n/build.py tl hr uk e ver.py
Textos: _build/oracoes/la.txt (latim) e c.txt, o.txt, d.txt (tradução própria do C2C, a partir do latim, não oficial).
Só entram orações com as mesmas palavras nos dois Missais (conferidas em janeiro de 2027); as outras continuam com a caixa
"ver o Missal". Não copiar traduções oficiais. Blocos no core.json com id 'or-…' e 'base' = a caixa que substituem."""
import json,glob,re,os,sys
L=['la','pt','en','de','es','it','fr','pl'];H='_build/oracoes/'
ROM={r:i+1 for i,r in enumerate('I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV XXV XXVI XXVII XXVIII XXIX XXX XXXI XXXII XXXIII XXXIV'.split())}
CON={ # conclusões
'pd':dict(la='Per Dóminum nostrum Jesum Christum, Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus Sancti, Deus, per ómnia sǽcula sæculórum.',
 pt='Por nosso Senhor Jesus Cristo, vosso Filho, que convosco vive e reina, na unidade do Espírito Santo, Deus, por todos os séculos dos séculos.',
 en='Through our Lord Jesus Christ, your Son, who lives and reigns with you in the unity of the Holy Spirit, God, for ever and ever.',
 de='Durch unseren Herrn Jesus Christus, deinen Sohn, der mit dir lebt und herrscht in der Einheit des Heiligen Geistes, Gott, von Ewigkeit zu Ewigkeit.',
 es='Por nuestro Señor Jesucristo, tu Hijo, que vive y reina contigo en la unidad del Espíritu Santo, Dios, por los siglos de los siglos.',
 it='Per il nostro Signore Gesù Cristo, tuo Figlio, che vive e regna con te nell’unità dello Spirito Santo, Dio, per tutti i secoli dei secoli.',
 fr='Par notre Seigneur Jésus Christ, ton Fils, qui vit et règne avec toi dans l’unité du Saint-Esprit, Dieu, pour les siècles des siècles.',
 pl='Przez naszego Pana Jezusa Chrystusa, Twojego Syna, który z Tobą żyje i króluje w jedności Ducha Świętego, Bóg, przez wszystkie wieki wieków.'),
'qt':dict(la='Qui tecum vivit et regnat in unitáte Spíritus Sancti, Deus, per ómnia sǽcula sæculórum.',
 pt='Ele, que convosco vive e reina, na unidade do Espírito Santo, Deus, por todos os séculos dos séculos.',
 en='Who lives and reigns with you in the unity of the Holy Spirit, God, for ever and ever.',
 de='Der mit dir lebt und herrscht in der Einheit des Heiligen Geistes, Gott, von Ewigkeit zu Ewigkeit.',
 es='Él, que vive y reina contigo en la unidad del Espíritu Santo, Dios, por los siglos de los siglos.',
 it='Egli vive e regna con te nell’unità dello Spirito Santo, Dio, per tutti i secoli dei secoli.',
 fr='Lui qui vit et règne avec toi dans l’unité du Saint-Esprit, Dieu, pour les siècles des siècles.',
 pl='On z Tobą żyje i króluje w jedności Ducha Świętego, Bóg, przez wszystkie wieki wieków.'),
'qv':dict(la='Qui vivis et regnas cum Deo Patre in unitáte Spíritus Sancti, Deus, per ómnia sǽcula sæculórum.',
 pt='Vós, que viveis e reinais com Deus Pai, na unidade do Espírito Santo, Deus, por todos os séculos dos séculos.',
 en='Who live and reign with God the Father in the unity of the Holy Spirit, God, for ever and ever.',
 de='Der du mit Gott dem Vater lebst und herrschst in der Einheit des Heiligen Geistes, Gott, von Ewigkeit zu Ewigkeit.',
 es='Tú, que vives y reinas con Dios Padre en la unidad del Espíritu Santo, Dios, por los siglos de los siglos.',
 it='Tu, che vivi e regni con Dio Padre nell’unità dello Spirito Santo, Dio, per tutti i secoli dei secoli.',
 fr='Toi qui vis et règnes avec Dieu le Père dans l’unité du Saint-Esprit, Dieu, pour les siècles des siècles.',
 pl='Ty, który żyjesz i królujesz z Bogiem Ojcem w jedności Ducha Świętego, Bóg, przez wszystkie wieki wieków.'),
'pc':dict(la='Per Christum Dóminum nostrum.',pt='Por Cristo, nosso Senhor.',en='Through Christ our Lord.',de='Durch Christus, unseren Herrn.',es='Por Cristo, nuestro Señor.',it='Per Cristo nostro Signore.',fr='Par le Christ, notre Seigneur.',pl='Przez Chrystusa, Pana naszego.'),
'vr':dict(la='Qui vivis et regnas in sǽcula sæculórum.',pt='Vós, que viveis e reinais pelos séculos dos séculos.',en='Who live and reign for ever and ever.',de='Der du lebst und herrschst in alle Ewigkeit.',es='Tú, que vives y reinas por los siglos de los siglos.',it='Tu, che vivi e regni nei secoli dei secoli.',fr='Toi qui vis et règnes pour les siècles des siècles.',pl='Ty, który żyjesz i królujesz na wieki wieków.')}
CX={('c','ep3'):'qt',('c','palm'):'qt',('c','corp'):'qv',('d','corp'):'vr'}   # as demais: coleta 'pd'; oferendas e comunhão 'pc'
NOTE=dict(la='Textus antiquus, idem ac in Missali anni 1962.',pt='Texto antigo, o mesmo do Missal de 1962. Tradução do C2C, não a oficial.',en='Ancient text, the same as in the 1962 Missal. C2C translation, not the official one.',de='Alter Text, derselbe wie im Messbuch von 1962. C2C-Übersetzung, nicht die amtliche.',es='Texto antiguo, el mismo del Misal de 1962. Traducción de C2C, no la oficial.',it='Testo antico, lo stesso del Messale del 1962. Traduzione C2C, non quella ufficiale.',fr='Texte ancien, le même que dans le Missel de 1962. Traduction C2C, non officielle.',pl='Dawny tekst, ten sam co w Mszale z 1962 r. Przekład C2C, nieoficjalny.')
SUN=dict(la='Oratio dominicæ huius hebdomadæ; in feriis sacerdos aliam eligere potest. ',pt='Oração do domingo desta semana; nos dias de semana o sacerdote pode escolher outra. ',en='Prayer of this week’s Sunday; on weekdays the priest may choose another. ',de='Gebet vom Sonntag dieser Woche; an Wochentagen kann der Priester ein anderes wählen. ',es='Oración del domingo de esta semana; entre semana el sacerdote puede elegir otra. ',it='Orazione della domenica di questa settimana; nei giorni feriali il sacerdote può sceglierne un’altra. ',fr='Oraison du dimanche de cette semaine ; en semaine, le prêtre peut en choisir une autre. ',pl='Modlitwa z niedzieli tego tygodnia; w dni powszednie kapłan może wybrać inną. ')
BASE={'c':('52e231b68',3),'o':('25fe708ba',1),'d':('c0c5bd38b',2)}   # caixa no latim: bloco, linha
# celebração (título em latim) → oração; 'OTn' = domingo n do Tempo Comum e as férias da semana
W={'c':'''In Epiphania Domini=epi|Feria III post Epiphaniam=ep3|In Præsentatione Domini=pres|Feria IV Cinerum=ash|Sabbatum post Cineres=sac
Feria III hebdomadæ 2 Quadragesimæ=l2t|Feria II hebdomadæ 3 Quadragesimæ=l3m|Feria II hebdomadæ 4 Quadragesimæ=l4m|Sabbatum hebdomadæ 4 Quadragesimæ=l4s|Feria VI hebdomadæ 5 Quadragesimæ=l5f
Dominica in Palmis=palm|Feria III Hebdomadæ Sanctæ=htu|Feria IV infra Octavam Paschæ=pwe|Feria V infra Octavam Paschæ=pth|Feria VI infra Octavam Paschæ=pfr|Sabbatum hebdomadæ 7 Paschæ=p7s
Ss.mi Corporis et Sanguinis Christi=corp|Sancti Iustini, martyris=just|In Assumptione Beatæ Mariæ Virginis=ass|Sanctorum Michælis, Gabrielis et Raphælis, archangelorum=mich|Sanctorum Angelorum Custodum=ang
Omnium Sanctorum=sanc|Sancti Andreæ, apostoli=andr|In Conceptione Immaculata Beatæ Mariæ Virginis=imm|Dominica Quarta Adventus=ad4|Dies sexta infra octavam Nativitatis Domini=nat6
OT1=o1|OT2=o2|OT3=o3|OT5=o5|OT7=o7|OT9=o9|OT10=o10|OT12=o12|OT20=o20|OT21=o21|OT27=o27|OT28=o28|OT29=o29|OT30=o30|OT31=o31|OT32=o32|OT34=o34''',
'o':'''Dominica I in Quadragesima=l1|Feria V post Cineres=cin5|Sabbatum hebdomadæ 2 Quadragesimæ=l2s|Feria II hebdomadæ 3 Quadragesimæ=l3m|Feria IV hebdomadæ 3 Quadragesimæ=l3w|Feria V hebdomadæ 4 Quadragesimæ=l4t
Feria VI hebdomadæ 4 Quadragesimæ=l4f|Sabbatum hebdomadæ 4 Quadragesimæ=l4s|Feria III hebdomadæ 5 Quadragesimæ=l5t|Feria IV hebdomadæ 5 Quadragesimæ=l5w|Feria VI hebdomadæ 5 Quadragesimæ=l5f
Feria II infra Octavam Paschæ=pm|Sabbato infra Octavam Paschæ=pa|Feria III hebdomadæ 2 Paschæ=pa|Feria IV hebdomadæ 3 Paschæ=pa|Dominica IV in Paschæ=pa|Feria III hebdomadæ 4 Paschæ=pa|Feria IV hebdomadæ 5 Paschæ=pa|Feria III hebdomadæ 6 Paschæ=pa
Dominica III in Paschæ=pb|Feria III hebdomadæ 3 Paschæ=pb|Feria II hebdomadæ 4 Paschæ=pb|Feria III hebdomadæ 5 Paschæ=pb
Sabbatum hebdomadæ 2 Paschæ=pc|Feria VI hebdomadæ 3 Paschæ=pc|Sabbatum hebdomadæ 4 Paschæ=pc|Feria VI hebdomadæ 5 Paschæ=pc|Sabbatum hebdomadæ 6 Paschæ=pc|Feria V hebdomadæ 7 Paschæ=pc
Feria II hebdomadæ 7 Paschæ=pd|Feria III hebdomadæ 7 Paschæ=pe|Ss.mi Corporis et Sanguinis Christi=corp|Sacratissimi Cordis Iesu=cor|In Transfiguratione Domini=tr|In Assumptione Beatæ Mariæ Virginis=ass
OT2=o2|OT16=o16|OT17=o17|OT18=pc|OT22=o22|OT28=pe|OT33=o33''',
'd':'''In Epiphania Domini=epi|Feria IV Cinerum=ash|Sabbatum post Cineres=cins|Feria III hebdomadæ 1 Quadragesimæ=l1t|Feria V hebdomadæ 1 Quadragesimæ=l1h|Feria V hebdomadæ 2 Quadragesimæ=l2h|Feria VI hebdomadæ 2 Quadragesimæ=l2f
Feria II hebdomadæ 3 Quadragesimæ=l3m|Feria III hebdomadæ 3 Quadragesimæ=l3t|Feria IV hebdomadæ 3 Quadragesimæ=l3w|Sabbatum hebdomadæ 3 Quadragesimæ=l3s|Feria III hebdomadæ 4 Quadragesimæ=l4t|Feria IV hebdomadæ 4 Quadragesimæ=l4w|Sabbatum hebdomadæ 4 Quadragesimæ=l4s
Feria IV Hebdomadæ Sanctæ=hw|Feria V infra Octavam Paschæ=px|Feria III hebdomadæ 2 Paschæ=px|Feria IV hebdomadæ 3 Paschæ=px|Feria III hebdomadæ 4 Paschæ=px|Feria IV hebdomadæ 5 Paschæ=px|Feria III hebdomadæ 6 Paschæ=px
Dominica II in Paschæ=p2|In Annuntiatione Domini=ann|Dominica post Pentecostem Sanctissimæ Trinitatis=trin|Ss.mi Corporis et Sanguinis Christi=corp|In Conceptione Immaculata Beatæ Mariæ Virginis=imm
Feria IV hebdomadæ 1 Adventus=adv|Sabbatum hebdomadæ 1 Adventus=adv|Sabbatum hebdomadæ 2 Adventus=adv|Dominica Tertia Adventus (Gaudete)=adv|Feria IV hebdomadæ 3 Adventus=adv
OT1=o1|OT3=o3|OT4=o4|OT6=o6|OT10=o10|OT14=o14|OT15=o15|OT19=o19|OT30=o30'''}
W={p:dict(x.split('=') for ln in s.split('\n') for x in ln.split('|')) for p,s in W.items()}
MAIN=('','own','day')   # Missas do dia; vigílias, noite, aurora etc. têm orações próprias
def key(t):
  m=re.match(r'Dominica ([IVXL]+) «Per Annum»',t)
  if m: return 'OT%d'%ROM[m[1]]
  m=re.search(r'hebdomadæ (\d+) per annum$',t)
  return 'OT'+m[1] if m else t
def texts():
  T={p:{} for p in 'cod'}
  for ln in open(H+'la.txt',encoding='utf-8'):
    p,k,t=ln.rstrip('\n').split(' ',2);T[p][k]={'la':t}
  for p in 'cod':
    k=None
    for ln in open(H+p+'.txt',encoding='utf-8'):
      ln=ln.rstrip('\n')
      if ln[:1]=='[': k=ln[1:-1]
      elif ln: T[p][k][ln[:2]]=ln[3:]
    for k,v in T[p].items(): assert set(v)==set(L),(p,k,set(L)-set(v))
  return T
J=lambda f:json.load(open(f,encoding='utf-8'))
def save(f,o,raw):
  s=json.dumps(o,ensure_ascii=False,separators=(',',':'))
  if s!=raw: open(f,'w',encoding='utf-8').write(s);return 1
  return 0
def groups(r): return [r]+(r.get('alt') or [])
def run():
  T=texts();used=set();st={};ch=0
  la={};[la.update(J(f)['days']) for f in sorted(glob.glob('mass/data/la/20??-??.json'))]
  core={l:J(f'mass/data/{l}/core.json') for l in L}
  # caixa em cada língua: mesma posição do latim
  dd=next(d for d in sorted(la) if 'OF' in la[d] and all(BASE[p][0] in la[d]['OF']['b'] for p in 'cod')) if any(BASE['c'][0] in x.get('OF',{}).get('b',[]) for x in la.values()) else None
  box={l:{} for l in L}
  for l in L:
    g=J(f'mass/data/{l}/{dd[:7]}.json')['days'][dd]['OF']['b']
    for p in 'cod': box[l][p]=g[la[dd]['OF']['b'].index(BASE[p][0])]
  inv={h:p for p,(h,i) in BASE.items()}
  def plan(rl): # lista de (grupo, posição, id novo) a partir do latim
    o=[]
    for n,g in enumerate(groups(rl)):
      k=key(g['meta']['title']);mn=g.get('m','') in MAIN
      for i,h in enumerate(g['b']):
        p=h.split('-')[1] if h.startswith('or-') else inv.get(h)
        if p is None: continue
        q=W[p].get(k) if mn else None
        if q: nid=f'or-{p}-{q}'+('t' if k.startswith('OT') else '');used.add(nid);o.append((n,i,p,nid));st[p]=st.get(p,0)+1
        else: o.append((n,i,p,None))
    return o
  P={d:plan(x['OF']) for d,x in la.items() if 'OF' in x};tot=sum(len(v) for v in P.values())
  for l in L:
    for f in sorted(glob.glob(f'mass/data/{l}/20??-??.json')):
      raw=open(f,encoding='utf-8').read();m=json.loads(raw)
      for d,x in m['days'].items():
        for n,i,p,nid in P.get(d,[]) if 'OF' in x else []:
          b=groups(x['OF'])[n]['b'];assert b[i]==box[l][p] or b[i].startswith('or-'),(l,d,n,i,b[i]);b[i]=nid or box[l][p]
      ch+=save(f,m,raw)
  for c in sorted(glob.glob('mass/reg/*')):
    rl=J(c+'/la.json');PR={d:plan(x['r']) for d,x in rl.items()}
    for l in L:
      f=f'{c}/{l}.json'
      if not os.path.exists(f): continue
      raw=open(f,encoding='utf-8').read();m=json.loads(raw)
      for d,x in m.items():
        for n,i,p,nid in PR.get(d,[]):
          b=groups(x['r'])[n]['b'];assert b[i]==box[l][p] or b[i].startswith('or-'),(c,l,d,n,i,b[i]);b[i]=nid or box[l][p]
      ch+=save(f,m,raw)
  for l in L:
    raw=open(f'mass/data/{l}/core.json',encoding='utf-8').read();c={k:v for k,v in core[l].items() if not k.startswith('or-')}
    for nid in sorted(used):
      _,p,q=nid.split('-');t=q.endswith('t') and q not in T[p];q=q[:-1] if t else q
      b=json.loads(json.dumps(c[box[l][p]]));ln=BASE[p][1];rows=dict((i,r) for i,r in b['rows']);assert rows[ln]['k']=='proper',(l,nid)
      con=CON[CX.get((p,q),'pd' if p=='c' else 'pc')][l]
      rows[ln]={'k':'txt','w':'P','s':[{'t':T[p][q][l],'r':False},{'t':' '+con,'r':False}]}
      n=max(rows)+1;rows[n]={'k':'rub','t':(SUN[l] if t else '')+NOTE[l]}
      c[nid]={'sec':b['sec'],'n':n+1,'rows':[[i,rows[i]] for i in sorted(rows)],'base':box[l][p]}
    ch+=save(f'mass/data/{l}/core.json',c,raw)
  miss={p:sorted(set(T[p])-{x.split('-')[2] for x in used if x.split('-')[1]==p}-{x.split('-')[2][:-1] for x in used if x.split('-')[1]==p}) for p in 'cod'}
  return dict(blocos=len(used),postas=st,caixas=tot,arquivos=ch,semUso=miss)
if __name__=='__main__': print(run())
