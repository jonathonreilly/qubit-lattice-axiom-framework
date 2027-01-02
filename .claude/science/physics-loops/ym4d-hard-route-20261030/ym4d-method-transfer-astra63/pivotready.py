from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pivota as p
from pivota import *
reals=ast.literal_eval(Path(__file__).with_name('quotient8h.log').read_text())
m.vertpi=lambda r,z: reals[r] if r<24 else 999*25**r
m.T=adj
T=adj
src=Path(__file__).with_name('pivotmodel.py').read_text().split('def rule(')[1].split('if __name__')[0]
src=src.replace('else 32*x**6))/(2*s)**d','else min(2**d,2)*32*x**6))/(2*s)**d').replace('sum(H)+4*x**4','sum(H)+4*x**4')
# replace pm[24], C[24] by collision; Vpi used only up to 23 for r=24.
Vpi=m.Vpi
exec('def realrule('+src)
if __name__=='__main__':
 for x in (.2024,.2026,.2028,.203,.2032,.2034):
  print(x,min((v,s,R,w)for s in [t/100 for t in range(71,84,1)] for R in (36,40,42,44,46,48,50)for v,w in [realrule(x,s,1,R=R,beta=.823)]))
 realrule(.2029,.77,1,R=42,beta=.823,verbose=True)
