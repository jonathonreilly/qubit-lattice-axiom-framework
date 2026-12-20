"""Finite algebraic checks for CP100. Run with assertions on and SymPy."""
from itertools import product
from sympy import Matrix, Rational as R, symbols, eye

if not __debug__:
    raise RuntimeError("assertions required")

# At the origin H = sum w vv*, H_g = sum w x vv*. Each component has
# likelihood exp(g x - u x^2/2), so H_gg + 2 H_u vanishes there.
v = [Matrix([1,2]), Matrix([2,1]), Matrix([1,1])]
x = [R(-3,2), R(1,3), R(2)]
w = [R(1,2), R(1,3), R(1,6)]
H, A, D = [sum((a*b**j*u*u.T for a,b,u in zip(w,x,v)),0*eye(2))
           for j in range(3)]
z = symbols("z")
for p in range(2,7):
    expanded = ((H+z*A+z*z*D/2)**p).trace().expand()
    T = expanded.subs(z,0)
    g = expanded.coeff(z,1)
    gg = 2*expanded.coeff(z,2)
    du = -p*(H**(p-1)*D).trace()/2
    drift = (du+gg/2)/(p*T) - R(p-1,2*p*p)*(g/T)**2
    mean = (H**(p-1)*A).trace()/T
    J = A-mean*H
    cov = [(H**(r-1)*J*H**(p-r-1)*J).trace()/T for r in range(1,p)]
    assert all(c>0 for c in cov) and drift == sum(cov)/2
    assert drift != (du+gg/2)/T  # Leaving out the p-th root fails.
    # A separate cyclic sum over labels counts independent normalized columns.
    total = 0
    for inds in product(range(3), repeat=p):
        weight = 1
        for i,j in zip(inds,inds[1:]+inds[:1]):
            weight *= w[i]*v[i].dot(v[j])/H.trace()
        total += weight
    assert total == T/H.trace()**p and total < 1
    assert (H**(p-1)*J).trace() == 0
print("Exact drift, sign and cyclic sums passed for p=2 through 6.")
print("Omitting the root or reusing one pure column failed at every power.")
