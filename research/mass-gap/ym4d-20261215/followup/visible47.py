"""VS47. Finite exact and high-precision checks of the rare-state test."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F


def signs():
    with localcontext() as ctx:
        ctx.prec = 80
        for eps in (D(1)/2, D(1)/20, D(1)/10**4, D(1)/10**16):
            for z in (D(0), D('0.125'), D('0.99999999999999999999'), D(1)):
                m = ((1-eps)*(1-eps+z*eps)).sqrt() + (eps*(eps+z*(1-eps))).sqrt()
                rho = 4*z*eps*(1-eps)
                assert rho <= m*m-1+D('1e-65')
                assert m-1 <= (z*rho).sqrt().sqrt()+D('1e-65')
                a, b = (1-eps+eps*z)/(1+z), (eps+(1-eps)*z)/(1+z)
                marg, stat = (a, b), (1-eps, eps)
                score = D(0)
                for i in range(2):
                    for j in range(2):
                        x, y = marg[i]*stat[j], marg[j]*stat[i]
                        score += x*2*(x*y).sqrt()/(x+y)
                assert abs((1+z)*score - m*m) < D('1e-65')
            print("rare mass", eps, "rho", format(rho, '.7g'),
                  "upper", format(m*m-1, '.7g'), "affinity", format(score, '.7g'))
            if eps == D('0.5'):
                assert score == 1 and rho == 1  # Marginal affinity alone fails.


def products():
    base = [F(1), F(999, 1000), F(1, 3), F(1, 3)]
    heat = lambda k: sum(z**k for z in base)
    p = lambda k: heat(2*k)/heat(k)**2
    prod = F(1)
    for r in range(1, 8):
        prod = prod**2*p(2**(r-1))
        assert prod == heat(2**r)/heat(1)**(2**r)
        assert F(1) <= prod*heat(1)**(2**r) <= heat(1)
    wrong = p(1)*p(2)**2
    assert wrong != heat(4)/heat(1)**4
    print("Dyadic product to depth 7 exact. Reversing exponents rejected.")


def charge():
    for k in range(2, 9):
        z = [F(1)] + [1-F(1, 10**7)]*(k-1) + [F(1, 10000)]*3
        H = sum(z)
        p = sum(x*x for x in z)/H**2
        assert H > k and p < 1/H-sum(z[k:])/(2*H**2)
    print("Separate charge and swap deficit passed for ranks 2 through 8.")


if __name__ == "__main__":
    signs()
    products()
    charge()
