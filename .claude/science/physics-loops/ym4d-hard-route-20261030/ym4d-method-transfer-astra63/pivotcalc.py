# guide inputs verified later
from pathlib import Path
import sys
p=str(Path(__file__).resolve().parent)
if p not in sys.path:sys.path.insert(0,p)
from pivotguide import *
import json,functools
ref=json.loads((L/'ym4d-walk85c-repair-check-opus/heat_tables.json').read_text())
def lo(j):
 a=ref['O'][j]-4*sum(5**(j-i-1)*cyl(0,i) for i in range(2,j))
 if j<=28:return min(ray(0,j),a)
 return a
@functools.lru_cache(None)
def co(j):
 n=j-1
 return 6*5**j+16*sum((j-i)*5**(j-i-1)*lo(i) for i in range(2,j))+30*(ref['W'][n]+4*sum(5**(i-1)*ref['W'][n-i] for i in range(1,n)))
@functools.lru_cache(None)
def fo(j):
 return min(lo(j)+6*ref['W'][j],co(j),finite(0,j) if j<=28 else math.inf)
def mul(P,Q):
 return [[sum(a*b for a,b in zip(r,c)) for c in zip(*Q)] for r in P]
# P,A,AA,A3,A4 states previous run. New square switches at 2, same-run 1, parallel 2. For middle k steps, activate opposing inner runs A2 ->(A1 or P); first run ignore.
def matrix(a):
 return [[1,4,0,0,0],[2,2,1,0,0],[2*a,2*a,0,1,0],[2,2,0,0,1],[2,3,0,0,0]]
# include all outgoing, conditional on incoming f. Mark steps source/dest issue check.
import numpy as np
def T(x,a):
 M=np.array(matrix(a))
 # already inside run ignore first (arbitrary input). max opposite-sum suppressed if first partial starts. add sixth "initial current-run" row
 h=np.zeros((6,6));h[:5,:5]=M
 h[5]=[2,2,0,0,0,1]
 K=np.eye(6)-x*x*h@h
 return (np.linalg.solve(K,np.ones(6))[[0,5]]).max() if min(np.linalg.solve(K,np.ones(6)))>0 else math.inf
def total(y,t):
 a=patched(y,t)[0]
 R=T(y,a)
 val,j=min((2*(sum(fo(i)*y**(2*i) for i in range(2,r))+co(r)*y**(2*r)*R)-48*y**6,r)for r in range(12,61))
 return val,j,R,a
def cap(beta,x):
 r=beta/12
 for j in (4,3,2,1):r=beta/(2*(j+1)+beta*r)
 rho=2/3*(1+beta**2/24)
 h=4*(beta/(4+beta**2/6))**6
 return (math.log(x/r)+4.9*(h+rho*4*x**6)+3.85*(h+4*x**6))/(2+.7*(1+rho))
if __name__=='__main__':
 for x in (.201,.2015,.202,.2023,.2025,.203,.2035,.204,.2045,.205):
  print('x',x,'room',*(round(cap(b,x),7)for b in (.81601,.82,.8223,.825)))
  print([(t,round(w,3),j,round(r,1),round(w/(t-.5),3)) for t in (.65,.68,.7,.72,.75,.78,.8,.82,.85) for (w,j,r,a) in [total(x,t)]])
