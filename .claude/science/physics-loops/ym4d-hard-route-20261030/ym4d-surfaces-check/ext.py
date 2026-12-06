# Diagnostic (not a proof step): disc majorant g(beta) = ((beta+rho)/4) A_2(beta+rho) / ((1-rho^2/2) A_1(|beta|-rho))
# for 0 <= beta <= 0.71, rho = 1e-4; is it maximal at 0.71 (so (3) would transfer to all |beta| <= 0.71)?
import mpmath as mp
mp.mp.dps = 30
rho = mp.mpf('1e-4')
def An(n, x):
    t = x*x/4
    return mp.nsum(lambda h: mp.factorial(n)/(mp.factorial(h)*mp.factorial(n+h))*t**h, [0, mp.inf])
def g(b):
    return (b+rho)/4*An(2, b+rho)/((1-rho**2/2)*An(1, max(b-rho, 0)))
vals = [(k/1000, g(mp.mpf(k)/1000)) for k in range(0, 711)]
mono = all(vals[i][1] < vals[i+1][1] for i in range(len(vals)-1))
print("g increasing on grid 0..0.71:", mono, " g(0.71) =", mp.nstr(vals[-1][1], 10), " g(0.71)*e^(7/208) =", mp.nstr(vals[-1][1]*mp.e**(mp.mpf(7)/208), 10))
