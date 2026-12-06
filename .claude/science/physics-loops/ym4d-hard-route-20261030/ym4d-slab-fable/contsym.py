# exact t,v integrals of the continuum slab kernels (unit height), via sympy
import sympy as sp
K,u,w=sp.symbols('K u w',positive=True)
GD=sp.sinh(K*u)*sp.sinh(K*(1-w))/(K*sp.sinh(K))
GN=sp.cosh(K*u)*sp.cosh(K*(1-w))/(K*sp.sinh(K))
def tri(expr):
    e=sp.expand(expr.rewrite(sp.exp))
    a=sp.integrate(e,(u,0,w))
    b=sp.integrate(sp.expand(a),(w,0,1))
    return sp.simplify(2*b)
Is=tri(GN*GD)
ID=tri((w-u)**2*GD**2)
IN=tri((w-u)**2*GN**2)
import pickle
pickle.dump((Is,ID,IN),open('contsym.pkl','wb'))
for name,e in (('Ispin',Is),('ID2',ID),('IN2',IN)):
    print(name,'=',e)
    print('  K=3:',sp.N(e.subs(K,3),15),' K=30:',sp.N(e.subs(K,30),15))
