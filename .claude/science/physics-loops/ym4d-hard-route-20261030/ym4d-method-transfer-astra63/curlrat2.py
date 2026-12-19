import runpy
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from itertools import combinations
import curlrat as c
print([(t,c.comb(t),c.det(*[c.V[i] for i in t])) for t in combinations(list(c.V)[:4],3)])
