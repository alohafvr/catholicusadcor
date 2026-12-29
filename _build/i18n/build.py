"""Gera mass/data/<lang>/ (só forma ordinária) a partir da memória de tradução.
python3 _build/i18n/build.py <lang> [<lang> ...]
Entra no site só o dia cujos textos estão todos traduzidos; os outros mostram 'ainda não está pronto'."""
import sys, json, os, copy, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

def tblock(b, L, tm):
    b = copy.deepcopy(b)
    for i, r in b['rows']:
        k = r['k']
        if k == 'txt':
            miss = False
            for s in r['s']:
                t = tr(s['t'], L, tm)
                if t is None: miss = True
                else: s['t'] = t
            if miss: r['lat'] = True
        else:
            for f in ('t', 'l', 'n'):
                if r.get(f) and (f != 'l' or k == 'tab') and (f != 'n' or k in ('proper', 'link')):
                    t = tr(r[f], L, tm)
                    if t is None: r['lat'] = True
                    else: r[f] = t
    return b

def tgroup(g, L, tm):
    g = copy.deepcopy(g); m = g['meta']
    m['title'] = tr(m['title'], L, tm)
    if m.get('sub'): m['sub'] = tr(m['sub'], L, tm)
    if m.get('fer'): m['fer'] = [tr(x, L, tm) for x in m['fer']]
    if g.get('q'): g['q'] = {k: tr(v, L, tm) for k, v in g['q'].items()}
    return g

def build(L):
    tm = load_tm(L); core = la_core(); out = os.path.join(DATA, L)
    os.makedirs(out, exist_ok=True)
    for f in glob.glob(os.path.join(out, '*.json')): os.remove(f)
    oc = sorted(of_core_ids())
    json.dump({h: tblock(core[h], L, tm) for h in oc}, open(os.path.join(out, 'core.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    months = {}; done = []
    for d in dates():
        gs = of_groups(d)
        if not gs or any(tr(s, L, tm) is None for s in day_strs(d)): continue
        done.append(d)
        rec = tgroup(gs[0], L, tm)
        if len(gs) > 1: rec['alt'] = [tgroup(g, L, tm) for g in gs[1:]]
        months.setdefault(d[:7], {'days': {}, 'blocks': {}})['days'][d] = {'OF': rec}
        for g in gs:
            for h in g['b']:
                if h in core: continue
                m = '20' + h[:2] + '-' + h[2:4]
                months.setdefault(m, {'days': {}, 'blocks': {}})['blocks'][h] = tblock(block(h), L, tm)
    for m, J in months.items():
        json.dump(J, open(os.path.join(out, m + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    # faixas prontas (para o registro)
    rng = []
    for d in done:
        if rng and (dt.date.fromisoformat(d) - dt.date.fromisoformat(rng[-1][1])).days == 1: rng[-1][1] = d
        else: rng.append([d, d])
    json.dump({'days': len(done), 'ranges': rng}, open(os.path.join(HERE, L, 'ready.json'), 'w'))
    print(L, 'core', len(oc), 'days', len(done), 'months', len(months), rng[:6])

for L in sys.argv[1:]: build(L)
