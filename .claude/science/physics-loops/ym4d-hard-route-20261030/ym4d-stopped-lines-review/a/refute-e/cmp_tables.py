import re,os,json
from math import gcd
here=os.path.dirname(os.path.abspath(__file__))
P=[2305843009213693951,2305843009213693921,2305843009213693907,2305843009213693723,2305843009213693693]
for i in range(5):
    for j in range(i): assert gcd(P[i],P[j])==1
def crt(res):
    x,m=0,1
    for r,p in zip(res,P):
        k=((r-x)*pow(m,-1,p))%p; x+=m*k; m*=p
    return x
D={}
for line in open(os.path.join(here,'tables.out')):
    t=line.split(); D.setdefault(t[0],{}).setdefault(int(t[2]),{})[int(t[1])]=list(map(int,t[3:]))
mine={}
for nm in('O','R','M'):
    mine[nm]=[crt([D[nm][n][k][0] for k in sorted(D[nm][n])]) for n in sorted(D[nm])]
W=[0]*60
for ax in range(4):
    T=D['W%d'%ax]
    for n in sorted(T):
        j=n//2
        if j<13: continue
        vals=[crt([T[n][k][c] for k in range(5)]) for c in range(127)]
        best=0
        for p in range(13,j+1):
            s=sum(vals[(k*p)%127]+vals[(-k*p)%127] for k in range(1,j//p+1))
            best=max(best,s)
        W[j]+=best
src=open(os.path.join(here,'../../record/ym4d-method-transfer-astra63/PivotLookup.lean')).read()
def arr(nm): return eval(re.search(r'def %s : Array Nat := #(\[.*?\])'%nm,src).group(1))
print('folded  equal:',arr('folded')==mine['O'],len(mine['O']))
print('wrap    equal:',arr('wrap')==W)
print('marked  equal:',arr('marked')==mine['M'])
print('residue equal:',arr('residue')==mine['R'])
ret=[l.split('\t') for l in open(os.path.join(here,'../../record/ym4d-e85/returns.tsv')).read().strip().split('\n')[1:]]
print('returns.tsv column 3 equals marked:',[int(x[2]) for x in ret if x[2]!='NA']==arr('marked'))
json.dump({'O':mine['O'],'W':W,'M':mine['M'],'R':mine['R']},open(os.path.join(here,'mytables.json'),'w'))
