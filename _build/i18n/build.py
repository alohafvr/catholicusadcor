"""Gera mass/data/<lang>/ (só forma ordinária) a partir da memória de tradução.
python3 _build/i18n/build.py <lang> [<lang> ...]
Entra no site só o dia cujos textos estão todos traduzidos; os outros mostram 'ainda não está pronto'."""
import sys, json, os, copy, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

# respostas do povo (e as deixas do sacerdote) como se usam em cada país: "papel|latim" -> texto; valem antes da memória de tradução
RESP = json.load(open(os.path.join(HERE, 'respostas.json')))
def usual(s, w, L):
    a = (s or '').strip(); t = RESP.get(L, {}).get(f'{w}|{a}') if a else None
    return None if t is None else s.replace(a, t)

def tblock(b, L, tm):
    b = copy.deepcopy(b)
    for i, r in b['rows']:
        k = r['k']
        if k == 'txt':
            miss = False
            for s in r['s']:
                t = usual(s['t'], r.get('w'), L) or tr(s['t'], L, tm)
                if t is None: miss = True
                else: s['t'] = t
            if miss: r['lat'] = True
        else:
            for f in ('t', 'l', 'n'):
                if r.get(f) and (f != 'l' or k == 'tab') and (f != 'n' or k in ('proper', 'link')):
                    t = usual(r[f], k, L) or tr(r[f], L, tm)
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

def ofref(g, blk):   # referências das leituras, como no calendário do mês
    out = []
    for h in g['b']:
        b = blk(h)
        if b['sec'] in ('word', 'gospel'):
            r = next((x['t'] for i, x in b['rows'] if x['k'] == 'ref'), None)
            if r: out.append(r)
    return out

def country(L, cc, tm, core, months):
    """calendário de um país (mass/reg/<cc>/<L>.json): entram só os dias com todos os textos traduzidos"""
    reg = json.load(open(os.path.join(ROOT, 'mass', 'reg', cc, 'la.json'))); out = {}
    blk = lambda h: core[h] if h in core else block(h)
    for d, x in sorted(reg.items()):
        r = x['r']; gs = [r] + (r.get('alt') or []); S = []
        for g in gs:
            m = g['meta']; S += [m['title'], m.get('sub')] + (m.get('fer') or []) + list((g.get('q') or {}).values())
            for h in g['b']:
                if h.startswith('or-'): continue
                for i, w in blk(h)['rows']: S += row_strs(w)
        if any(s and tr(s, L, tm) is None for s in S): continue
        rec = {k: v for k, v in tgroup(gs[0], L, tm).items() if k != 'alt'}
        if len(gs) > 1: rec['alt'] = [tgroup(g, L, tm) for g in gs[1:]]
        m = rec['meta']; e = {'r': rec, 'c': [m['title'], m.get('sub') or '', m['color'], [tr(s, L, tm) for s in ofref(r, blk)]]}
        if 's' in x: e['s'] = x['s']
        out[d] = e
        for g in gs:
            for h in g['b']:
                if h not in core: months.setdefault('20' + h[:2] + '-' + h[2:4], {'days': {}, 'blocks': {}})['blocks'][h] = tblock(block(h), L, tm)
    json.dump(out, open(os.path.join(ROOT, 'mass', 'reg', cc, L + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print(L, cc, 'dias do país', len(out), 'de', len(reg), 'faltam', [d for d in reg if d not in out][:20])

COUNTRY = {'tl': ['PH'], 'vi': ['VN'], 'ja': ['JP'], 'ko': ['KR']}   # língua: países com calendário próprio nela (ver também ON em js/reg.js)
def build(L):
    tm = load_tm(L); core = la_core(); out = os.path.join(DATA, L)
    os.makedirs(out, exist_ok=True)
    for f in glob.glob(os.path.join(out, '*.json')): os.remove(f)
    oc = set(of_core_ids())
    for cc in COUNTRY.get(L, []):   # blocos do core que só o calendário do país usa
        for x in json.load(open(os.path.join(ROOT, 'mass', 'reg', cc, 'la.json'))).values():
            for g in [x['r']] + (x['r'].get('alt') or []): oc |= {h for h in g['b'] if h in core}
    oc = sorted(oc)
    def cb(h):   # orações próprias ('or-…', ver _build/oracoes.py): sem tradução completa, fica a caixa 'ver o Missal'
        b = tblock(core[h], L, tm)
        return tblock(core[core[h]['base']], L, tm) if h.startswith('or-') and any(r.get('lat') for i, r in b['rows']) else b
    json.dump({h: cb(h) for h in oc}, open(os.path.join(out, 'core.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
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
    for cc in COUNTRY.get(L, []): country(L, cc, tm, core, months)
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
