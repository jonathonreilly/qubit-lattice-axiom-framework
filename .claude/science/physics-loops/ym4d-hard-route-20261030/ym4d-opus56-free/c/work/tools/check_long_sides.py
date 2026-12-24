# usage: python3 -I tools/check_long_sides.py [seed]
# Tests (Ch) and (Ci) of C.9 and C.4 in the exactly solvable SU(2) theory with only beta_01, beta_23 != 0 (d = 4)
# and only beta_01 != 0 (d = 3).  log Z(n) = n2 n3 l_a(n0 n1) + n0 n1 l_b(n2 n3), l(A) = log sum_j r_j^A, r_j = I_{2j+1}/I_1.
import math,random,sys
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def bessel_ratios(b,J=60):
    # I_{n}(b)/I_1(b), n = 1..J+1, by downward recurrence
    N=J+40+int(b); a=[0.0]*(N+2); a[N]=1e-300
    for n in range(N,0,-1):
        a[n-1]=a[n+1]+2*n/b*a[n]
        if a[n-1]>1e250:
            for k in range(n-1,N+1): a[k]*=1e-250
    return [a[n]/a[1] for n in range(1,J+2)]
def lse(v):
    m=max(v); return m+math.log(sum(math.exp(x-m) for x in v if x-m>-700))
class Plane:
    def __init__(s,b):
        s.b=b; s.lr=[math.log(x) for x in bessel_ratios(b) if x>0] if b>0 else [0.0]
    def l1p(s,A):        # log( log sum_j r_j^A ), i.e. log of l(A)
        v=[A*x for x in s.lr[1:]]
        if not v: return -math.inf
        t=lse(v); return math.log(math.log1p(math.exp(t))) if t>-30 else t
    def l(s,A):
        return math.exp(s.l1p(A)) if s.l1p(A)>-700 else 0.0
    def logodd(s,A):     # log of o = sum_{half integer} r^A / sum_all r^A
        v=[A*x for x in s.lr[1::2]]
        if not v: return -math.inf
        return lse(v)-s.l(A)
    def loggtw(s,A):     # log of -log(1-2 o)
        lo=s.logodd(A)
        return math.log(-math.log1p(-2*math.exp(lo))) if lo>-30 else lo+math.log(2)
def logd(x,y,z):         # log(2x-y) given logs, for l-values: 2 l(A) - l(2A) computed stably below
    return None
def ladd(*v):
    v=[x for x in v if x>-math.inf]
    return lse(v) if v else -math.inf
def lsub(a,b):           # log(e^a-e^b)
    if b==-math.inf: return a
    d=b-a
    if d>=0: return -math.inf
    return a+math.log(-math.expm1(d))
def L(n,a,b): # list of (weight, plane, area)
    return [(n[2]*n[3],a,n[0]*n[1]),(n[0]*n[1],b,n[2]*n[3])]
def logZl(n,a,b): return ladd(*[math.log(w)+p.l1p(A) for w,p,A in L(n,a,b)])   # log of log Z
def logdi(n,i,a,b):
    e=list(n); e[i]*=2
    return lsub(math.log(2)+logZl(n,a,b),logZl(e,a,b))
def eps(n,a,b,dirs):
    return max(logdi([n[j]*(1 if j==i else 2) if j in dirs else n[j] for j in range(4)],i,a,b) for i in dirs)
cnt=0;wCi=-math.inf;wCh=-math.inf;wC4=-math.inf;bad=0;tried=0
wrong=0
while cnt<20000 and tried<400000:
    tried+=1
    d=random.choice((3,4))
    ba=math.exp(random.uniform(math.log(0.05),math.log(12))); bb=math.exp(random.uniform(math.log(0.05),math.log(12))) if d==4 else 0.0
    a=Plane(ba); b=Plane(bb)
    n=[random.randint(1,9) for _ in range(4)]
    if d==3: n[3]=1
    dirs=(0,1,2,3) if d==4 else (0,1,2)
    le=eps(n,a,b,dirs)
    if le>math.log(0.01): continue
    lq=le+math.log(50)
    for _ in range(4):
        k=random.randint(1,3); m=random.randint(1,3); P=k+m
        A=2**P*n[0]*n[1]; sA=-lq*2**(P-1)
        M=[2**P*n[2],2**P*n[3] if d==4 else 1]
        f=[random.choice((2,2,3,random.randint(4,40)))+random.random()*0 for _ in range(2)]
        Mp=[random.randint(2*M[0],f[0]*M[0]+M[0]//2),random.randint(2*M[1],f[1]*M[1]+M[1]//2) if d==4 else 1]
        lg=math.log(Mp[0]*Mp[1])+a.loggtw(A)
        vol=math.log(Mp[0]/M[0])+(math.log(Mp[1]/M[1]) if d==4 else 0)
        r=lg-(math.log(0.023)-sA+vol)
        wCi=max(wCi,r); cnt+=1; bad+=r>1e-9
        # control: exponent doubled must fail sometimes
        wrong+= lg>(math.log(0.023)-2*sA+vol)
        # (Ch) in direction 2 from side M0 to Mp0, other transverse side Mp1
        lg2=math.log(2*M[0]*Mp[1])+a.loggtw(A)
        ns=[2**k*n[0],2**m*n[1],M[0],Mp[1]]
        # log(1+S_2) = log Z(n) - M log lambda_0(T_2); lambda_0 = exp(n0 n1 * 0 + n3 * l_a(n0n1)) as r_0 = 1 for the b-plane
        # so log(1+S_2) = n0 n1 l_b(n2 n3)
        lS=math.log(ns[0]*ns[1])+b.l1p(ns[2]*ns[3])
        r=lg-(math.log(Mp[0]/M[0]-1)+ladd(lg2,lS)) if Mp[0]>M[0] else -1
        wCh=max(wCh,r); bad+=r>1e-9
        # C.4 at the same section
        lo=a.logodd(A)+math.log(2**(P+1)*n[2]*(2**(P+1)*n[3] if d==4 else 1))   # upper bound for o by g/2
        wC4=max(wC4,lo-(math.log(0.01)-sA))
print("boxes that pass:",cnt//4,"of",tried,"cases (Ci):",cnt,"largest ratio (Ci): %.4f"%math.exp(wCi),"(Ch): %.4f"%math.exp(wCh),"C.4: %.4f"%math.exp(wC4),"violations:",bad,"control (exponent doubled) violated:",wrong)
