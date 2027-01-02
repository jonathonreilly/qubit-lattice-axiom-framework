# GUIDE only: t0/d at which the one-step loss of a massless field drops below 1/4 (C=4) or 3/4 (test (3)); doubling ratio.
def second(p,T): return T**-p-2*(T+1)**-p+(T+2)**-p
def solve(p,frac,d=1.0):
    lo,hi=0.01,1e5
    f=lambda t: 1-second(p,2*(t+d))/second(p,2*t)     # loss fraction, decreasing in t
    for _ in range(200):
        mid=(lo+hi)/2
        if f(mid)>frac: lo=mid
        else: hi=mid
    return lo
for name,p in (("F_12 (t^-4)",4),("stress difference X (t^-8)",8)):
    # large d so that the unit difference step is small against everything
    print(name," one-step loss = 1/4 at t0/d = %.1f ; loss = 3/4 at t0/d = %.2f ; doubling ratio of v(m)-v(2m): 2^-%d"%(solve(p,.25,1000.)/1000,solve(p,.75,1000.)/1000,p+2))
    print("   exact power law: 1/((4/3)^(1/%d)-1) = %.1f"%(p+2,1/((4/3)**(1/(p+2))-1)))
