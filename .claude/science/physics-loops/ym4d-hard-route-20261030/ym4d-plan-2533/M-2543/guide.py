"""Numerical diagnostic only. Use original radial integration to test both ball formulae."""
import os
import resource
from math import exp, sqrt, fsum, log
from runpy import run_path

priority = os.getpriority(os.PRIO_PROCESS, 0)
assert priority > 0
assert os.environ['OPENBLAS_NUM_THREADS'] == os.environ['OMP_NUM_THREADS'] == '1'
print('inherited nice', priority, 'OpenBLAS / OMP 1')
run_path('falsify.py')

from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import kv, spherical_jn

def c(w, m):
    x = w*m
    return x**3 * kv(3,x) / w**6

def a(m):
    return c(1,m)/c(2,m)

def y(m):
    return 6 + 2*m*kv(2,2*m)/kv(3,2*m)

def b(m):
    return c(4,m)/c(2,m)

def direct(w,m,fun):
    def f(k):
        E = sqrt(k*k+m*m)
        return (k**6/E)*exp(-w*(E-m))*fun(k,E)
    pieces = [quad(f,i,i+3,epsabs=1e-13,epsrel=1e-11,limit=500)[0]
              for i in range(0,180,3)]
    return exp(-w*m)*fsum(pieces)

print('d/h     m0       y_a      G_c      G_127      orbit gain')
for h in [10, 10.25, 10.5, 10.75, 11]:
    target = 2**h
    m0 = brentq(lambda m: a(m)-target,0.001,30)
    def q(m):
        return (target-64)/(a(m)-64)
    def env(m):
        return (1-q(m))/64 + q(m)*b(m)
    def G(m):
        return 6 + q(m)*(y(m)-6)
    mc = brentq(lambda m: target*env(m)-1,m0,30)
    m127 = brentq(lambda m: q(m)-127/128,m0,30)
    print('%5.2f %8.5f %9.5f %9.5f %9.5f %10.5f' %
          (h,m0,y(m0),G(mc),G(m127),-log(target*b(m0))))

print('mass   errors in weighted average, uniform average, G, a ratio, b ratio')
for m in [0.1,1,4,8,12]:
    one = lambda k,E: 1
    z = lambda k: sqrt(3)*k
    c1,c2,c4 = [direct(w,m,one) for w in (1,2,4)]
    D = direct(1,m,lambda k,E:15*spherical_jn(2,z(k))/z(k)**2)/c1
    U = direct(1,m,lambda k,E:3*spherical_jn(1,z(k))/z(k))/c1
    G2 = direct(2,m,lambda k,E:2*E)/c2
    errors = D-c2/c1, U-(1-3*G2/20)*c2/c1, G2-y(m), c1/c2/a(m)-1, c4/c2/b(m)-1
    print(m, *(f'{e:.4g}' for e in errors))
    assert all(abs(e)<1e-8 for e in errors)
rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
print('peak RSS (bytes on macOS)',rss)
assert rss<2_000_000_000
