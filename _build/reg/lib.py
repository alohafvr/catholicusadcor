import json,glob,datetime as D,os
B='/home/claude/catholicusadcor/mass/data/'
_c={}
def load(l,ym):
  if (l,ym) not in _c: _c[l,ym]=json.load(open(f'{B}{l}/{ym}.json'))
  return _c[l,ym]
def core(l): return load(l,'core')
def day(l,d): return load(l,d[:7])['days'][d]
def blk(l,d,h): return load(l,d[:7])['blocks'].get(h) or core(l).get(h)
def txt(x): return ''.join(s['t'] for s in x.get('s',[]))
LG=['la','pt','en','es','it','fr','de','pl']
def blk(l,d,h):
  if h in core(l): return core(l)[h]
  b=load(l,d[:7])['blocks']
  if h in b: return b[h]
  if h[:4].isdigit():
    p=f'20{h[:2]}-{h[2:4]}'
    if os.path.exists(f'{B}{l}/{p}.json'): return load(l,p)['blocks'].get(h)
FE=['2027-01-01','2027-01-06','2027-02-02','2027-02-10','2027-03-19','2027-03-25','2027-03-26','2027-03-27','2027-04-05','2027-05-06','2027-05-27','2027-06-04','2027-06-24','2027-06-29','2027-08-06','2027-09-14','2027-11-01','2027-11-02','2027-11-09','2027-12-08','2027-12-24','2027-12-25']
def dates():
  o=set(FE);d=D.date(2027,1,3)
  while d.year==2027: o.add(str(d));d+=D.timedelta(7)
  return sorted(o)
def groups(l,s,f): 
  r=day(l,s).get(f); return [r]+r.get('alt',[]) if r else []
