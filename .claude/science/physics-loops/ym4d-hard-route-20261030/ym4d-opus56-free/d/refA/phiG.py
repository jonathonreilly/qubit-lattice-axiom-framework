# Independent evaluation of Phi_G(n;M) from eigenvalues of L_0, two ways, plus the bound (2.4).
import math
pi = math.pi
def logdetL0(n, M3, M4):
    # direct sum over all momenta, no closed form in k3
    s = 0.0
    for e1, e2 in ((0,1),(1,0),(1,1)):
        A = [4*math.sin((2*pi*j+pi*e1)/(2*n))**2 for j in range(n)]
        B = [4*math.sin((2*pi*j+pi*e2)/(2*n))**2 for j in range(n)]
        C3 = [4*math.sin(pi*j/M3)**2 for j in range(M3)]
        C4 = [4*math.sin(pi*j/M4)**2 for j in range(M4)]
        for a in A:
            for b in B:
                for c in C4:
                    abc = a+b+c
                    for d in C3:
                        s += math.log(abc+d)
    return s
def phiG_direct(n, M):
    return logdetL0(n, 2*M, 2*M) - 4*logdetL0(n, M, M)
def P(n, L, M4):
    # P_3(L,M4) = sum 2 log((1+x)/(1-x)), x = e^{-L w}
    s = 0.0
    for e1, e2 in ((0,1),(1,0),(1,1)):
        A = [4*math.sin((2*pi*j+pi*e1)/(2*n))**2 for j in range(n)]
        B = [4*math.sin((2*pi*j+pi*e2)/(2*n))**2 for j in range(n)]
        C4 = [4*math.sin(pi*j/M4)**2 for j in range(M4)]
        for a in A:
            for b in B:
                for c in C4:
                    w = 2*math.asinh(math.sqrt(a+b+c)/2)
                    x = math.exp(-L*w)
                    s += 2*(math.log1p(x)-math.log1p(-x))
    return s
def phiG(n, M):
    return 2*P(n, M, M) + P(n, M, 2*M)
def omega(n): return 2*math.asinh(math.sin(pi/(2*n)))
if __name__ == "__main__":
    print("omega_1 =", omega(1), " n*omega_n:", [round(n*omega(n),5) for n in (1,2,3,4,6,8,12,24,48,96)])
    print("two ways, small cases:")
    for n, M in ((1,1),(1,2),(2,2),(2,3),(3,2),(1,5)):
        print(n, M, phiG_direct(n,M), phiG(n,M))
    print("m=3 (M=3n):", [(n, round(phiG(n,3*n),5)) for n in (2,3,4,8,12,16,24,32)])
    print("m=4 (M=4n):", [(n, round(phiG(n,4*n),6)) for n in (2,3,4,8,12,16,24,32)])
    print("m=2 (M=2n):", [(n, round(phiG(n,2*n),5)) for n in (2,3,4,8,12,16)])
    print("bound (2.4) vs exact:")
    for n in (1,2,3,4,8):
        for M in (3*n, 4*n, 6*n):
            X = math.exp(-M*omega(n))
            print(n, M, "exact %.3e  bound %.3e  ok=%s" % (phiG(n,M), 48*n*n*M*X/(1-X), phiG(n,M) <= 48*n*n*M*X/(1-X)))
    # smallest M with 2 Phi_G <= 1/50 (Step 4 with omega -> 0) and with Phi_G < 1/50
    for n in (1,2,3,4,6,8,12):
        M1 = next(M for M in range(1,200) if phiG(n,M) < 0.02)
        M2 = next(M for M in range(1,200) if 2*phiG(n,M) <= 0.02)
        print("n=%d  least M with Phi_G<1/50: %d,  with 2Phi_G<=1/50: %d" % (n, M1, M2))
