import importlib.util
for name in ('scipy','numpy','pandas','cvxpy','clarabel','osqp','sympy','mpmath','ecos','highspy','scs'):
 print(name, bool(importlib.util.find_spec(name)))
