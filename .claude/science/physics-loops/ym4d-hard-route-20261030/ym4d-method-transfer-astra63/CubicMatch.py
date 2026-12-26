from pathlib import Path
import re
D=Path(__file__).resolve().parent
def data(name):return (D/(name+'.lean')).read_text()
a=data('CurrentRowsB');b=data('CurrentSourceB');h=data('WardRank51x1');c=data('CubicScalar')
assert h[:h.index('theorem component0')].replace('R2456.WardRank51x1','R2456.CubicScalar')==c[:c.index('def row3 :')]
for i in [3,6,7,10,11]:assert next(l for l in h.splitlines() if l.startswith(f'def row{i} :')) in c.splitlines()
assert b[b.index('def cycleSum'):b.index('-- Single contraction')] in c
for i in range(22):assert next(l for l in b.splitlines() if l.startswith(f'def srow{i} :')) in c.splitlines()
p=a[a.index('def fEat'):a.index('def fJa')].replace('def fEat','def oldpat')
for i in range(9):
 u,den=re.search(r'theorem minv'+str(i)+r' : (.*) = (\d+)\*X '+str(i)+r' :=',a).groups()
 v,t,k=re.search(r'theorem previous'+str(i)+r' : 160\*\((.*)\) = \((-?\d+):Int\)\*96\*(\d+) :=',c).groups()
 assert k==den and v==u.replace('mrow','srow')
 p=p.replace(f'X {i}',f'({t})')
assert p in c
print('All six row definitions, tensor and jet template, field, 22 source lines, nine inverses and substituted pattern matched.')
