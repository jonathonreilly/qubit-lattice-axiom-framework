# The weak-coupling limit G_G(x,y)=exp(x E(y) + g(x;y)) of the centre-projected trace, exact mode sums.
import math,itertools
def modes(n,y):
    out={}
    for c in range(3):
        a1=0 if c==0 else 1; a2=0 if c==1 else 1
        for k1 in range(n):
            for k2 in range(n):
                for k in range(y):
                    w2=4*math.sin(math.pi*(2*k1+a1)/(2*n))**2+4*math.sin(math.pi*(2*k2+a2)/(2*n))**2+4*math.sin(math.pi*k/y)**2
                    w2=round(w2,12); out[w2]=out.get(w2,0)+1
    return [(2*math.asinh(math.sqrt(v)/2),m) for v,m in out.items()]
def E(n,y): return -sum(m*w for w,m in modes(n,y))
def g(n,x,y): return -2*sum(m*math.log1p(-math.exp(-x*w)) for w,m in modes(n,y))
def f(n,x,y): return x*E(n,y)+g(n,x,y)
def s(n,x,y): return math.expm1(g(n,x,y))
if __name__=="__main__":
    mx=max(abs(f(n,x,y)-f(n,y,x)) for n in (2,3,4) for x in (3,4,5,7) for y in (3,5,8))
    print("symmetry f(x,y)=f(y,x): max error %.1e"%mx)
    print(" n   n*omega_n   s_G(2n;4n)   s_G(3n;6n)   (1/D)log(1/(18 s_G)) * n at D=3n, 6n, 12n")
    for n in (2,3,4,6,8,12):
        wn=2*math.asinh(math.sin(math.pi/(2*n)))
        r=[n*math.log(1/(18*s(n,K*n,2*K*n)))/(K*n) for K in (3,6,12)]
        print("%2d   %.4f      %.4f       %.5f     "%(n,n*wn,s(n,2*n,4*n),s(n,3*n,6*n)),["%.3f"%v for v in r])
    # contraction and interpolation lemmas tested on this exact two-axis system
    bad=0;worst=0;cnt=0
    for n in (2,3,4):
        for D in range(3,13):
            s0=s(n,D,2*D)
            if s0<=1/40:
                s1=s(n,2*D,4*D); cnt+=1; worst=max(worst,s1/s0**2); bad+=(s1>18*s0**2)
                for M in range(2*D,4*D): bad+=(s(n,D,M)>(1+s0)**(M/D)-1+1e-12)
    print("contraction s(2D;4D)<=18 s(D;2D)^2: %d cases, largest ratio %.2f, violations (with interpolation) %d"%(cnt,worst,bad))
