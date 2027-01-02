# SU(2), only beta_01 != 0: product of 2d theories. exact Z, Z^tw, Wilson loop, Polyakov correlator
import math
def besI(n,x):
    t=(x/2)**n/math.factorial(n); s=t; k=0
    while t>1e-18*s: k+=1; t*=(x/2)**2/(k*(k+n)); s+=t
    return s
def r_list(b,J=60): # r_j , j=0,1/2,1.. index 2j
    i1=besI(1,b); return [besI(l+1,b)/i1 for l in range(J)]
def lz(r,A,sg=1): return math.log1p(sum((sg**l)*r[l]**A for l in range(1,len(r))))
# check r_j from the integral of characters: a_j = 1/(2j+1) int w chi_j
def a_int(b,l,N=20000):
    s=0
    for i in range(N):
        th=(i+.5)*math.pi/N; s+=math.exp(-b*(1-math.cos(th)))*math.sin((l+1)*th)*math.sin(th)
    return s*2/N/(l+1)
b=3.7; r=r_list(b); print("r_1/2,r_1 from integral vs Bessel:",[abs(a_int(b,l)/a_int(b,0)-r[l]) for l in (1,2)], " c=2/b e^-b I1:",abs(a_int(b,0)-2/b*math.exp(-b)*besI(1,b)))
def eps(n,r): # d=4, n=(n0,n1,n2,n3)
    def LZ(m): return m[2]*m[3]*lz(r,m[0]*m[1])
    N=[2*x for x in n]; e=[]
    for i in range(4):
        m=N[:]; m[i]=n[i]; e.append(2*LZ(m)-LZ(N))
    return max(e)
for b in (1.0,5.0,20.0):
    r=r_list(b); print("beta",b,"exact tension",-math.log(r[1]),"3/(2b)=",1.5/b)
    for m in (4,8,12):
        lead=8*r[1]**(2*m*m); e=eps((m,m,1,1),r)
        print("  m",m,"eps/lead %.6f"%(e/lead if lead>1e-280 else float('nan')),"eps %.3g"%e,"sigma %.5f"%(math.log(1/(50*e))/(2*m*m)) if 0<e<=0.01 else "  test fails")
# direct test of Theorem 6 in this model over many boxes
worst=[0]*5; cnt=0
for b in (0.05,0.3,1,3,8,30):
    r=r_list(b)
    for n0 in range(1,9):
        for n1 in range(1,9):
            for tr in ((1,1),(1,3),(2,2)):
                n=(n0,n1)+tr; e=eps(n,r)
                if e<=1e-60 or e>0.01: continue
                cnt+=1; s=math.log(1/(50*e))/(2*n0*n1)
                worst[0]=max(worst[0],s/(-math.log(r[1])))          # sigma<=exact tension
                N0,N1=2*n0,2*n1; A=N0*N1; vol=4*tr[0]*tr[1]
                Zp=1+sum(r[l]**A for l in range(1,60)); Od=sum(r[l]**A for l in range(1,60,2)); g=vol*math.log1p(2*Od/(Zp-2*Od))
                worst[1]=max(worst[1],g/(0.03*math.exp(-s*A)) if s*A<600 else 0)
                for T in range(1,N0//2+1):
                    for R in range(1,N1//2+1):
                        a=T*R; w=0
                        for l in range(0,58):
                            for lp in (l-1,l+1):
                                if lp>=0: w+=(lp+1)/(l+1)*r[lp]**a*r[l]**(A-a)
                        w/=2*Zp; worst[2]=max(worst[2],w/(3*math.exp(-s*a)))
                for L in (2*n0,4*n0,2*n0+1,2*n0+3):                      # Polyakov correlator N1->infinity : 1/4 r^{LR}; also non-dyadic L
                    for R in range(1,6): worst[3 if L in (2*n0,4*n0) else 4]=max(worst[3 if L in (2*n0,4*n0) else 4],0.25*r[1]**(L*R)/(2*math.exp(-s*L*R)))
print("boxes passing",cnt,"| max sigma/exact %.4f, twist/bound %.3g, W/bound %.3g, Polyakov/bound %.3g (dyadic L) %.3g (other L)"%tuple(worst))
