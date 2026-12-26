# GUIDE: K_{N,S} of Theorem E for the smallest boxes and for two cubes, with the code of torus.py
import sys; sys.path.insert(0,'work')
from torus import K
for N,S,n in ((3,1,1e6),(7,1,1e6),(5,2,1e6),(9,2,1e6),(15,2,1e6),(13,13,1e5),(25,25,1e5),(31,31,1.2e5)):
    m,e=K(N,S,n); print("N=%d S=%d  K=%+.4f(%.4f)"%(N,S,m,e),flush=True)
