# One-loop flow (homogeneous Ricci flow) of the "double face" sigma model, target SU(2)^Y/SU(2), Y = M x M torus,
# started at h_k = beta * khat^2.  h_k = symbol of the translation invariant metric K, C = K^{-1} on mean-zero functions.
#   Ric symbol: R_k = 1 - (K C)^(k) + 1/2 h_k^2 (C^2)^(k),   d h_k / dt = - R_k / (2 pi),  t = log(scale).
# beta drops out if t is measured in units of beta.  Pure python; cosine sums done by brute force with tables.
import math,sys
M=int(sys.argv[1]); beta=1.0
co=[math.cos(2*math.pi*j/M) for j in range(M)]
Yp=[(a,b) for a in range(M) for b in range(M)]
def ft(F):   # sum_y F(y) cos(k y), F even in each argument; separable
    H=[[sum(F[a][y]*co[(b*y)%M] for y in range(M)) for b in range(M)] for a in range(M)]
    return [[sum(H[x][b]*co[(a*x)%M] for x in range(M)) for b in range(M)] for a in range(M)]
def ric(h):
    n=M*M
    inv=[[0.0 if (a,b)==(0,0) else 1.0/h[a][b] for b in range(M)] for a in range(M)]
    K=ft(h); C=ft(inv)
    K=[[v/n for v in r] for r in K]; C=[[v/n for v in r] for r in C]
    KC=ft([[K[a][b]*C[a][b] for b in range(M)] for a in range(M)])
    CC=ft([[C[a][b]**2 for b in range(M)] for a in range(M)])
    return [[0.0 if (a,b)==(0,0) else 1-KC[a][b]+0.5*h[a][b]**2*CC[a][b] for b in range(M)] for a in range(M)],C
h=[[beta*(4-2*co[a]-2*co[b]) for b in range(M)] for a in range(M)]
h0=[r[:] for r in h]; t=0.0
def diag(h): return sum(h[a][b] for a in range(M) for b in range(M))/(M*M)
print("M=%d   t/beta   h_low/h_low(0)  h_high/h_high(0)  K(y,y)/K(y,y)(0)  min_k h_k/h_k(0)"%M)
nextp=0.0; step=0
while step<4000:
    R,C=ric(h)
    if t>=nextp:
        rat=[h[a][b]/h0[a][b] for a in range(M) for b in range(M) if (a,b)!=(0,0)]
        print("      %7.3f   %8.4f        %8.4f          %8.4f          %8.4f"%(t,h[0][1]/h0[0][1],h[M//2][M//2]/h0[M//2][M//2],diag(h)/diag(h0),min(rat))); nextp+=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
    # adaptive step: no mode changes by more than 2 per cent
    s=min([0.02*h[a][b]/abs(R[a][b]) for a in range(M) for b in range(M) if (a,b)!=(0,0) and abs(R[a][b])>1e-12])*2*math.pi
    s=min(s,0.25)
    h=[[h[a][b]-s*R[a][b]/(2*math.pi) for b in range(M)] for a in range(M)]; t+=s; step+=1
    if min(h[a][b] for a in range(M) for b in range(M) if (a,b)!=(0,0))<1e-3: break
rat=[(h[a][b]/h0[a][b],a,b) for a in range(M) for b in range(M) if (a,b)!=(0,0)]
print("stop: t/beta=%.3f steps=%d  h_low ratio %.4f  h_high ratio %.4f  K(y,y) ratio %.4f  smallest ratio %.4f at mode %s"%(t,step,h[0][1]/h0[0][1],h[M//2][M//2]/h0[M//2][M//2],diag(h)/diag(h0),min(rat)[0],min(rat)[1:]))
