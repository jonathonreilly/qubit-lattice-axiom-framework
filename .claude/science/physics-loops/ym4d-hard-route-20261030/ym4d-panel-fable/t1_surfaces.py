# T1: Fisher-zero screen on exactly solvable SU(2) Wilson complexes (weight exp(b*tr(U)/2)).
# lam_n(b) = 2 I_n(b)/b  (n = dimension >= 1); lam_n(0)=delta_{n1}.
# torus with F faces: Z = sum_n lam_n^F ; sphere (cube surface, F=6): sum_n n^2 lam_n^6
# two cubes sharing a face: sum_{a,b,c} N_abc a b c lam_a^5 lam_b lam_c^5
# Criterion (fixed before run): REFUTED at the 2D level if min |Z(b)/lam_1^F| over the stadium
# dist(b,[0,2]) <= 0.2 is < 1/2 for some member (zero or near-zero), or the argument of Z winds.
import cmath, math
def lam(n, b, K=60):
    # 2 I_n(b)/b = sum_k (b/2)^(2k+n-1) / (k! (k+n)!)
    h = b/2; t = h**(n-1)/math.factorial(n); s = t
    for k in range(1, K):
        t = t*h*h/(k*(k+n)); s += t
    return s
NMAX = 14
def fus(a,b,c):  # dims; SU(2) fusion
    return 1 if (abs(a-b) < c < a+b and (a+b+c) % 2 == 1) else 0
def Zs(b):
    L = [None]+[lam(n,b) for n in range(1,NMAX+1)]
    out = {}
    for F in (1,2,4,16,36,64,1296):
        out['torus F=%d'%F] = sum((L[n]/L[1])**F for n in range(1,NMAX+1))
    out['sphere F=6'] = sum(n*n*(L[n]/L[1])**6 for n in range(1,NMAX+1))
    out['two cubes'] = sum(fus(a,bb,c)*a*bb*c*(L[a]/L[1])**5*(L[bb]/L[1])*(L[c]/L[1])**5
                           for a in range(1,NMAX+1) for bb in range(1,NMAX+1) for c in range(1,NMAX+1))
    out['|lam2/lam1|'] = abs(L[2]/L[1]); out['|lam1|'] = abs(L[1])
    return out
def stadium_boundary(delta, top=2.0, m=400):
    pts=[]
    for i in range(m+1): pts.append(complex(top*i/m, -delta))
    for i in range(1,m+1): pts.append(top+delta*cmath.exp(1j*(-math.pi/2+math.pi*i/m)))
    for i in range(1,m+1): pts.append(complex(top-top*i/m, delta))
    for i in range(1,m): pts.append(delta*cmath.exp(1j*(math.pi/2+math.pi*i/m)))
    return pts
for delta in (0.2, 0.5, 1.0, 2.0, 3.0):
    pts = stadium_boundary(delta)
    vals = [Zs(p) for p in pts]
    print('delta', delta)
    for k in vals[0]:
        if k.startswith('|'):
            print('   %-12s min %.5f max %.5f' % (k, min(v[k] for v in vals), max(v[k] for v in vals)))
            continue
        mn = min(abs(v[k]) for v in vals)
        w = 0.0
        for i in range(len(vals)):
            w += cmath.phase(vals[(i+1)%len(vals)][k]/vals[i][k])
        print('   %-14s min|Z/lam1^F| %.6f  zeros inside (winding) %d' % (k, mn, round(w/(2*math.pi))))
