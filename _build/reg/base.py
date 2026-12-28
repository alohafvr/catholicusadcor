import sys;sys.path.insert(0,'/tmp')
import vm
from vm import *   # lib + VM + AB
import json,re,datetime as D,csv
LC='/tmp/ext/litcal/jsondata/sourcedata/rite/roman/lectionary/'
# livro inglês -> (latim C2C, latim vul.tsv)
BKS={'Genesis':('Genesis','Genesis'),'Exodus':('Exodus','Exodus'),'Leviticus':('Leviticus','Leviticus'),'Numbers':('Numeri','Numeri'),'Deuteronomy':('Deuteronomium','Deuteronomium'),'Joshua':(None,'Josue'),'Judges':(None,'Judicum'),'Ruth':(None,'Ruth'),'1 Samuel':(None,'Regum I'),'2 Samuel':(None,'Regum II'),'1 Kings':(None,'Regum III'),'2 Kings':(None,'Regum IV'),'1 Chronicles':(None,'Paralipomenon I'),'2 Chronicles':(None,'Paralipomenon II'),'Ezra':(None,'Esdrae'),'Nehemiah':(None,'Nehemiae'),'Tobit':(None,'Tobiae'),'Judith':(None,'Judith'),'Esther':(None,'Esther'),'Job':(None,'Job'),'Psalm':(None,'Psalmi'),'Proverbs':(None,'Proverbia'),'Ecclesiastes':(None,'Ecclesiastes'),'Song of Songs':(None,'Canticum Canticorum'),'Wisdom':(None,'Sapientia'),'Sirach':(None,'Ecclesiasticus'),'Isaiah':(None,'Isaias'),'Jeremiah':(None,'Jeremias'),'Lamentations':(None,'Lamentationes'),'Baruch':(None,'Baruch'),'Ezekiel':(None,'Ezechiel'),'Daniel':(None,'Daniel'),'Hosea':(None,'Osee'),'Joel':(None,'Joael'),'Amos':(None,'Amos'),'Obadiah':(None,'Abdias'),'Jonah':(None,'Jonas'),'Micah':(None,'Michaea'),'Nahum':(None,'Nahum'),'Habakkuk':(None,'Habacuc'),'Zephaniah':(None,'Sophonias'),'Haggai':(None,'Aggaeus'),'Zechariah':(None,'Zacharias'),'Malachi':(None,'Malachias'),'1 Maccabees':(None,'Machabaeorum I'),'2 Maccabees':(None,'Machabaeorum II'),'Matthew':(None,'Matthaeus'),'Mark':(None,'Marcus'),'Luke':(None,'Lucas'),'John':(None,'Joannes'),'Acts':(None,'Actus Apostolorum'),'Romans':(None,'ad Romanos'),'1 Corinthians':(None,'ad Corinthios I'),'2 Corinthians':(None,'ad Corinthios II'),'Galatians':(None,'ad Galatas'),'Ephesians':(None,'ad Ephesios'),'Philippians':(None,'ad Philippenses'),'Colossians':(None,'ad Colossenses'),'1 Thessalonians':(None,'ad Thessalonicenses I'),'2 Thessalonians':(None,'ad Thessalonicenses II'),'1 Timothy':(None,'ad Timotheum I'),'2 Timothy':(None,'ad Timotheum II'),'Titus':(None,'ad Titum'),'Philemon':(None,'ad Philemonem'),'Hebrews':(None,'ad Hebraeos'),'James':(None,'Jacobi'),'1 Peter':(None,'Petri I'),'2 Peter':(None,'Petri II'),'1 John':(None,'Joannis I'),'2 John':(None,'Joannis II'),'3 John':(None,'Joannis III'),'Jude':(None,'Judae'),'Revelation':(None,'Apocalypsis')}
BKS={k:v[1] for k,v in BKS.items()}
# nomes por língua, aprendidos das referências existentes
NAME={l:{} for l in LG}   # l -> livro en -> nome
for l in LG:
  pass
_d=D.date(2026,1,1)
while _d.year<2029:
  s=str(_d);_d+=D.timedelta(1)
  E0=groups('en',s,'OF')
  for l in LG:
    G=groups(l,s,'OF')
    for g,h in zip(E0,G):
      for a,b in zip(g['b'],h['b']):
        x=blk('en',s,a);y=blk(l,s,b)
        if not x or not y or x['sec'] not in('word','gospel'): continue
        for (i,p),(j,q) in zip(x['rows'],y['rows']):
          if p['k']=='ref' and q['k']=='ref':
            m=re.match(r'^(.*?) \d',p['t']);n=re.match(r'^(.*?) \d',q['t'])
            if m and n: NAME[l].setdefault(m[1],collections.Counter())[n[1]]+=1
NAME={l:{k:v.most_common(1)[0][0] for k,v in NAME[l].items()} for l in LG}
RU={'la':'Ruth','pt':'Rute','en':'Ruth','es':'Rut','it':'Rut','fr':'Ruth','de':'Rut','pl':'Księga Rut'}
for l in LG: NAME[l]['Ruth']=RU[l]
ES_={'la':'Esther','pt':'Ester','en':'Esther','es':'Ester','it':'Ester','fr':'Esther','de':'Ester','pl':'Księga Estery'}
for l in LG: NAME[l]['Esther']=ES_[l]
VUL={}
for r in csv.reader(open('/tmp/ext/vul/vul.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
  if len(r)>=6: VUL.setdefault((r[0],int(r[3]),int(r[4])),r[5].replace(' :',':').replace(' ;',';').replace(' ?','?').replace(' !','!').strip())
_k=('Ezechiel',1,28)
if _k in VUL: VUL[_k]=VUL[_k].rstrip()+' Hæc visio similitudinis gloriæ Domini.'
def parse_en(r):
  """'Hebrews 3:7-14, 16; 4:1a' -> livro,[(c,v)..]"""
  r=re.sub(r'\bcf\.? ','',r,flags=re.I).replace(' and ',', ').replace('+',', ').replace('—','-').replace('–','-')
  r=r.split('|')[0].split(' or ')[0].strip()
  m=re.match(r'^((?:[1-3] )?[A-Z][A-Za-z ]*?) (\d.*)$',r)
  if not m: return None
  bk=m[1];out=[];c=1 if m[1] in('Jude','Philemon','2 John','3 John') else None;rest=m[2]
  # intervalo entre capítulos
  for part in re.split(r';',rest):
    part=part.strip()
    for q in part.split(','):
      q=q.strip()
      if not q: continue
      mm=re.match(r'^(\d+):(\d+)[a-z]*-(\d+):(\d+)[a-z]*$',q)
      if mm:
        c1,v1,c2,v2=map(int,mm.groups());out.append((c1,v1,c2,v2));c=c2;continue
      mm=re.match(r'^(\d+)[a-z]*-(\d+):(\d+)[a-z]*$',q)
      if mm and c is not None:
        v1,c2,v2=map(int,mm.groups());out.append((c,v1,c2,v2));c=c2;continue
      mm=re.match(r'^(\d+):(.*)$',q)
      if mm: c=int(mm[1]);q=mm[2]
      a=re.match(r'^(\d+)[a-z]*(?:-(\d+)[a-z]*)?$',q.strip())
      if not a or c is None: return (bk,None,q)
      out.append((c,int(a[1]),c,int(a[2] or a[1])))
  return bk,out,None
def expand(bk,rg):
  o=[];b=BKS[bk]
  for c1,v1,c2,v2 in rg:
    c,v=c1,v1
    while (c,v)<=(c2,v2):
      o.append((c,v));v+=1
      if c<c2 and (b,c,v) not in VUL: c+=1;v=1
      if v>300: break
  seen=[];[seen.append(x) for x in o if x not in seen]
  return seen
def vps(n):
  """nº hebraico -> Vulgata (salmos simples)"""
  if n<=8: return n
  if 11<=n<=113: return n-1
  if 117<=n<=146: return n-1
  if n>=148: return n
  return None
def latv(b,c,v):
  if b=='Psalm':
    if c==147: return VUL.get(('Psalmi',147,v-11)) if v>=12 else VUL.get(('Psalmi',146,v))
    if c==116: return VUL.get(('Psalmi',114,v)) if v<=9 else VUL.get(('Psalmi',115,v-9))
    c=vps(c)
  t=VUL.get((BKS[b],c,v))
  return re.sub(r'\s+',' ',t.replace('[','').replace(']','').replace('/','').replace('\\','')).strip() if t else None
# ---- salmos: só vale a tradução cujo latim é mesmo o do versículo (o rito bizantino e a Vulgata numeram diferente)
import difflib as _dl
from vm import blk as _blk,groups as _groups,txt as _txt
_n=lambda t:re.sub(r'\W+','',t or '').lower()
def _ok(a,b):
  a,b=_n(a),_n(b)
  return bool(a and b) and (a in b or b in a or _dl.SequenceMatcher(None,a,b,autojunk=False).ratio()>.6)
def _psalms():
  R={l:{} for l in LG};done=set();d=D.date(2026,1,1);rej=0
  while d.year<2029:
    s=str(d);d+=D.timedelta(1)
    for f in('OF','BYZ'):
      G={l:_groups(l,s,f) for l in LG}
      for gi,g in enumerate(G['la']):
        for bi,h in enumerate(g['b']):
          if h in done: continue
          done.add(h);a=_blk('la',s,h)
          if not a or not any(x['k']=='ref' and x['t'].startswith('Psalm') for i,x in a['rows']): continue
          O={l:dict(_blk(l,s,G[l][gi]['b'][bi])['rows']) for l in LG}
          for i,x in a['rows']:
            if x['k']!='txt' or not re.match(r'\d+:\d+$',x.get('v') or ''): continue
            c,v=map(int,x['v'].split(':'));t=_txt(x)
            K=[(c,v)]+([(c+1,v)] if 9<=c<147 else [])
            if f=='OF' and latv('Psalm',c,v) is None:
              for l in LG:
                y=O[l].get(i)
                if y and y['k']=='txt' and len(_txt(y))>len(R[l].get(('Psalmus',f'{c}:{v}'),'')): R[l][('Psalmus',f'{c}:{v}')]=_txt(y)
              continue
            for (c2,v2) in K:
              w=latv('Psalm',c2,v2)
              if w and _ok(t,w):
                for l in LG:
                  y=O[l].get(i)
                  if y and y['k']=='txt':
                    q=_txt(y);k=('Psalmus',f'{c2}:{v2}')
                    if len(q)>len(R[l].get(k,'')) and (len(q)<900): R[l][k]=q
                break
            else: rej+=1
  return R,rej
_R,_rej=_psalms()
_old={l:{k:v for k,v in VM[l].items() if k[0]=='Psalmus'} for l in LG}
for l in LG:
  for k in list(VM[l]):
    if k[0]=='Psalmus': del VM[l][k]
  VM[l].update(_R[l])
  for k in(('Psalmus','103:1'),('Psalmus','139:1')):
    if k in _old[l]: VM[l][k]=_old[l][k]
