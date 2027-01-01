"""Lista o que falta traduzir: python3 _build/i18n/todo.py <lang> <de> <até> [--core]
Grava _build/i18n/<lang>/todo.json  [{"i":n,"la":..., "en":...}] na ordem dos dias."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
L, a, b = sys.argv[1], sys.argv[2], sys.argv[3]
tm = load_tm(L); seen = set(); todo = []
# dica em inglês: emparelha la/en pela posição
def en_map(ds):
    m = {}
    ec = json.load(open(os.path.join(DATA, 'en', 'core.json'))); cache = {}
    def eb(h):
        if h in ec: return ec[h]
        mm = '20' + h[:2] + '-' + h[2:4]
        if mm not in cache:
            p = os.path.join(DATA, 'en', mm + '.json'); cache[mm] = json.load(open(p)) if os.path.exists(p) else {'blocks': {}, 'days': {}}
        return cache[mm]['blocks'].get(h)
    def emon(mm):
        if mm not in cache:
            p = os.path.join(DATA, 'en', mm + '.json'); cache[mm] = json.load(open(p)) if os.path.exists(p) else {'blocks': {}, 'days': {}}
        return cache[mm]
    for d in ds:
        er = emon(d[:7])['days'].get(d, {}).get('OF')
        if not er: continue
        eg = [er] + er.get('alt', [])
        for g, e in zip(of_groups(d), eg):
            m.setdefault(g['meta']['title'], e['meta']['title'])
            if g['meta'].get('sub'): m.setdefault(g['meta']['sub'], e['meta'].get('sub', ''))
            for k, v in (g.get('q') or {}).items(): m.setdefault(v.strip(), (e.get('q') or {}).get(k, ''))
            for x, y in zip(g['b'], e['b']):
                bx, by = block(x), eb(y)
                if not by: continue
                ry = dict(by['rows'])
                for i, r in bx['rows']:
                    s1 = row_strs(r); s2 = row_strs(ry[i]) if i in ry else []
                    for j, s in enumerate(s1):
                        if j < len(s2): m.setdefault(s, s2[j])
    return m
ds = [d for d in dates() if a <= d <= b]
strs = []
for d in ds: strs += day_strs(d, with_core='--core' in sys.argv)
# orações próprias da forma ordinária (blocos 'or-…', ver _build/oracoes.py) ainda sem tradução: até 24 por lote, no fim da lista
core = la_core(); ec = json.load(open(os.path.join(DATA, 'en', 'core.json'))); OR = []; ORE = {}
for h in core:
    if not h.startswith('or-'): continue
    for (i, r), (j, e) in zip(core[h]['rows'], ec[h]['rows']):
        for s, t in zip(row_strs(r), row_strs(e)):
            ORE[s] = t
            if s not in OR and tr(s, L, tm) is None: OR.append(s)
strs += OR[:24]
EN = en_map(ds); EN.update(ORE)
for s in strs:
    if s in seen or tr(s, L, tm) is not None: continue
    seen.add(s); todo.append({'i': len(todo), 'la': s, 'en': EN.get(s, '')})
json.dump(todo, open(os.path.join(HERE, L, 'todo.json'), 'w'), ensure_ascii=False, indent=0)
print(L, len(todo), 'strings,', sum(len(x['la']) for x in todo), 'chars')
