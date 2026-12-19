"""SM97a, finite exact controls of the sampling and transfer algebra."""
from fractions import Fraction as Q


def check(test, name):
    if not test:
        raise ArithmeticError(name)


def phase(i):
    # exp(2 pi i * i/4) in rational real and imaginary coordinates
    return ((1,0),(0,1),(-1,0),(0,-1))[i%4]


def abs2(pair):
    return pair[0]**2 + pair[1]**2


def sum_pairs(terms):
    u,v = 0,0
    for x,y in terms:
        u,v = u+x,v+y
    return u,v


def scaled_phase(x,i):
    r,t = phase(i)
    return r*x,t*x


def sampling():
    # Real, even finite Fourier packet. Sample its inverse at four points.
    modes = list(range(-9,10))
    coeff = {k: Q((-1)**(abs(k)//3), k*k+2) for k in modes}
    weights = {k: (1+k*k)**3 for k in modes}
    dual = {k: weights[k]*coeff[k]**2 for k in modes}
    failed_principal = False
    lost_cross_terms = False
    for target in range(-2,2):
        # Direct evaluation on reduced grid without testing alias membership.
        def sample(c):
            return sum_pairs(scaled_phase(c[k]/4, (k-target)*j)
                             for j in range(4) for k in modes)
        grid,energy = sample(coeff),sample(dual)
        aliases = [k for k in modes if (k-target)%4==0]
        check(grid == (sum(coeff[k] for k in aliases),0), "amplitude alias")
        check(energy == (sum(dual[k] for k in aliases),0), "weighted alias")
        a = sum(Q(1,weights[k]) for k in aliases)
        check(abs2(grid) <= a*energy[0], "weighted Cauchy")
        failed_principal |= abs2(grid) > coeff[target]**2
        lost_cross_terms |= abs2(grid) > sum(coeff[k]**2 for k in aliases)
    check(failed_principal, "insensitive to dropping aliases")
    check(lost_cross_terms, "insensitive to missing mixed terms")
    print("Four-mode alias groups match the direct grid, with both omissions detected")


def backward_shift():
    # Compare shift on a row at time 5 to a multiplier on its propagated vector.
    shifts = ((-2,Q(2,5)),(-1,Q(3,5)))
    for eigen in (Q(1,97),Q(2,3),Q(1)):
        direct = sum(a*eigen**(5+j) for j,a in shifts)
        mult = sum(a*eigen**j for j,a in shifts)
        wrong = sum(a*eigen**(-j) for j,a in shifts)
        check(direct == eigen**5*mult, "backward transfer sign")
        check(mult >= 1/eigen, "buffer amplification")
        check((direct == eigen**5*wrong) == (eigen==1), "reversed shift")
    print("Backward smearing agrees with common-earlier-row propagation")


if __name__ == "__main__":
    sampling()
    backward_shift()
