# Atualiza as versões do cache (?v=...) depois de mudar dados, js/entry.js, js/reg.js ou js/mvar.js.
# Uso (na raiz do site): python3 _build/ver.py
import hashlib,glob,re
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,s):
  if rd(p)!=s: open(p,'w',encoding='utf-8').write(s)
def md(fs,n=10):
  h=hashlib.md5()
  for f in sorted(fs): h.update(open(f,'rb').read())
  return h.hexdigest()[:n]
G=lambda p:glob.glob(p,recursive=True)
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import days
print('arquivos por dia (Missa e Ofício) alterados:',days.run())
import cal;print('calendário curto (arquivos, Evangelhos):',cal.run())
import lectio_sync;print('Lectio igualada à Missa (arquivos alterados):',{l:r[0] for l,r in lectio_sync.run().items()})
import saints;print('arquivos do santo do dia alterados:',saints.run())
import arte;_a=arte.run();print('arte das festas:',len(_a[0]),'obras,',len(_a[1]),'dias')   # js/arte.js
# a versão vem só dos dados de origem: os arquivos por dia (d/) e os carimbos (d.json) ficam de fora
src=lambda k:[f for f in G(f'{k}/data/**/*.json') if '/d/' not in f and not f.endswith('/d.json')]
V={k:md(src(k)) for k in('mass','lectio','office')}
for k in('mass','office'): days.stamp(k,V[k])
for k,v in V.items():
  p=f'{k}/index.html';wr(p,re.sub(r"(\bDV=')[0-9a-f]+",r'\g<1>'+v,re.sub(r"(url\+'\?v=)[0-9a-f]+",r'\g<1>'+v,rd(p))))
s=rd('js/entry.js')
s=re.sub(r'(\.json\?v=)\w+("\)\.catch)',lambda m:m.group(1)+md(G('mass/cal/**/*.json'),8)+m.group(2),s,count=1)   # mass/cal
for a,k in(('VM','mass'),('VO','office'),('VL','lectio')): s=re.sub(rf'\b{a}="[0-9a-f]+"',f'{a}="{V[k]}"',s)
jn=rd('js/janela.js');wr('js/janela.js',re.sub(r'(/mass/jan/schott\.json\?v=)\w+',lambda m:m[1]+md(['mass/jan/schott.json'],8),jn))
rg=rd('js/reg.js');wr('js/reg.js',re.sub(r'\bV="\w+"','V="'+md(G('mass/reg/**/*.json'),8)+'"',rg,count=1))
R=md(['js/reg.js'],8);M=md(['js/mvar.js'],8)
A=md(['js/arte.js'],8)
s=re.sub(r'/js/arte\.js\?v=\w+','/js/arte.js?v='+A,s)
s=re.sub(r'/js/reg\.js\?v=\w+','/js/reg.js?v='+R,s);wr('js/entry.js',s)
X={'entry':md(['js/entry.js'],8),'reg':R,'mvar':M,'arte':A,'janela':md(['js/janela.js'],8)};n=0
for p in G('**/*.html'):
  if p.startswith('_build'): continue
  s=o=rd(p)
  for k,v in X.items(): s=re.sub(rf'/js/{k}\.js\?v=\w+',f'/js/{k}.js?v={v}',s)
  if s!=o: wr(p,s);n+=1
print(V,X,'páginas',n)
