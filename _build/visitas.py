# Põe em todas as páginas o js/visitas.js (estatística de visitas, invisível) e o link de privacidade no rodapé.
# Roda dentro do ver.py; pode repetir à vontade. Páginas de redirecionamento ficam de fora.
import glob,hashlib,re
LB={'en':'Privacy','pt':'Privacidade','es':'Privacidad','it':'Privacy','fr':'Confidentialité','de':'Datenschutz','pl':'Prywatność','tl':'Privacy','hr':'Privatnost','uk':'Конфіденційність','vi':'Quyền riêng tư','ja':'プライバシー','ko':'개인정보'}
APP='<footer><div class="wrap" id="foot"></div></footer>'
APN='<footer><div class="wrap" id="foot"></div><div class="wrap" style="margin-top:12px"><a id="pv" href="/privacy/">Privacy</a></div></footer>'
def run():
  v=hashlib.md5(open('js/visitas.js','rb').read()).hexdigest()[:8];tag=f'<script src="/js/visitas.js?v={v}" defer></script>';n=0
  for p in glob.glob('**/*.html',recursive=True):
    if p.startswith('_build') or p.startswith('google'):continue
    s=o=open(p,encoding='utf-8').read()
    if 'http-equiv="refresh"' in s or '<footer' not in s:continue
    if '/js/visitas.js' in s:s=re.sub(r'<script src="/js/visitas\.js\?v=\w+" defer></script>',tag,s)
    else:
      i=s.rindex('</body>');s=s[:i]+tag+'\n'+s[i:]
    s=s.replace(APP,APN)
    l=re.search(r'<html[^>]*\blang="(\w\w)',s).group(1);l=l if l in LB else 'en';i=s.rindex('<footer')
    # páginas geradas a partir do rodapé de outra língua: o link vai para a língua da página
    s=s[:i]+re.sub(r'<a href="/privacy/#\w\w">[^<]*</a>',lambda m:f'<a href="/privacy/#{l}">{LB[l]}</a>',s[i:])
    if 'href="/privacy/' not in s[i:]:
      i=s.rindex('<footer');j=s.find('<span class="lang">',i)
      if j<0:raise SystemExit('rodapé sem lugar para o link: '+p)
      s=s[:j]+f'<a href="/privacy/#{l}">{LB[l]}</a>'+s[j:]
    if s!=o:open(p,'w',encoding='utf-8').write(s);n+=1
  return n
if __name__=='__main__':print('páginas alteradas:',run())
