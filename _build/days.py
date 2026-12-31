# Gera um arquivo por dia para a Missa e o Ofício: <app>/data/<língua>/d/AAAA-MM-DD.json
#   {"r": registro do dia (o mesmo de days[dia] no arquivo do mês), "b": {só os blocos fora do core que esse dia usa}}
# Assim o app baixa core + um arquivo pequeno, em vez de dois ou três meses inteiros.
# Também grava <app>/data/<língua>/d.json = {"v": versão}: o app só usa os arquivos por dia quando essa versão
# é igual à da página; se não for (dados mudaram sem rodar isto), volta sozinho aos arquivos do mês.
# Não precisa rodar à mão: o _build/ver.py chama days.run() e depois grava a versão.
import json, os, glob
J = lambda p: json.load(open(p, encoding='utf-8'))
def dump(o): return json.dumps(o, ensure_ascii=False, separators=(',', ':'))
def wr(p, s):
  try:
    if open(p, encoding='utf-8').read() == s: return 0
  except FileNotFoundError: pass
  os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s); return 1
def groups(rec):
  for f in rec.values():
    if isinstance(f, dict) and 'b' in f:
      yield f
      for g in f.get('alt', []): yield g
def lang(app, L):
  base = f'{app}/data/{L}'; core = J(f'{base}/core.json'); M = {}
  def mon(m):
    if m not in M:
      p = f'{base}/{m}.json'; M[m] = J(p) if os.path.exists(p) else {'blocks': {}, 'days': {}}
    return M[m]
  keep = set(); n = 0
  for f in sorted(glob.glob(f'{base}/20[0-9][0-9]-[0-9][0-9].json')):
    m = os.path.basename(f)[:7]; mo = mon(m)
    for d, rec in mo['days'].items():
      b = {}
      for g in groups(rec):
        for h in g['b']:
          if h in core or h in b: continue
          x = mo['blocks'].get(h)
          if x is None and len(h) > 9: x = mon('20' + h[:2] + '-' + h[2:4])['blocks'].get(h)
          if x is not None: b[h] = x
      p = f'{base}/d/{d}.json'; keep.add(p); n += wr(p, dump({'r': rec, 'b': b}))
  for p in glob.glob(f'{base}/d/*.json'):
    if p not in keep: os.remove(p); n += 1
  return n
def run():
  n = 0
  for app in ('mass', 'office'):
    for c in sorted(glob.glob(f'{app}/data/*/core.json')): n += lang(app, c.split('/')[2])
  return n
def stamp(app, v):
  for c in glob.glob(f'{app}/data/*/core.json'): wr(os.path.dirname(c) + '/d.json', dump({'v': v}))
if __name__ == '__main__': print('arquivos por dia alterados:', run(), '— rode python3 _build/ver.py para gravar a versão')
