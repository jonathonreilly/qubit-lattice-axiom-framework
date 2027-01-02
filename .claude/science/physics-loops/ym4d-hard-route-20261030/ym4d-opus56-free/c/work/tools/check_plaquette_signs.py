# usage: python3 -I tools/check_plaquette_signs.py
# Links q = z + w j (z, w complex). Re(q1 q2 q3^* q4^*) as a sum of eight products of four complex numbers with signs,
# a proof by integer linear algebra that no shift of the phases makes all signs positive,
# and the sign of the interaction of the moduli of two different links at second order in beta_T.
import random, math, cmath
random.seed(5)
def qmul(a,b):   # (z1 + w1 j)(z2 + w2 j) = (z1 z2 - w1 conj(w2)) + (z1 w2 + w1 conj(z2)) j
    return (a[0]*b[0]-a[1]*b[1].conjugate(), a[0]*b[1]+a[1]*b[0].conjugate())
def qconj(a): return (a[0].conjugate(), -a[1])
def rq():
    v=[random.gauss(0,1) for _ in range(4)]; n=math.sqrt(sum(x*x for x in v))
    return (complex(v[0],v[1])/n, complex(v[2],v[3])/n)
# term = (sign, [(kind, power) for links 1..4]); kind 'z' or 'w', power +1 (number) or -1 (complex conjugate)
TERMS=[(+1,[('z',1),('z',1),('z',-1),('z',-1)]),
       (-1,[('z',1),('z',1),('w',1),('w',-1)]),
       (-1,[('w',1),('w',-1),('z',-1),('z',-1)]),
       (+1,[('w',1),('w',-1),('w',1),('w',-1)]),
       (+1,[('z',1),('w',1),('w',-1),('z',-1)]),
       (+1,[('z',1),('w',1),('z',1),('w',-1)]),
       (+1,[('w',1),('z',-1),('w',-1),('z',-1)]),
       (+1,[('w',1),('z',-1),('z',1),('w',-1)])]
mx=0
for _ in range(20000):
    q=[rq() for _ in range(4)]
    lhs=qmul(qmul(q[0],q[1]),qmul(qconj(q[2]),qconj(q[3])))[0].real
    rhs=0
    for s,t in TERMS:
        p=complex(1,0)
        for l,(k,e) in enumerate(t):
            c=q[l][0] if k=='z' else q[l][1]
            p*= c if e==1 else c.conjugate()
        rhs+=s*p.real
    mx=max(mx,abs(lhs-rhs))
print("identity with eight terms: largest error %.1e"%mx)
# each term is sign * cos(m . phase), m an integer vector in the eight phases; m and -m give the same cosine.
def vec(t):
    v=[0]*8
    for l,(k,e) in enumerate(t): v[2*l+(0 if k=='z' else 1)]+=e
    return v
V=[vec(t) for s,t in TERMS]
# a relation sum_k n_k m_k = 0 with integers n_k obstructs positivity if prod sign_k^{n_k} = -1
import itertools
found=None
for n in itertools.product((-1,0,1),repeat=8):
    if not any(n): continue
    if all(sum(n[k]*V[k][i] for k in range(8))==0 for i in range(8)):
        sg=1
        for k in range(8):
            if n[k]%2 and TERMS[k][0]<0: sg=-sg
        if sg==-1 and (found is None or sum(map(abs,n))<sum(map(abs,found))): found=n
print("relation between the phases with product of signs -1 (terms with nonzero coefficient):",
      [(k+1,found[k]) for k in range(8) if found[k]])
# second order in beta_T: the moduli enter through m_l^z (decreasing in alpha) or m_l^w (increasing); for links 1 and 2:
same=sum(1 for s,t in TERMS if t[0][0]==t[1][0]); diff=8-same
print("links 1,2: terms of equal kind %d (attraction of the moduli), of different kind %d (repulsion)"%(same,diff))
for a,b in itertools.combinations(range(4),2):
    sa=sum(1 for s,t in TERMS if t[a][0]==t[b][0]); print("  links %d,%d: %d / %d"%(a+1,b+1,sa,8-sa))
# average of w^2 over the phases at fixed moduli: (1/2) sum over the eight terms of the product of the squared moduli
#   = (1/2)[ (c1c2+s1s2) A + (c1s2+s1c2) B ],  A = c3c4+s3s4, B = c3s4+s3c4  (c = |z|^2, s = |w|^2);
# mixed second derivative in the angles alpha_1, alpha_2 (|z| = cos alpha): sin(2a1) sin(2a2) cos(2a3) cos(2a4). It changes sign.
mxd=0
for _ in range(12):
    al=[random.uniform(0.1,1.45) for _ in range(4)]
    c=[math.cos(x)**2 for x in al]; s=[math.sin(x)**2 for x in al]
    f=0.5*sum(math.prod(c[l] if t[l][0]=='z' else s[l] for l in range(4)) for sg,t in TERMS)
    n=60000; acc=0
    for _ in range(n):
        q=[(math.sqrt(c[l])*cmath.exp(1j*random.uniform(0,2*math.pi)), math.sqrt(s[l])*cmath.exp(1j*random.uniform(0,2*math.pi))) for l in range(4)]
        acc+=qmul(qmul(q[0],q[1]),qmul(qconj(q[2]),qconj(q[3])))[0].real**2
    mxd=max(mxd,abs(acc/n-f)/f)
print("average of w^2 over the phases: largest relative deviation of Monte Carlo from the formula %.3f (statistical error about 0.005)"%mxd)
def F(a):
    c=[math.cos(x)**2 for x in a]; s=[math.sin(x)**2 for x in a]
    return 0.5*sum(math.prod(c[l] if t[l][0]=='z' else s[l] for l in range(4)) for sg,t in TERMS)
h=1e-4; me=0
for _ in range(2000):
    a=[random.uniform(0,math.pi/2) for _ in range(4)]
    d=(F([a[0]+h,a[1]+h,a[2],a[3]])-F([a[0]+h,a[1]-h,a[2],a[3]])-F([a[0]-h,a[1]+h,a[2],a[3]])+F([a[0]-h,a[1]-h,a[2],a[3]]))/(4*h*h)
    me=max(me,abs(d-math.sin(2*a[0])*math.sin(2*a[1])*math.cos(2*a[2])*math.cos(2*a[3])))
print("mixed derivative against sin 2a1 sin 2a2 cos 2a3 cos 2a4: largest error %.1e"%me)
