#!/usr/bin/env python3
"""Avisa Bing, Yandex, Naver, Seznam e Yep (protocolo IndexNow) das páginas que mudaram.
Roda sozinho no GitHub depois de cada publicação: .github/workflows/indexnow.yml
Uso: indexnow.py <commit anterior> [--all] [--dry]
A chave é pública por definição: fica no arquivo <chave>.txt na raiz do site."""
import json,re,subprocess,sys,time,urllib.error,urllib.request
SITE='https://catholicusadcor.com/';HOST='catholicusadcor.com';KEY='295e67cf27244939aff1fe3e0465ee23'
ARGS=[a for a in sys.argv[1:] if not a.startswith('--')];ALL='--all' in sys.argv;DRY='--dry' in sys.argv
BEFORE=ARGS[0] if ARGS else ''
def git(*a):
  r=subprocess.run(['git',*a],capture_output=True);return r.stdout.decode('utf-8','replace') if r.returncode==0 else None
def locs(x):return re.findall(r'<loc>([^<]+)</loc>',x or '')
def path(u):return u[len(SITE):]+'index.html'
def clean(x):return re.sub(r'\?v=[\w.-]+','',x or '')   # a versão do cache muda em toda publicação e não conta
now=locs(open('sitemap.xml',encoding='utf-8').read())
if ALL or not BEFORE or git('cat-file','-e',BEFORE+':_build/indexnow.py') is None:
  urls=now                                              # primeira vez (ou sem commit anterior): manda tudo
else:
  diff=set((git('diff','--no-renames','--name-only',BEFORE,'HEAD') or '').split('\n'))
  urls=[u for u in now if path(u) in diff and clean(git('show',f'{BEFORE}:{path(u)}'))!=clean(open(path(u),encoding='utf-8').read())]
  urls+=[u for u in locs(git('show',BEFORE+':sitemap.xml')) if u not in set(now)]   # páginas que saíram
print(len(urls),'páginas para avisar');print('\n'.join(urls[:20]))
if DRY or not urls:sys.exit(0)
def get(u):
  return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'C2C-IndexNow','Cache-Control':'no-cache'}),timeout=30).read()
# espera a publicação terminar: o sitemap e uma página alterada no ar iguais aos do repositório
watch=[('sitemap.xml','sitemap.xml')]+[(u[len(SITE):],path(u)) for u in urls if u in set(now)][:1]
for i in range(40):
  try:
    if all(get(f'{SITE}{w}?t={int(time.time())}')==open(f,'rb').read() for w,f in watch):print('publicação no ar');break
  except Exception as e:print('aguardando:',e)
  time.sleep(20)
else:print('::warning::a publicação não apareceu a tempo; avisando mesmo assim')
body=json.dumps({'host':HOST,'key':KEY,'keyLocation':f'{SITE}{KEY}.txt','urlList':urls[:10000]}).encode()
for end in ('https://api.indexnow.org/indexnow','https://www.bing.com/indexnow'):   # o segundo só entra se o primeiro falhar
  try:
    r=urllib.request.urlopen(urllib.request.Request(end,data=body,headers={'Content-Type':'application/json; charset=utf-8'}),timeout=60);code=r.status;txt=r.read().decode('utf-8','replace')
  except urllib.error.HTTPError as e:code=e.code;txt=e.read().decode('utf-8','replace')
  except Exception as e:code=0;txt=str(e)
  print(end,code,txt[:300])
  if code in(200,202):print(f'::notice::IndexNow {code}: {len(urls)} páginas avisadas');sys.exit(0)
sys.exit(1)
