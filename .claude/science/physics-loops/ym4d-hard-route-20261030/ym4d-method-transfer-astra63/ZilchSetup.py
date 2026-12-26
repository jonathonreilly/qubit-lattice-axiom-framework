import importlib.util as f
for m in ['sympy','numpy','gmpy2','scipy','flint','numba']:print(m,f.find_spec(m)!=None)
