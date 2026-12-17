"""CHC58. Exact unpaired-row test and Gaussian adverse product."""
from fractions import Fraction as Q
from math import cosh, log, tanh


def verify(length, r, half):
    # Independent increments of unit variance, tested one at a time.
    C, S = (r + 1/r)/2, (r - 1/r)/2
    k, b = 1 - 1/C, (S/C)**2/2
    w = lambda i: (r**i - r**(-i))/2
    coeff = lambda i: w(i)-w(i-1)
    m = [Q(0)] + [coeff(i) for i in range(1,length+1)]
    if half:
        m[-1] /= 2
    W = sum(m)
    z = b + k*(1-k)*W**2 if half else coeff(length)**2/(4*C*C)
    if half:
        assert z/b == (r**(2*length-1)+r**(1-2*length)+2)/4
    for index in range(length+1):
        # F_i contains increment index iff i <= index.
        f = [int(i <= index) for i in range(length+2)]
        V = sum(m[i]*f[i] for i in range(1,length+1))**2
        P = Q(0)
        for i in range(1,length+1):
            a = coeff(i-1)/(2*C)
            P += (m[i]*f[i] - a*f[i-1] - (m[i]-a)*f[i+1])**2
        assert P == k*V + b - z*f[length] - b*(f[0]-f[1])/2
        if index == length:
            # Changing the sign of the lost endpoint contribution fails.
            assert P != k*V + b + z
    return length+1


if __name__ == "__main__":
    total = sum(verify(n, r, half) for n in (1,2,3,7,13)
                for r in (Q(1001,1000), Q(5,4), Q(3)) for half in (False, True))
    print("Exact increment identities for both sources", total)
    for j in (16, 32, 64):
        m = j
        M, h = 2*m*j, 1/j
        H = (M/2 - 1.5)*h
        fast, slow = 1.5/j, 1/(2*M)
        cap = 1/(cosh(h)-1)
        peak = lambda g: 2/(cosh(g)-1)
        assert peak(fast) < cap < peak(slow)
        # Twice the earlier threshold is significant in the fast band.
        assert peak(fast) > 1/(2*cosh(h)*(cosh(h)-1))-1
        J1 = lambda g: -0.5*log(tanh(g)*tanh(M*g/2))
        JN = lambda g: -log(tanh(M*g/2))
        first = (J1(fast)+J1(slow))/cosh(H)**2
        lower = (JN(fast)+JN(slow)-first)/(cosh(h)*tanh(H)**2)
        assert JN(fast) <= J1(fast)/cosh(H)**2 and lower > 1.4
        print("j", j, "product residual lower %.7f" % lower)
