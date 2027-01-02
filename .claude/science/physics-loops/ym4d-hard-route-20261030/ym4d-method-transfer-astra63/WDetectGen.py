from WDetect import *
from ZKGen import emit,check,D
def mk(stem):
 s='namespace R2456.'+stem+'\n'+(D/'WDetectRules.txt').read_text()+'\n'
 for a,b in it.product([0,1],repeat=2):
  L,R,A=trial(a,b)
  t=f'U{a}{b}'
  for i,z in enumerate(R):
   s+=f'def {t}r{i} : Int := '+' + '.join(f'({v})*X {j}' for j,v in enumerate(A[i,:]))+'\n'
   s+=check(f'{t}c{i}',' + '.join('entry '+(' '.join(str(x) for x in [a,b,*z,*k[:4],j])) for j,k in enumerate(L))+f' = {t}r{i}')
  V=A.inv()
  for i,h in enumerate(V.tolist()):
   d=int(sp.ilcm(1,*[int(v.q) for v in h]))
   s+=check(f'{t}i{i}',' + '.join(f'({int(d*v)})*{t}r{j}' for j,v in enumerate(h))+f' = {d} * X {i}')
 emit(stem,s)
if __name__=='__main__':
 import sys
 mk(sys.argv[1])
