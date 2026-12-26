"""GP206b, Python 3 standard library. Signs, seam pairing and trace Holder."""
from itertools import product
from math import cosh, exp, fsum, log, prod, sqrt, tanh


def close(a,b):
    assert abs(a-b) < 1e-10*max(1.,abs(a),abs(b)), (a,b)


def column(J):
    # Enumerate the complete periodic signs. The two lifted sign sets
    # are summed independently in column(J+J).
    return fsum(exp(sum(j*x*y for j,x,y in zip(J,z,z[1:]+z[:1])))
                for z in product((-1,1),repeat=len(J))) / 2**len(J)


def pairs(J):
    tau = prod(tanh(j) for j in J)
    c = prod(cosh(j) for j in J)
    one = column(J)
    two = column(J+J)
    close(one,c*(1+tau))
    close(two,c*c*(1+tau*tau))
    return one,sqrt(two),tau


# A hidden common field correlates the groups. Average all independent
# seam flips at each fixed hidden value before comparing the two integrals.
short = rough = rhs = loss = 0.
m1 = m2 = 0.
for z, mass in ((.31,.8),(1.6,.2)):
    for h,k in product((-1,1),repeat=2):
        a,b,t = pairs([z,.8*z,1.1*z,h*z])
        c,d,u = pairs([.9*z,1.2*z,z,k*.8*z])
        w = mass/4
        short += w*a*c
        rough += w*b*d
        rhs += w*a*c*sqrt((1+t*t)*(1+u*u))
        loss += w*a*c*(log(1+t*t)+log(1+u*u))
        m1 += w*a*c*sqrt(1+t*t)
        m2 += w*a*c*sqrt(1+u*u)
close(rough,rhs)
assert abs(rough/short - (m1/short)*(m2/short)) > 1e-6
assert 2*log(rough/short) > loss/short > 0
a,b,t = pairs([1.3,1.1,1.6,-1.2])
assert a < b and t < 0
# Identifying the signs in advance would give a instead of b.
assert abs(a-b) > .1

# Unequal positive crossing matrices. Enumerate all closed walks to
# compare their trace with the product of replicated traces.
def tr(mats):
    return fsum(prod(A[i][j] for A,i,j in zip(mats,z,z[1:]+z[:1]))
                for z in product((0,1),repeat=len(mats)))


A = [((2.,.4),(.4,.7)), ((1.,.8),(.8,1.1)),
     ((.9,.4),(.4,2.)), ((1.,.25),(.25,1.))]
assert all(M[0][0]*M[1][1] > M[1][0]**2 for M in A)
assert tr(A)**4 < prod(tr([M]*4) for M in A)
# Lower twisting symmetry requires flipping each group independently.
w = [pairs([1.3,1.1,1.6,k*1.2]) for k in (-1,1)]
coupled = fsum(a*a for a,b,t in w)
paired = fsum(a*a*(1+t*t) for a,b,t in w)
assert abs(paired-fsum(b*b for a,b,t in w)) > .1
print("GP206b passed: sign enumeration, independent seams, joint quotient, Jensen and replicated transfers")
