import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from diagspinlegs import *
a=list(terms(1))[4]
a=[a[i] for i in [5,3,1,0,2,4]]
print(a)
print([vol([t],sum(terms(2),[]),sum(terms(1),[]),1) for t in a])
