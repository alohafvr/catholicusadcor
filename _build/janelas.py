"""Medidas das janelas em alemão (Schott) → mass/jan/schott.json
Uso (na raiz do site): python3 -B _build/janelas.py   (o ver.py grava a versão no js/janela.js)
_build/janelas/schott.txt: por pasta do site do Schott, página:coleta/oferendas/antífona/depois da comunhão, cada uma com
"topo,altura" em pixels, medidos numa moldura de 360 px de largura (janeiro de 2027). Só posições, nenhum texto.
Se o Schott mudar o desenho das páginas, as janelas mostram o lugar errado: medir de novo, a partir do próprio site, abrindo
cada página numa moldura de 360 px com scrolling="no" e lendo a posição do primeiro ao último parágrafo de cada oração.
Nos dias de semana do Tempo Comum, oferendas/antífona/comunhão vêm do domingo da semana."""
import json,re,datetime as dt,os
D=dt.date;WD=['Montag','Dienstag','Mittwoch','Donnerstag','Freitag','Samstag','Sonntag'];MO='Januar Februar Maerz April Mai Juni Juli August September Oktober November Dezember'.split()
def pages():
  P={}
  for ln in open('_build/janelas/schott.txt',encoding='utf-8'):
    d,r=ln.rstrip('\n').split('|')
    for x in r.split(';'):
      if x:
        n,v=x.split(':');P[f'/{d}/{n}.htm']={k:[int(z) for z in a.split(',')] for k,a in zip('COAD',v.split('/')) if a}
  return P
Y={2027:dict(ash=D(2027,2,10),east=D(2027,3,28),adv=D(2027,11,28),bap=D(2027,1,10),c='B'),2028:dict(ash=D(2028,3,1),east=D(2028,4,16),adv=D(2028,12,3),bap=D(2028,1,9),c='C')}
XM={'01-01':'oktavtag','01-06':'erscheinung','01-07':'januar_7_post','01-08':'januar_8','01-09':'januar_9','01-03':'januar_3','01-04':'januar_4','01-05':'januar_5','12-25':'weihnachten_tag','12-29':'oktav_29','12-30':'oktav_30','12-31':'oktav_31'}
OV={'2027-02-23':'fastenzeit/woche2/Dienstag','2028-04-07':'fastenzeit/woche5/Freitag','2027-01-03':'weihnachtszeit/sonntag2_post','2028-01-02':'weihnachtszeit/sonntag2_post','2027-12-26':'weihnachtszeit/heilige_familieB','2028-12-31':'weihnachtszeit/heilige_familieB','2027-04-05':'proprium/Maerz25','2028-03-20':'proprium/Maerz19','2027-08-15':'proprium/August15','2028-08-06':'proprium/August06'}
def path(d,P):
  y=Y[d.year];k=d.isoformat();w=WD[d.weekday()];su=w=='Sonntag';c=y['c'] if d<y['adv'] else {'B':'C','C':'A'}[y['c']];ot=None
  E=y['east'];n=(d-E).days
  if k in OV: return '/'+OV[k]+'.htm',None
  pr=f'/proprium/{MO[d.month-1]}{d.day:02d}.htm'
  if d==y['bap']: q='weihnachtszeit/taufe_'+c
  elif k[5:] in XM and (d<y['bap'] or d.month==12): q='weihnachtszeit/'+XM[k[5:]]
  elif y['ash']<=d<E:
    if d==y['ash']: q='fastenzeit/Aschermittwoch'
    elif d<y['ash']+dt.timedelta(4): q=f'fastenzeit/{w}_nach'
    elif n>=-7: q={-7:'fastenzeit/karwoche/Palmsonntag'+c,-3:'fastenzeit/karwoche/donnerstag/Abendmahl',-2:None,-1:None}.get(n,'fastenzeit/karwoche/'+w)
    else: q=f"fastenzeit/woche{((d-y['ash']).days-4)//7+1}/{w}"+(c if su else '')
  elif 0<=n<=50:
    q='osterzeit/'+('ostersonntag/Tag'+c if n==0 else 'osteroktav/'+w if n<7 else 'woche6/Himmelfahrt'+c if n==39 else 'pfingsten/Sonntag'+c if n==49 else 'pfingsten/Montag'+c if n==50 else f'woche{n//7+1}/{w}'+(c if su else ''))
  elif n in(56,60,68): q='herrenfeste/'+{56:'Dreifaltigkeit',60:'Fronleichnam',68:'HerzJesu'}[n]+c
  elif d>=y['adv']: q=f"advent/Dez_17_24/"+('Sonntag'+c if su else 'Dezember%d'%d.day) if k[5:]>='12-17' and not (su and d.day==17) else f"advent/woche{(d-y['adv']).days//7+1}/{w}"+(c if su else '')
  elif (y['adv']-d).days==7: q='herrenfeste/Christkoenigssonntag'+c
  else:
    ot=(d-y['bap']).days//7+1 if d<y['ash'] else 34-((y['adv']-d).days-1)//7
    q=f'jk{ot:02d}/{w}'+(c if su else '')
  if n in(-3,-2,-1): return ('/'+q+'.htm' if q else None),None
  if not su and pr in P and not (q and re.search('herrenfeste|Himmelfahrt|osteroktav|karwoche|Aschermittwoch|weihnachtszeit/(?!januar)',q)): return pr,None
  return '/'+q+'.htm',ot
def build():
  P=pages();m={};DM={};OD={}
  for y in Y:
    d=D(y,1,1)
    while d.year==y:
      p,ot=path(d,P);k=d.isoformat()
      if p:
        DM[k]=p;s=p if set(P.get(p,{}))&{'O','D'} else None
        if not s and ot and d.weekday()<6:
          c=Y[y]['c'];q=f'/jk{ot:02d}/Sonntag{c}.htm';s=q if q in P else None
        if s: OD[k]=s
      d+=dt.timedelta(1)
  return P,DM,OD
if __name__=='__main__':
  P,DM,OD=build();ids=sorted(set(DM.values())|set(OD.values()));ids=[p for p in ids if p in P];ix={p:i for i,p in enumerate(ids)}
  o={'p':[[p,P[p]] for p in ids],'d':{k:[ix.get(p),ix.get(OD.get(k))] for k,p in DM.items() if p in ix}}
  os.makedirs('mass/jan',exist_ok=True);json.dump(o,open('mass/jan/schott.json','w',encoding='utf-8'),separators=(',',':'))
  print('páginas',len(ids),'de',len(P),'dias',len(o['d']),'sem oferendas',sum(v[1] is None for v in o['d'].values()))
