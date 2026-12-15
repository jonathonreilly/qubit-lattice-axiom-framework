from pathlib import Path
import re
D=Path(__file__).parent
A,B,C=[(D/(s+'.lean')).read_text().splitlines() for s in ['CurrentJets','CurrentRowsB','CurrentSourceB']]
def table(x,p):
 return {l.split()[1]:l for l in x if re.match('def '+p+r'(\d+)(x\d+)? : Terms',l)}
for p in 'aq':assert table(A,p)==table(B,p)
assert table(A,'a')==table(C,'a')
def fetch(t,p):return next(z for z in t if z.startswith(p))
for i in range(22):
 x=fetch(B,'theorem mcheck'+str(i)+' : ').split(' : ')[1].split(' = ')[0]
 y=fetch(C,'theorem rhs'+str(i)+' : ').split(' : ')[1].split(' = ')[0]
 x=re.sub(r' q\d+ q\d+ ',' ',x)
 assert y==x.replace('wardOp','sourceOp').replace('divOp','sourceDiv')
s=fetch(B,'theorem minv20 : ').split(' : ')[1].split(' = ')[0]
t=fetch(C,'theorem pair : ').split(' : ')[1].split(' * 1 = ')[0]
assert s.replace('mrow','srow')==t
print('lists, row choices and dual multipliers match')
for u in A:
 if u.startswith('def ') and ': Terms :=' in u:assert any(' '+u.split()[1]+' = true' in t for t in A)
for x in B:
 if x.startswith('theorem ') and 'inv' in x:
  assert max(int(v) for v in re.findall(r'\d+',x))<10**7
 if x.startswith('def ') and 'row' in x:
  assert max(int(v) for v in re.findall(r'\d+',x))<10**3
print('table bounds and coverage checked')
