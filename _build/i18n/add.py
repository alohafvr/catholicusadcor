"""Junta traduções à memória: python3 _build/i18n/add.py <lang> <arquivo.py com T={i: texto}>
Os índices i são os de _build/i18n/<lang>/todo.json."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
L, f = sys.argv[1], sys.argv[2]
todo = json.load(open(os.path.join(HERE, L, 'todo.json')))
ns = {}; exec(open(f).read(), ns); T = ns['T']
tm = load_tm(L); n = 0
for k, v in T.items():
    tm[todo[k]['la']] = v.strip(); n += 1
save_tm(L, tm)
print(L, 'added', n, 'tm size', len(tm))
