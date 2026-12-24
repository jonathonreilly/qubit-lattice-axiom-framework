# final remark: g(M') <= (M'/M-1)(g(2M)+S_i(M)).  SU(2) product model d=4 and d=3 (beta_01=bL, beta_02 or beta_23)
# (1) literal reading: fixed M (e.g. 2M = side of the torus 2^k n): S_i(M) versus e^{-sigma A}
# (2) corrected: M=2^{k+m} n_i, other transverse side 2^{k+m+1} n_j : g(M') <= 0.023 (M'/M-1) q^{2^{k+m-1}}
import random
src=open('su2prod.py').read().split("random.seed")[0]
exec(src)
random.seed(5)
def solve2(f,t,lo=0.0,hi=20.0,n=50):
    for _ in range(n):
        mid=(lo+hi)/2
        if f(mid)>t: hi=mid
        else: lo=mid
    return lo
worst=0;cnt=0
for it in range(300):
    n=[random.choice([1,1,2,3,5]) for _ in range(4)]; tg=0.01*random.choice([0.999,random.random(),10**(-3*random.random())])
    full=[2*x for x in n]
    bL=solve2(lambda b:max(Model(n,b,0.0).di(0,[n[0]]+full[1:]),Model(n,b,0.0).di(1,[full[0],n[1]]+full[2:])),tg)
    bT=solve2(lambda b:max(Model(n,0.0,b).di(2,full[:2]+[n[2],full[3]]),Model(n,0.0,b).di(3,full[:3]+[n[3]])),tg)
    M=Model(n,bL,bT); q=50*M.eps(n,[0,1,2,3])
    for k in range(1,4):
        for m in range(1,4):
            for i in (2,3):
                N=[2**k*n[0],2**m*n[1],0,0]; j=5-i; N[j]=2**(k+m+1)*n[j]; Mm=2**(k+m)*n[i]
                for f in (2,2.37,3,7.7,50):
                    Mp=int(f*Mm+0.999); N[i]=Mp; rhs=0.023*(Mp/Mm-1)*q**(2**(k+m-1))
                    if rhs>1e-280: cnt+=1; worst=max(worst,M.g01(N)/rhs)
print("corrected remark: cases",cnt,"worst ratio %.5f"%worst)
# literal reading: torus N=2^k n lengthened, 2M = 2^k n_2 ; here n=(1,1,1,1)
print("literal reading, n=(1,1,1,1), torus 2^k n, 2M=2^k:")
for tg in (1e-2,1e-4,1e-6):
    n=[1]*4; full=[2]*4
    bL=solve2(lambda b:Model(n,b,0.0).di(0,[1,2,2,2]),tg*0.999); M=Model(n,bL,bL); q=50*M.eps(n,[0,1,2,3])
    for k in (1,2,3):
        Mm=2**(k-1); N=[2**k]*4; N[2]=Mm; NN=list(N); NN[2]=2*Mm
        print("  eps=%.1e k=%d A=%d  e^{-sigma A}=%.3e  g(2M)=%.3e  S_2(M)=%.3e"%(tg,k,4**k,q**(2**(2*k-1)),M.g01(NN),M.Si(2,N)))
# plane section growing at fixed M
print("fixed M=2, n3=2, growing plane section L x L: S_2(M)")
M=Model([1]*4,solve2(lambda b:Model([1]*4,b,0.0).di(0,[1,2,2,2]),0.00999),solve2(lambda b:Model([1]*4,b,0.0).di(0,[1,2,2,2]),0.00999))
for L in (4,16,64,256,1024): print("   L=%d  A=%d  S_2(2)=%.3e"%(L,L*L,M.Si(2,[L,L,2,2])))
