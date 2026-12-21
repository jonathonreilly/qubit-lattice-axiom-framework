"""WS133. Interpolate signed action scores on unequal finite mixtures."""
from math import exp, fsum, log


def bridge(rows, u, a):
    # row=(positive weight, six real signed face contributions for u=0,1,2)
    def integral(pin):
        total = score = 0.
        for weight, charges in rows:
            for j in (range(3) if pin is None else [pin]):
                work = sum(charges[j])
                v = weight*exp(a*work)
                total += v
                score += work*v
        return total/(3 if pin is None else 1), score/total
    z1, s1 = integral(u)
    z0, s0 = integral(None)
    return log(z1/z0), s1-s0


def model(seed):
    return [(i+1, [tuple((((i+1)*(u+seed)+j*j+seed*j) % 13-6)/13
                         for j in range(6)) for u in range(3)]) for i in range(4)]


def check(f, h):
    # Haar mass 1/3 at each link. No Wilson simulation is needed.
    direct = score = price = miss = 0.
    for u in range(3):
        def diff(a):
            return bridge(f,u,a)[1]-bridge(h,u,a)[1]
        assert bridge(f,u,0)[0] == bridge(h,u,0)[0] == 0.
        p = exp(bridge(f,u,1)[0])/3
        q = exp(bridge(h,u,1)[0])/3
        x = log(p/q)
        steps = 256
        def avg(fn):
            return fsum((1 if i in (0, steps) else 2+2*(i%2))*fn(i/steps)
                        for i in range(steps+1))/(3*steps)
        y = avg(diff)
        assert abs(x-y) < 1.e-9
        # The conditional expectation of the label report times mixture mass.
        label = .5*(p*(2*y-2)+q*2)
        assert label >= -1.e-9
        assert abs(label-(p*x-p+q)) < 1.e-9
        direct += p*x
        score += label
        price += x*x*(p+q)/2
        miss += (avg(lambda a: diff(a)**2)-y*y)*(p+q)/2
    assert abs(score-direct) < 1.e-9
    assert 0 < direct <= price
    assert miss > 1.e-7


if __name__ == "__main__":
    assert __debug__
    for i in range(1, 9):
        check(model(i), model(i+1))
    print("8 conditional mixtures, 24 pinned links, all shared-interpolation biases detected")
