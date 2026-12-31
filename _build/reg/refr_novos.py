"""refrões do salmo só dos países indicados em SO (não toca nos dados já publicados)"""
import os,re
s=open('/tmp/reg/run_refr.py').read();i=s.index('# base\n');j=s.index("for f in sorted(glob.glob('mass/reg/*/pt.json'))")
s=s[:i]+s[j:];s=s.replace("glob.glob('mass/reg/*/pt.json')","[f'mass/reg/{c}/pt.json' for c in os.environ['SO'].split()]").replace("json.dump(log,","0 and json.dump(log,")
k=s.index("print('não usados'");s=s[:k]+s[s.index('\n',k)+1:]
exec(s)
for x in log:
  if x[2] in('Salmo 78, 1-2. 34-35. 36-37. 38',) or x[0] in('2027-01-17','2028-01-16','2027-01-09','2027-09-28','2027-10-21','2027-07-26','2028-09-26','2028-12-12'): print(x,R[x[3]]['pt'])
