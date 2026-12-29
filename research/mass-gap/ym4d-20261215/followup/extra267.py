"""RP267. Exact finite proof controls with SymPy, without sampling."""
from math import prod
from sympy import I, Matrix, Rational, eye, kronecker_product as kron, sqrt


def squared(m):
    return (m.H*m).trace().expand().simplify()


def row_vectorize(m):
    return Matrix(list(m))


# Complex contraction with a nontrivial order of factors.
F = Matrix([[1,I], [0,0]])/2
E = F.H*F
assert (eye(2)-E).is_positive_definite and F*F.H != E
rho = Matrix([[3,1], [1,2]])/5
long_cut = row_vectorize(rho)
joint = squared(kron(F,F.conjugate())*long_cut)
assert joint == (rho*E*rho*E).trace().simplify()
assert joint != squared(kron(F,F)*long_cut)
assert joint != (rho*E).trace().simplify()**2 * (rho**2).trace()

# A rank-one fiber at each collar suffices with arbitrary phases in the
# omitted registers. A hidden phase inside the fiber spoils the equality.
q = [Matrix([3,4])/5, Matrix([5,12])/13]
eta = Matrix([[2,I], [1+I,-1]])/sqrt(8)
v = Matrix([q[c][x]*eta[c,y] for x in range(2)
            for c in range(2) for y in range(2)])
g = Matrix([sqrt(squared(v[2*i:2*i+2,:])) for i in range(4)])
assert squared(v) == squared(g) == 1
A = Matrix([[1,1], [0,0]])/2
assert squared(kron(A,eye(4))*v) == squared(kron(A,eye(2))*g)
phased = v.copy()
phased[0] *= -1
assert squared(kron(A,eye(4))*phased) != squared(kron(A,eye(2))*g)

# Two conditional laws on two stars, the second reversing the first.
# Each unconditional one-star marginal is fair. Check affinity and the
# entropy inequalities by clearing all logarithms and denominators.
w = [1,4,9,16]
n = sum(w)
p = [Rational(t,n) for t in w]
assert p[0]*p[3] != p[1]*p[2]
mix = [(x+y)/2 for x,y in zip(p,p[::-1])]
assert mix[0]+mix[1] == mix[0]+mix[2] == Rational(1,2)
affinity2 = (sum(sqrt(t)/2 for t in p)**2).simplify()
exp_minus_nD = prod((1/(4*t))**u for t,u in zip(p,w))
exp_minus_n_upper = prod(
    ((t+p[i^1])*(t+p[i^2])/(4*t*t))**w[i]
    for i,t in enumerate(p)
)
assert 1 > affinity2**n > exp_minus_nD > exp_minus_n_upper > 0
assert affinity2**n != 1  # discarding the common conditioning is detectable

# A rare local result on one pure factor and a hidden positive transfer.
# Selecting the same factor again is idempotent, independent experiments
# pay a fresh cost. Omitting the thermal divisor changes the ratio.
psi = Matrix([1,24])/sqrt(577)
filter0 = Matrix([[1,0],[0,0]])
obs = kron(filter0,eye(2))
whole = kron(psi*psi.T,rho)
output = obs*whole*obs
a = output.trace()
P = squared(whole)
assert 0 < a*a < a < 1 and 0 < P < 1
assert squared(output) == P*a*a and obs*output*obs == output
assert squared(output)/a**2 == P == squared(rho)
# Same local diagonal as the pure factor but full which-outcome memory.
mixed = Matrix.diag(a,1-a)
assert (filter0*mixed).trace() == a
assert squared(filter0*mixed*filter0)/a**2 != squared(mixed)
print("RP267 exact conjugation, collar, entropy and selection controls passed")
