from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pivota import *
from scipy.optimize import brentq
def edge(t,variant):
 def f(x):
  g=1 if variant.endswith('1') else 12/13
  u=t**g
  A=max(u,(u*.687)**.5)
  B=u**.5
  if variant.startswith('joint'):B=u
  if variant.startswith('ideal'):B=u;A=u
  b=1-2*x*x/(1+x**4)*(1-B)
  return (2*b*(x+x**3)+2*A*x*x+2*x**4)/(1-x**4)*(1+4*x/(1-x))-1
 return brentq(f,.195,.24)
for t in (.5,.53,.55,.57,.6,.63,.65,.66,.67,.7,.72,.75,.77,.8):
 print(t,*(round(edge(t,v),6) for v in ['current','joint','joint1','ideal1']))
