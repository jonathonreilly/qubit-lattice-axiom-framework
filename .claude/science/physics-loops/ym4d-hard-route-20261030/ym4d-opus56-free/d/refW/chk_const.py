# independent check (referee W): doubling constants, omega_n, Gaussian defect Phi_G
import math
def Psi(D,x):
    Q=x; tot=0.0
    for k in range(1,D+1):
        tot+=2**(D-k+1)*math.expm1(Q)**2
        Q=2*Q+2*math.expm1(Q)**2
    return tot
for D,x,K in [(2,1/50,13),(3,1/1000,57),(4,1/1000,244)]:
    m=max(Psi(D,x*j/200)/(x*j/200)**2 for j in range(1,201))
    print("Psi_%d/x^2 max on (0,%g] = %.3f  (file: <= %d)"%(D,x,m,K))
for n in [1,2,3,10,100]:
    print("n*omega_n, n=%d: %.4f"%(n,n*2*math.asinh(math.sin(math.pi/(2*n)))))
def logD(n,M3,M4):   # log det L_0 by the product over all four momenta (no closed form)
    s=0.0
    for e1,e2 in [(0,1),(1,0),(1,1)]:
        a1=[4*math.sin((2*math.pi*a+math.pi*e1)/n/2)**2 for a in range(n)]
        a2=[4*math.sin((2*math.pi*a+math.pi*e2)/n/2)**2 for a in range(n)]
        b3=[4*math.sin(math.pi*c/M3)**2 for c in range(M3)]
        b4=[4*math.sin(math.pi*c/M4)**2 for c in range(M4)]
        thin=[x+y for x in a1 for y in a2]; base=[x+y for x in b3 for y in b4]
        for u in thin:
            for w in base: s+=math.log(u+w)
    return s
for c in (3,4):
    for n in (2,3,4,8):
        M=c*n
        PhiG=-4*logD(n,M,M)+logD(n,2*M,2*M)
        print("Phi_G(%dn), n=%d: %.6f"%(c,n,PhiG))
