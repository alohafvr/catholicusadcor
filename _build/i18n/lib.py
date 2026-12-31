"""C2C — traduções novas da Missa (forma ordinária) a partir do latim.
Memória de tradução: _build/i18n/<lang>/tm.json  {latim: tradução}
Referências bíblicas e a linha 'Lectionarium: ...' são traduzidas por regra (BOOKS)."""
import json, os, re, glob, datetime as dt
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA = os.path.join(ROOT, 'mass', 'data')
HERE = os.path.dirname(os.path.abspath(__file__))
LANGS = ('tl', 'hr', 'uk')

BOOKS = {  # latim: (tagalo, croata)
'Genesis':('Genesis','Postanak'),'Exodus':('Exodo','Izlazak'),'Leviticus':('Levitico','Levitski zakonik'),'Numeri':('Mga Bilang','Brojevi'),
'Deuteronomium':('Deuteronomio','Ponovljeni zakon'),'Iosue':('Josue','Jošua'),'Iudices':('Mga Hukom','Suci'),'Ruth':('Ruth','Ruta'),
'1 Samuelis':('1 Samuel','1 Samuelova'),'2 Samuelis':('2 Samuel','2 Samuelova'),'1 Regum':('1 Hari','1 Kraljevima'),'2 Regum':('2 Hari','2 Kraljevima'),
'1 Paralipomenon':('1 Cronica','1 Ljetopisa'),'2 Paralipomenon':('2 Cronica','2 Ljetopisa'),'Esdras':('Esdras','Ezra'),'Nehemias':('Nehemias','Nehemija'),
'Tobias':('Tobit','Tobija'),'Iudith':('Judit','Judita'),'Esther':('Ester','Estera'),'1 Machabæorum':('1 Macabeo','1 Makabejaca'),'2 Machabæorum':('2 Macabeo','2 Makabejaca'),
'Iob':('Job','Job'),'Psalmus':('Salmo','Psalam'),'Proverbia':('Mga Kawikaan','Mudre izreke'),'Ecclesiastes':('Eclesiastes','Propovjednik'),
'Canticum Canticorum':('Awit ng mga Awit','Pjesma nad pjesmama'),'Sapientia':('Karunungan','Mudrost'),'Ecclesiasticus':('Sirac','Sirah'),
'Isaias':('Isaias','Izaija'),'Ieremias':('Jeremias','Jeremija'),'Lamentationes':('Mga Panaghoy','Tužaljke'),'Baruch':('Baruc','Baruh'),
'Ezechiel':('Ezekiel','Ezekiel'),'Daniel':('Daniel','Daniel'),'Osee':('Oseas','Hošea'),'Ioel':('Joel','Joel'),'Amos':('Amos','Amos'),
'Abdias':('Abdias','Obadija'),'Ionas':('Jonas','Jona'),'Michæas':('Mikas','Mihej'),'Nahum':('Nahum','Nahum'),'Habacuc':('Habacuc','Habakuk'),
'Sophonias':('Sofonias','Sefanija'),'Aggæus':('Hageo','Hagaj'),'Zacharias':('Zacarias','Zaharija'),'Malachias':('Malakias','Malahija'),
'Matthæus':('Mateo','Matej'),'Marcus':('Marcos','Marko'),'Lucas':('Lucas','Luka'),'Ioannes':('Juan','Ivan'),
'Actus Apostolorum':('Mga Gawa','Djela apostolska'),'ad Romanos':('Roma','Rimljanima'),'1 ad Corinthios':('1 Corinto','1 Korinćanima'),
'2 ad Corinthios':('2 Corinto','2 Korinćanima'),'ad Galatas':('Galacia','Galaćanima'),'ad Ephesios':('Efeso','Efežanima'),
'ad Philippenses':('Filipos','Filipljanima'),'ad Colossenses':('Colosas','Kološanima'),'1 ad Thessalonicenses':('1 Tesalonica','1 Solunjanima'),
'2 ad Thessalonicenses':('2 Tesalonica','2 Solunjanima'),'1 ad Timotheum':('1 Timoteo','1 Timoteju'),'2 ad Timotheum':('2 Timoteo','2 Timoteju'),
'ad Titum':('Tito','Titu'),'ad Philemonem':('Filemon','Filemonu'),'ad Hebræos':('Hebreo','Hebrejima'),'Iacobi':('Santiago','Jakovljeva'),
'1 Petri':('1 Pedro','1 Petrova'),'2 Petri':('2 Pedro','2 Petrova'),'1 Ioannis':('1 Juan','1 Ivanova'),'2 Ioannis':('2 Juan','2 Ivanova'),
'3 Ioannis':('3 Juan','3 Ivanova'),'Iudæ':('Judas','Judina'),'Apocalypsis':('Pahayag','Otkrivenje'),
}
UK = {  # nomes dos livros em ucraniano (uso católico)
'Genesis':'Буття','Exodus':'Вихід','Leviticus':'Левит','Numeri':'Числа','Deuteronomium':'Второзаконня','Iosue':'Ісус Навин','Iudices':'Судді','Ruth':'Рут',
'1 Samuelis':'1 Самуїла','2 Samuelis':'2 Самуїла','1 Regum':'1 Царів','2 Regum':'2 Царів','1 Paralipomenon':'1 Хронік','2 Paralipomenon':'2 Хронік',
'Esdras':'Езра','Nehemias':'Неемія','Tobias':'Товит','Iudith':'Юдита','Esther':'Естер','1 Machabæorum':'1 Макавеїв','2 Machabæorum':'2 Макавеїв',
'Iob':'Йов','Psalmus':'Псалом','Proverbia':'Приповідки','Ecclesiastes':'Проповідник','Canticum Canticorum':'Пісня пісень','Sapientia':'Мудрість','Ecclesiasticus':'Сирах',
'Isaias':'Ісая','Ieremias':'Єремія','Lamentationes':'Плач Єремії','Baruch':'Варух','Ezechiel':'Єзекиїл','Daniel':'Даниїл','Osee':'Осія','Ioel':'Йоіл','Amos':'Амос',
'Abdias':'Авдій','Ionas':'Йона','Michæas':'Міхей','Nahum':'Наум','Habacuc':'Авакум','Sophonias':'Софонія','Aggæus':'Аггей','Zacharias':'Захарія','Malachias':'Малахія',
'Matthæus':'Матей','Marcus':'Марко','Lucas':'Лука','Ioannes':'Йоан','Actus Apostolorum':'Діяння','ad Romanos':'Римлян','1 ad Corinthios':'1 Корінтян','2 ad Corinthios':'2 Корінтян',
'ad Galatas':'Галатів','ad Ephesios':'Ефесян','ad Philippenses':'Филип’ян','ad Colossenses':'Колосян','1 ad Thessalonicenses':'1 Солунян','2 ad Thessalonicenses':'2 Солунян',
'1 ad Timotheum':'1 Тимотея','2 ad Timotheum':'2 Тимотея','ad Titum':'Тита','ad Philemonem':'Филимона','ad Hebræos':'Євреїв','Iacobi':'Якова','1 Petri':'1 Петра','2 Petri':'2 Петра',
'1 Ioannis':'1 Йоана','2 Ioannis':'2 Йоана','3 Ioannis':'3 Йоана','Iudæ':'Юди','Apocalypsis':'Одкровення',
}
assert set(UK) == set(BOOKS)
_BK = sorted(BOOKS, key=len, reverse=True)
LECT = {'tl': 'Leksiyonaryo', 'hr': 'Lekcionar', 'uk': 'Лекціонарій'}
def ref(s, L):
    """'1 Ioannis 2, 3-11' -> '1 Juan 2, 3-11'; None se não for referência."""
    name = (lambda b: UK[b]) if L == 'uk' else (lambda b: BOOKS[b][0 if L == 'tl' else 1])
    for b in _BK:
        if s == b or re.match(re.escape(b) + r' (C,)?\d', s):   # nome do livro seguido de número; 'Sapientia laudabit...' é texto
            return name(b) + s[len(b):]
    return None
def rule(s, L):
    if s.startswith('Lectionarium: '):
        parts = s[len('Lectionarium: '):].split(' · ')
        out = [ref(p, L) for p in parts]
        return None if None in out else LECT[L] + ': ' + ' · '.join(out)
    return ref(s, L)

def load_tm(L):
    p = os.path.join(HERE, L, 'tm.json')
    return json.load(open(p)) if os.path.exists(p) else {}
def save_tm(L, tm):
    json.dump(dict(sorted(tm.items())), open(os.path.join(HERE, L, 'tm.json'), 'w'), ensure_ascii=False, indent=0)

def tr(s, L, tm):
    """tradução de uma string latina (com os espaços das pontas preservados) ou None."""
    if s is None: return None
    a = s.strip()
    if not a: return s
    t = tm.get(a)
    if t is None: t = rule(a, L)
    if t is None: return None
    i = s.find(a)
    return s[:i] + t + s[i + len(a):]

def row_strs(r):
    k = r['k']; out = []
    if k == 'txt': out += [x['t'] for x in r['s']]
    elif r.get('t'): out.append(r['t'])
    if k == 'tab' and r.get('l'): out.append(r['l'])
    if k in ('proper', 'link') and r.get('n'): out.append(r['n'])
    return [x.strip() for x in out if x and x.strip()]

_cache = {}
def la(m):
    if m not in _cache:
        p = os.path.join(DATA, 'la', m + '.json')
        _cache[m] = json.load(open(p)) if os.path.exists(p) else {'days': {}, 'blocks': {}}
    return _cache[m]
def la_core():
    if 'core' not in _cache: _cache['core'] = json.load(open(os.path.join(DATA, 'la', 'core.json')))
    return _cache['core']
def block(h):
    c = la_core()
    if h in c: return c[h]
    return la('20' + h[:2] + '-' + h[2:4])['blocks'][h]
def dates():
    ix = json.load(open(os.path.join(DATA, 'index.json')))
    d = dt.date.fromisoformat(ix['first']); e = dt.date.fromisoformat(ix['last'])
    while d <= e:
        yield d.isoformat(); d += dt.timedelta(1)
def of_groups(d):
    rec = la(d[:7])['days'].get(d, {}).get('OF')
    return [rec] + rec.get('alt', []) if rec else []
def of_core_ids():
    c = la_core(); out = set()
    for d in dates():
        for g in of_groups(d): out |= {h for h in g['b'] if h in c}
    return out
def day_strs(d, with_core=False):
    """strings latinas de um dia (forma ordinária), sem o Ordinário (core) por padrão."""
    c = la_core(); out = []
    for g in of_groups(d):
        out += [g['meta']['title'], g['meta'].get('sub') or '']
        out += list((g.get('q') or {}).values())
        out += list(g['meta'].get('fer') or [])
        for h in g['b']:
            if h in c and not with_core: continue
            for i, r in block(h)['rows']: out += row_strs(r)
    return [x.strip() for x in out if x and x.strip()]
