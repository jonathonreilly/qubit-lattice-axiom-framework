# Uniform bound on Phi_G(c n) for all n >= n_b, by monotonicity of each label's term in n.
# Phi_G(M) = 2 P(M,M) + P(M,2M),  P(M3,M4) = sum over colours and (k1,k2,k4) of 2 log((1+x)/(1-x)), x = exp(-M3 omega(k)).
# Label = (colour, th1, th2, th4) with k = th/n.  For fixed label n*omega increases with n, so its term decreases with n.
# Hence for n >= n_b: Phi_G(c n) <= sum over labels present at n_b (zone-boundary labels counted with the multiplicity 2 per
# component k = pi, because +pi n_b and -pi n_b become different labels) + sum over n0 > n_b of the terms, at n0, of all labels
# that are present at n0 and not at n0 - 1.
import math
COL=[(0,1),(1,0),(1,1)]
def om(k1,k2,k4):
    return 2*math.asinh(math.sqrt(math.sin(k1/2)**2+math.sin(k2/2)**2+math.sin(k4/2)**2))
def term(M3,k):
    x=math.exp(-M3*om(*k)); return 2*math.log((1+x)/(1-x))
def thin(n,e):   # integers j with k = pi*j/n, j = e mod 2, -n < j <= n
    return [j for j in range(-n+1,n+1) if (j-e)%2==0]
def base(M4):    # k4 = 2 pi j / M4, -M4/2 < j <= M4/2
    return [j for j in range(-(M4//2)+ (1 if M4%2==0 else 0), M4//2+1)]
def P(n,M3,M4,mult):
    s=0.
    for (e1,e2) in COL:
        for a in thin(n,e1):
            for b in thin(n,e2):
                for d in base(M4):
                    w=1
                    if mult:
                        if a==n: w*=2
                        if b==n: w*=2
                        if 2*d==M4: w*=2
                    s+=w*term(M3,(math.pi*a/n,math.pi*b/n,2*math.pi*d/M4))
    return s
def PhiG(n,c,mult=False):
    M=c*n
    return 2*P(n,M,M,mult)+P(n,M,2*M,mult)
def newlabels(n0,c):
    """terms at n0 of labels not present at n0-1 (|th_mu| > pi (n0-1) for some mu)"""
    s=0.
    M=c*n0
    for (M4,f) in ((M,2.),(2*M,1.)):
        for (e1,e2) in COL:
            for a in thin(n0,e1):
                for b in thin(n0,e2):
                    for d in base(M4):
                        th=max(abs(a),abs(b),abs(2*d*n0/M4))   # in units of pi
                        if th>n0-1+1e-12:
                            w=1
                            if a==n0: w*=2
                            if b==n0: w*=2
                            if 2*d==M4: w*=2
                            s+=f*w*term(M,(math.pi*a/n0,math.pi*b/n0,2*math.pi*d/M4))
    return s
for (c,nb) in ((4,2),(3,3)):
    p=PhiG(nb,c); pm=PhiG(nb,c,True)
    new=[newlabels(n0,c) for n0 in range(nb+1,nb+7)]
    # crude tail for n0 >= nb+7: number of labels <= 12 c n0^3 (with multiplicity <= 8), S >= sin(pi/2*(1-1/n0)) >= 0.98
    tail=sum(8*12*c*n0**3*4.1*math.exp(-c*n0*2*math.asinh(0.98)) for n0 in range(nb+7,200))
    print("c=%d n_b=%d  Phi_G=%.6f  with split labels %.6f  new labels %s  tail<%.1e  uniform bound %.6f"%(c,nb,p,pm,["%.1e"%v for v in new],tail,pm+sum(new)+tail))
    print("   direct values:",[(n,round(PhiG(n,c),6)) for n in range(nb,nb+8)])
