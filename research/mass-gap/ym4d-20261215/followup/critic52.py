"""CR52 finite controls. Standard library only. Numerical diagnostics, not a proof."""
from math import exp, fsum, log, log1p, pi, sqrt


def normal(x):
    return exp(-x * x / 2) / sqrt(2 * pi)


def binary(p, x, j, count):
    # Raw pair, independently from the Gaussian path.
    signs = (-1, 1)
    marginal = {-1: 1-p, 1: p}
    step = {(a,b): x*(a == b)+(1-x)*marginal[b] for a in signs for b in signs}
    pair = {(a,b): marginal[a]*step[a,b] for a in signs for b in signs}
    beta = log(pair[1,1]*pair[-1,-1]/(pair[1,-1]*pair[-1,1]))/4
    root = sqrt(beta)
    support = (-2*root, 0., 2*root)
    rho = {w: fsum(pair[a,b] for a,b in pair if root*(a+b) == w)
           for w in support}

    def column(k,y):
        v = {a: (a == y)/marginal[y] for a in signs}
        for _ in range(k):
            v = {a: fsum(step[a,b]*v[b] for b in signs) for a in signs}
        return v

    def trace(k):
        return fsum(marginal[y]*column(k,y)[y] for y in signs)

    # Expectation over a private completion. H evaluated by the raw Bayes rule.
    s = (j-1)//2
    r = j-s-1
    left = {y: column(r,y) for y in signs}
    right = {y: column(s,y) for y in signs}
    odds = log(pair[1,1]/pair[-1,-1])/2

    def H(t,y):
        prob = 1/(1+exp(-odds-2*root*t))
        return right[y][-1]*(1-prob)+right[y][1]*prob

    width = 18/count
    base = [-9+(i+0.5)*width for i in range(count)]
    quad = [(z,width*normal(z)) for z in base]
    joint = {}
    reused = 0.
    margins = []
    for w in support:
        for y in signs:
            def posterior(v):
                return fsum(pair[a,b]*v[a] for a,b in pair if root*(a+b) == w)/rho[w]

            G = posterior(left[y])
            F = fsum(wt*H(w+z,y) for z,wt in quad)
            joint[w,y] = rho[w]*marginal[y]*F*G
            reused += rho[w]*marginal[y]*G*posterior(right[y])
            # Two independent half increments. A literal quadrature of (5).
            test = fsum(w1*log(fsum(w2*H(w+(z1+z2)/sqrt(2),y)**2
                                    for z2,w2 in quad)) for z1,w1 in quad)
            margins.append(test-2*log(F))

    mass = fsum(joint.values())
    assert abs(mass-trace(j)) < 1e-9
    assert abs(reused-mass) > 1e-5  # Perturbation using the same W twice.
    joint = {k: v/mass for k,v in joint.items()}
    tau = {y: fsum(joint[w,y] for w in support) for y in signs}

    def info(row):
        total = fsum(row.values())
        return fsum(row[y]*log(row[y]/(total*tau[y])) for y in signs)

    iw = fsum(info({y: joint[w,y] for y in signs}) for w in support)
    # U has noise variance of 1/2 about each of three inputs.
    a = support[0]-9/sqrt(2)
    h = -2*a/count
    iu = h*fsum(info({y: fsum(joint[w,y]*sqrt(2)*normal(sqrt(2)*(u-w))
                                for w in support) for y in signs})
                for u in (a+(i+0.5)*h for i in range(count)))
    cost = log(trace(2*s+1)*(trace(2*r)+trace(2*r+1))/(2*mass**2))
    assert min(margins) >= -1e-9 and iw >= log(mass)-1e-9
    assert -1e-9 <= iw-iu <= cost+1e-9
    return mass, reused-mass, iw, iw-iu, cost, min(margins)


def product(J, alpha, parity, upper, worst):
    out = 0.
    start = J+1 if worst else J+int(sqrt(J))+3
    for j in range(start, 2*J+1):
        if j % 2 == parity:
            k = 1+2*alpha*(2*J if upper else j)
            numerator = (1 if j == J+1 else 2) if worst else 4
            out -= log1p(numerator/k)
    return 8*exp(out)


if __name__ == '__main__':
    print("p x j   mass   reused-minus-mass   I(W;Y)   loss   upper   min_reverse_slack")
    for par in ((.5,.72,3),(.18,.6,4),(.015,.78,5),(.035,.69,6)):
        coarse = binary(*par,128)
        fine = binary(*par,256)
        assert max(abs(a-b) for a,b in zip(coarse,fine)) < 1e-8
        print(*par,*(f"{u:.8f}" for u in fine))
    # For H(z)=exp(z), d=1, replacing the remaining variance by 1/4
    # at observation variance 3/4 gives reverse slack 2*(1/4)-1 < 0.
    print("exponential-column reverse slack, correct and perturbed", 2*.5-1, 2*.25-1)
    alpha = .25
    print("alpha 1/4, own odd / own even / upper odd / worst odd")
    for J in (1024,16384,262144):
        print(J, *(f"{product(J,alpha,*opt):.8f}" for opt in (
            (1,False,False),(0,False,False),(1,True,False),(1,False,True))))
    print("limits",8*2**(-1/alpha),8*2**(-1/alpha),
          f"{8*exp(-1/(2*alpha)):.8f}",8*2**(-1/(2*alpha)))
