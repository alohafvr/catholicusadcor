import csv,json,re
B=json.load(open('/tmp/reg/miss_memB.json'))
R={}
for r in csv.reader(open('/tmp/ext/drc/drc.csv')):
  if r[1].isdigit(): R[r[0],int(r[1]),int(r[2])]=r[3]
N={}
for k in {k[0] for k in R}:N[k]=k
MAP={'Sirach':['Sirach','Ecclesiasticus'],'Tobit':['Tobit','Tobias'],'Psalm':['Psalms'],'2 Samuel':['II Samuel'],'2 Kings':['II Kings'],'Haggai':['Haggai','Aggeus'],'Jonah':['Jonah'],'Zechariah':['Zechariah'],'Wisdom':['Wisdom'],'Daniel':['Daniel']}
def raw(b,c,v):
  if b=='Psalm': c=c-1 if c not in(119,) or True else c
  for n in MAP.get(b,[b]):
    if (n,c,v) in R: return R[n,c,v]
IR={'saith':'says','hath':'has','doth':'does','dost':'do','hast':'have','art':'are','wast':'were','wilt':'will','shalt':'shall','canst':'can','didst':'did','hadst':'had','mayst':'may','mayest':'may','goest':'go','cometh':'comes','goeth':'goes','unto':'to','ye':'you','thee':'you','thou':'you','thy':'your','thyself':'yourself','yea':'yes','sayest':'say','knowest':'know','wouldst':'would','shouldst':'should','couldst':'could','spake':'spoke','wherefore':'therefore','thither':'there','hither':'here','whither':'where','whithersoever':'wherever','wheresoever':'wherever','morrow':'morrow','begat':'begot','drew':'drew','bade':'bade','shew':'show','shewed':'showed','sheweth':'shows','shewing':'showing'}
def mod(t):
  t=t.strip()
  t=re.sub(r'\b([Tt])hine\b(?= [aeiouhAEIOUH])',lambda m:'Your' if m[1]=='T' else 'your',t);t=re.sub(r'\bthine\b','yours',t)
  def f(m):
    w=m[0];l=w.lower()
    if l in IR: r=IR[l];return r.capitalize() if w[0].isupper() else r
    return w
  t=re.sub(r"[A-Za-z]+",f,t)
  t=re.sub(r'\b(\w+?)eth\b',lambda m:m[0] if m[0].lower() in('teeth','seth','japheth','nazareth','beth','elizabeth','heth','goliath') or m[0][0].isupper() else (m[1]+('es' if re.search(r'(s|sh|ch|x|z|o)$',m[1]) else 's')),t)
  return t
if __name__=='__main__':
  import sys
  for i,(b,c,v) in enumerate(B):
    if i==177: continue
    r=raw(b,c,v);print(f'{i}|{mod(r) if r else "???"}')
