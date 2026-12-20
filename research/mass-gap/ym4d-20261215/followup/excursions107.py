"""Finite checks for EX107. These do not sample a Wilson law."""
from fractions import Fraction as Q
from math import exp, log, log1p

def test_wait():
    # A kernel and a very small weight are both allowed.
    atoms = [(Q(0), Q(1, 4)), (Q(1, 3), Q(749, 1000)),
             (Q(99, 100), Q(1, 1000))]
    m = [sum(p * x**t for x, p in atoms) for t in range(83)]
    assert m[0] == 1
    count = 0
    for j in (1, 3, 10, 25):
        for w in (0, 1, 5, 30):
            for length in (1, 2, 9, 20):
                t = 2*w + length
                assert (m[t]/m[2*w])**min(j, t) >= m[j]**length
                count += 1
    print('exact normalized spectral ratios', count)

def test_hits():
    # Integrate the periodic selector exactly against test densities 1,2y,3y².
    p = Q(1, 17)
    k = 257
    for d in (1, 2, 3):
        v = sum(((i+p)/k)**d - Q(i, k)**d for i in range(k))
        assert abs(v-p) <= (d-1)*d*p/k
    # The two choices below allow the conditional hit probability to change.
    j = 64
    q = 512
    p = Q(1, q)
    law = [Q(1), Q(0)]
    for _ in range(q):
        x, y = (law[0]*(1-p+p/j), law[1]*(1-p-p/j))
        law = [(2*x+y)/3, (x+2*y)/3]
    assert sum(law) <= (1-p+p/j)**q
    print('three selector moments, no-hit probability', round(float(sum(law)), 6))

def test_controls():
    for j in (64, 256, 1024):
        # Log weight ratios avoid loss of the small component through underflow.
        r = j.bit_length()-1
        ans = []
        for energy in (0.5, 2.**(-r)):
            initial = -j-log1p(-exp(-j))
            assert abs((exp(-1)+exp(initial-energy))/(1+exp(initial))-exp(-1)) < 1e-12
            inverse = exp(-(initial+4*j*(1-energy)))
            late = (exp(-energy)+inverse*exp(-1))/(1+inverse)
            assert abs(late-exp(-energy)) < 1e-12
            ans.append(round(late, 6))
        print('j', j, 'post-wait controls', ans)

if __name__ == '__main__':
    test_wait()
    test_hits()
    test_controls()
