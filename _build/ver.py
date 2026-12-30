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
V={k:md(G(f'{k}/data/**/*.json')) for k in('mass','lectio','office')}
for k,v in V.items():
  p=f'{k}/index.html';wr(p,re.sub(r"(url\+'\?v=)[0-9a-f]+",r'\g<1>'+v,rd(p)))
s=rd('js/entry.js')
for a,k in(('VM','mass'),('VO','office'),('VL','lectio')): s=re.sub(rf'\b{a}="[0-9a-f]+"',f'{a}="{V[k]}"',s)
rg=rd('js/reg.js');wr('js/reg.js',re.sub(r'\bV="\w+"','V="'+md(G('mass/reg/**/*.json'),8)+'"',rg,1))
R=md(['js/reg.js'],8);M=md(['js/mvar.js'],8)
s=re.sub(r'/js/reg\.js\?v=\w+','/js/reg.js?v='+R,s);wr('js/entry.js',s)
X={'entry':md(['js/entry.js'],8),'reg':R,'mvar':M};n=0
for p in G('**/*.html'):
  if p.startswith('_build'): continue
  s=o=rd(p)
  for k,v in X.items(): s=re.sub(rf'/js/{k}\.js\?v=\w+',f'/js/{k}.js?v={v}',s)
  if s!=o: wr(p,s);n+=1
print(V,X,'páginas',n)
