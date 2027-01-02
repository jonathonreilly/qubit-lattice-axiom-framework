import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from diagspinmore import *
vs=[(vol([t],sum(terms(2),[]),sum(terms(1),[]),1)+vol(sum(terms(1),[]),sum(terms(2),[]),[t],1))//2 for t in a]
print(vs,sum(vs))
