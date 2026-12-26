# Computer-assisted bound: K_{N,1} < 0 for ALL N >= N0 = 17 at once (same rounding convention as iv_S1.py).
# With W = N|a| and |k| = |a| = W/N <= W/N0:  W(1 - |k|^2/8) <= X = N omega <= W, and tau = rho X with 1 - |k|^2/12 <= rho <= 1.
#   F(rho) = F(1) - (1-rho)(A1 + 2 A2) + (1-rho)^2 A2,  A2 < 0,  F(1) = pi (T1-T2+T3-T4) at tau = X,
#   A1 + 2 A2 = pi [ 3X(2C^2+1)/(4 s^4) - X^2(4C^3-2C^2+8C-1)/(4 s^5) ].
# Upper bound:  K <= (1/(2 pi^2)) int 4 pi W^2 sup_X [ F(1) + eps |A1+2A2| ] dW over W < 12, plus tails.
import numpy as np
REL=1e-12; N0=17
up=lambda x: x*(1+REL); dn=lambda x: x*(1-REL)
q=1.00002; x0=5e-4; m=int(np.log(12.5/x0)/np.log(q))+2; X=x0*q**np.arange(m+1); C=np.cosh(X); s=np.sinh(X); a,b=slice(0,-1),slice(1,None)
n1=X*X*(2*C*C-2*C+1)/8; n2=9*C/8; n3=.75*X*(2*C*C+1); n4=X*X*C*(2*C*C+3)/4; p=.75*X*(2*C*C+1); r=X*X*(4*C**3-2*C*C+8*C-1)/4
U=lambda n,k: up(up(n[b])/dn(s[a]**k)); L=lambda n,k: dn(dn(n[a])/up(s[b]**k))
f1=np.pi*(U(n1,5)-L(n2,3)+U(n3,4)-L(n4,5)); d=np.pi*np.maximum(abs(U(p,4)-L(r,5)),abs(L(p,4)-U(r,5))); f1=f1+abs(f1)*REL; d=d*(1+REL)
def table(h):
    T=[h];k=1
    while 2*k<=len(h): T.append(np.maximum(T[-1][:-k],T[-1][k:])); k*=2
    return T
def q_(T,i,j):
    l=np.floor(np.log2(j-i+1)).astype(int); A=np.empty(i.shape)
    for lv in np.unique(l): w=l==lv; A[w]=np.maximum(T[lv][i[w]],T[lv][j[w]-2**lv+1])
    return A
W=1e-3*(12/1e-3)**(np.arange(20001)/20000); W0,W1=W[:-1],W[1:]
xl=dn(W0*(1-(W0/N0)**2/8)); xl=np.minimum(xl,dn(W1*(1-(W1/N0)**2/8))); xh=up(W1)
i=np.searchsorted(X,xl,side='right')-1; j=np.searchsorted(X,xh,side='left')-1; assert i.min()>=0 and j.max()<len(f1)
sup=q_(table(f1),i,j)+up((W1/N0)**2/12)*q_(table(d),i,j)
vol=4*np.pi*(W1**3-W0**3)/3; main=(sup*vol).sum()+(abs(sup)*vol).sum()*1e-9
inner=160/.99*2*np.pi*(1e-3)**2                    # W < 1e-3, |F| <= 160/X
# outer region W > 12: X >= max(11.2, .48 W); for X >= 11: |F| <= pi*( X^2 C^2/(4 s^5) + 9C/(8 s^3) + 9 X C^2/(4 s^4) + 5 X^2 C^3/(4 s^5) ) <= 60 (1+X^2) e^{-2X}
t=np.arange(12,400,.01); Xb=np.maximum(11.2,.48*t); outer=(60*(1+(t+.01)**2)*np.exp(-2*Xb)*4*np.pi*(t+.01)**2*.01).sum()
print("K_{N,1} <= %.4f for all N >= %d   (main %.4f, inner %.1e, outer %.1e)"%((main+inner+outer)/(2*np.pi**2),N0,main/(2*np.pi**2),inner/(2*np.pi**2),outer/(2*np.pi**2)))
# non-rigorous check of the inequalities used for X and tau, and of the bound for |F| at large X
rng=np.random.default_rng(0); k=rng.uniform(-1,1,(3,200000))*np.pi*rng.random(200000)**.5; K=np.sqrt((k*k).sum(0)); om=2*np.arcsinh(np.sqrt((4*np.sin(k/2)**2).sum(0))/2)
print("check: min(omega/|k|) = %.4f (>= .48);  min over |k|<.75 of omega/|k| - (1-|k|^2/8) = %.2e;  min of tanh(om/2)/(om/2) - (1-|k|^2/12) = %.2e;  max omega/|k| = %.6f"%((om/K).min(),(om/K-(1-K*K/8))[K<.75].min(),(np.tanh(om/2)/(om/2)-(1-K*K/12)).min(),(om/K).max()))
x=np.linspace(11,40,5000); c,S=np.cosh(x),np.sinh(x); print("check: max |F| e^{2X}/(1+X^2) for X in (11,40), rho in (0,1): %.2f (<= 60)"%max(np.max(abs(np.pi*((rr*x)**2*(2*c*c-2*c+1)/(8*S**5)-9*c/(8*S**3)+.75*rr*x*(2*c*c+1)/S**4-(rr*x)**2*c*(2*c*c+3)/(4*S**5)))*np.exp(2*x)/(1+x*x)) for rr in (0,.3,.6,1)))
