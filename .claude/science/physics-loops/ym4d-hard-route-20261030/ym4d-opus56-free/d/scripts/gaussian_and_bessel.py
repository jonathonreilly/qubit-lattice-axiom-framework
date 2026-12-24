import math
# Gaussian limit of the base criterion for the twisted thin torus
def p(n,Mt,Mc):  # purity defect: time length Mt, base circle Mc
    tot=0.0
    for (e1,e2) in [(0,1),(1,0),(1,1)]:
        for a in range(n):
            A=4*math.sin((2*math.pi*a+math.pi*e1)/(2*n))**2
            for b in range(n):
                Bq=4*math.sin((2*math.pi*b+math.pi*e2)/(2*n))**2
                for c in range(Mc):
                    m=A+Bq+4*math.sin(math.pi*c/Mc)**2
                    w=2*math.asinh(math.sqrt(m)/2); x=math.exp(-Mt*w)
                    if x>1e-18: tot+=2*math.log((1+x)/(1-x))
    return tot
def PhiG(n,M): return 2*p(n,M,M)+p(n,M,2*M)
def omega(n): return 2*math.asinh(math.sin(math.pi/(2*n)))
print('n  M   Phi_G      bound48     omega_n  n*omega_n')
for n in [1,2,3,4,6,8,12]:
    for m in ([2,3,4] if n>1 else [3,4,6]):
        M=m*n; x=math.exp(-M*omega(n))
        print(n,M,'%.3e'%PhiG(n,M),'%.3e'%(48*n*n*M*x/(1-x)),'%.4f'%omega(n),'%.4f'%(n*omega(n)))
# Bessel ratios c_l = I_{l+1}(b)/I_1(b): check -log c_l >= 0.4 eps l(l+2) for l+1/2<=b and the Amos-type bound
def logI(nu,x):
    # log I_nu via series in log form
    best=None; s=0.0; t0=None; k=0
    lt=nu*math.log(x/2)-math.lgamma(nu+1); terms=[]
    m=lt; 
    k=0; cur=lt
    while True:
        terms.append(cur); m=max(m,cur); k+=1
        cur=cur+2*math.log(x/2)-math.log(k)-math.log(nu+k)
        if cur<m-45 and k>x: break
    return m+math.log(sum(math.exp(t-m) for t in terms))
worst=9e9; worstA=9e9
for b in [1.5,3,5,10,20,40,80,160]:
    L1=logI(1,b); prev=L1
    for l in range(1,int(b-0.5)+1):
        L=logI(l+1,b); r=(L1-L)/(l*(l+2)/b); worst=min(worst,r)
        # ratio bound I_{nu+1}/I_nu <= exp(-asinh((nu+1/2)/b)), nu=l
        worstA=min(worstA,(prev-L)-math.asinh((l+0.5)/b)); prev=L
print('min over tested of (-log c_l) b/(l(l+2)) =',worst,' min slack in ratio bound =',worstA)
