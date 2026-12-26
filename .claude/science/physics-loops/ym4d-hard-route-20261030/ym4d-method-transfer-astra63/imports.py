import importlib.util
print({m:bool(importlib.util.find_spec(m)) for m in ["numpy","scipy","sympy","cvxpy","scs","clarabel","cvxopt","mpmath","gmpy2"]})
