# Santo do dia em arquivos pequenos: mass/saints/<língua>/AAAA-MM-DD.json
#   {"OF": [ids], "EF": [ids], "m": {id: meta}, "t": {id: [nome, texto]}}
# A home e a Missa baixam só o arquivo do dia (1–3 KB) em vez de days.json + meta.json + <língua>.json (~290 KB).
# Gerado a partir de days.json, meta.json e <língua>.json; o _build/ver.py chama run(). Uso avulso: python3 _build/saints.py
import json, os, glob
B = 'mass/saints'
J = lambda p: json.load(open(p, encoding='utf-8'))
def wr(p, s):
  try:
    if open(p, encoding='utf-8').read() == s: return 0
  except FileNotFoundError: pass
  os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s); return 1
def run():
  days, meta = J(f'{B}/days.json'), J(f'{B}/meta.json'); n = 0
  for f in glob.glob(f'{B}/[a-z][a-z].json'):
    l = os.path.basename(f)[:2]; tx = J(f); keep = set()
    for d, x in days.items():
      ids = {i for v in x.values() for i in v if i in tx}
      if not ids: continue
      o = {k: [i for i in v if i in tx] for k, v in x.items()}
      o['m'] = {i: meta.get(i, {}) for i in sorted(ids)}; o['t'] = {i: tx[i] for i in sorted(ids)}
      p = f'{B}/{l}/{d}.json'; keep.add(p); n += wr(p, json.dumps(o, ensure_ascii=False, separators=(',', ':')))
    for p in glob.glob(f'{B}/{l}/*.json'):
      if p not in keep: os.remove(p); n += 1
  return n
if __name__ == '__main__': print('arquivos do santo do dia alterados:', run())
