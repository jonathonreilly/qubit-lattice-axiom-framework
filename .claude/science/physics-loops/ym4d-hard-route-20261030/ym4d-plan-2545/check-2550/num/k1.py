# G1: the common-sign test (K1) by a direct finite-volume solution of
#   -(d/p) (p u'/D)' + c u = f ,  f = tanh s, D = 1+sech^2 s, p = exp(-s^2/2d) cosh s / Z, c = d/Z.
# A continuous even/odd reduction is used: u is odd, solve on [0, S], u(0)=0, no flux at S.
import numpy as np, math
def solve(d, n=400000):
    lZ = 0.5*math.log(2*math.pi*d)+d/2
    S = d+14*math.sqrt(d)
    # graded grid: fine near 0
    x = np.linspace(0,1,n+1); s = S*(0.15*x+0.85*x**3)
    mid = 0.5*(s[1:]+s[:-1]); h = np.diff(s)
    def lp(t): return -t*t/(2*d)+t+np.log1p(np.exp(-2*t))-math.log(2)-lZ
    c = math.exp(math.log(d)-lZ)
    p_mid = np.exp(lp(mid)); D_mid = 1+1/np.cosh(mid)**2
    # unknown u at nodes 1..n; conductance k_i between node i and i+1
    k = d*p_mid/D_mid/h
    vol = np.zeros(n+1); w = p_mid*h/2; vol[1:] += w; vol[:-1] += w
    f = np.tanh(s)
    # flux elimination (stable): solve  k[i-1](u_i-u_{i-1}) + k[i](u_i-u_{i+1}) + c vol_i u_i = vol_i f_i
    # LDL^T from the right end with positive pivots, separating the conductance part (GTH style)
    # let e_i = effective conductance to the left at node i coming from the right part
    g = np.zeros(n+1); src = np.zeros(n+1)
    # node n: only k[n-1]; mass c vol
    G = c*vol[n]; R = vol[n]*f[n]
    Gs=[0.0]*(n+1); Rs=[0.0]*(n+1); Gs[n]=G; Rs[n]=R
    for i in range(n-1,0,-1):
        ki = k[i]; den = ki+G
        R = vol[i]*f[i]+R*ki/den
        G = c*vol[i]+G*ki/den
        Gs[i]=G; Rs[i]=R
    u = np.zeros(n+1)
    for i in range(1,n+1):
        u[i] = (Rs[i]+k[i-1]*u[i-1])/(k[i-1]+Gs[i])
    du = np.diff(u)/h
    v = du/D_mid
    m = 1/np.cosh(mid)**2
    W = p_mid*h*2          # both signs of s
    f2 = np.sum(W*np.tanh(mid)**2)
    um = 0.5*(u[1:]+u[:-1])
    r = f2-c*np.sum(W*np.tanh(mid)*um)
    joint = c*d*d*np.sum(W*m*v*v); diag = c*d*np.sum(W*m*v*v)
    r2 = d*np.sum(W*m*v)   # r = E[m sum v_i]
    ev2 = c*d*np.sum(W*v*v)
    norm = np.sum(W)
    return norm,f2,r,r2,joint/d,diag,ev2,c
g=(3*math.pi/4)/(2+3*math.pi/4); J=(1-g)/2
print("prediction: r -> %.5f   joint/d and diagonal -> %.5f"%(1-g, math.pi/2*J*J))
print("%4s %10s %9s %9s %9s %10s %10s %9s"%("d","norm","|f|^2","r","E[m Sv]","joint/d","diagonal","cE|v|^2"))
for d in (2,4,8,16,24,32,48,64):
    n,f2,r,r2,j,dg,ev,c = solve(d)
    print("%4d %10.7f %9.5f %9.5f %9.5f %10.5f %10.5f %9.5f   joint/diag=%.6f  c=%.2e"%(d,n,f2,r,r2,j,dg,ev,j*d/dg,c))
