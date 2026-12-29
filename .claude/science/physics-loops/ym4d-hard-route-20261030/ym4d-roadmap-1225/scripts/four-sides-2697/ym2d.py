# Exact 2D Yang-Mills on the torus, SU(n), twist w:  Z_w(a) = sum_r e^{-a C2(r)} cos(2 pi w |r|/n),  a = g^2 A/2.
# irreps = n distinct numbers l_1>...>l_n (integers for n odd, half-integers for n even) modulo a common shift by 1;
# C2 = (1/2)[ sum l^2 - P^2/n - n(n^2-1)/12 ], P = sum l, class |r| = P mod n (up to a constant that is 0 for the symmetric choice).
import numpy as np, math
def Zall(n,a):
    s=2 if n%2==0 else 1; R=int(n/2+math.sqrt(2*45/a)+2)
    ls=[l+0.5 for l in range(-R-1,R+1)] if s==2 else list(range(-R,R+1))
    M=s*n*(R+1); dp=np.zeros((n+1,2*M+1)); dp[0,M]=1.0; mu=(n*n-1)/12.0
    for l in sorted(ls,key=abs):
        u=int(round(l*s)); wt=math.exp(-0.5*a*(l*l-mu))
        for c in range(n-1,-1,-1):
            sh=np.zeros(2*M+1)
            if u>0: sh[u:]=dp[c][:-u]
            elif u<0: sh[:u]=dp[c][-u:]
            else: sh[:]=dp[c]
            dp[c+1]+=wt*sh
    P=np.arange(-(n//2),-(n//2)+n); return P,np.array([dp[n,M+s*p]*math.exp(0.5*a*p*p/n) for p in P])
def lz(n,a,w):
    P,z=Zall(n,a); return math.log((z*np.cos(2*math.pi*w*P/n)).sum())
if __name__=="__main__":
    for a in (0.3,1.0):
        ex=sum((-1)**(d-1)*math.exp(-a*(d*d-1)/4) for d in range(1,80)); print("SU(2) check",a,math.exp(lz(2,a,1)),ex)
    dims=[1,3,3,8,6,6,10,10]; c2=[0,4/3,4/3,3,10/3,10/3,6,6]
    print("SU(3) check a=3:",math.exp(lz(3,3.0,0)),sum(math.exp(-3*c) for c in c2)+2*math.exp(-3*16/3)+math.exp(-3*8)+2*math.exp(-3*28/3))
    for n in (2,3,4,5,6,7,8,9,10,11,12,14,16,20,24):
        out=[]
        for w in range(1,n//2+1):
            if math.gcd(w,n)!=1: continue
            best=(-9,0)
            for x in np.exp(np.linspace(math.log(0.6),math.log(14),28)):      # x = n a
                try: d=4*lz(n,x/n,w)-lz(n,4*x/n,w)
                except ValueError: continue
                best=max(best,(d,x))
            out.append((best[0],w,best[1]))
        lo=min(out); w1=[o for o in out if o[1]==1][0]
        print("n=%2d  w=1: max_A D = %8.4f (at g^2 n A/2 = %.2f);  best twist w=%d: max_A D = %8.4f (at %.2f);  A->0 end: %.2f"%(n,w1[0],w1[2],lo[1],lo[0],lo[2],-3*math.log(n)))
