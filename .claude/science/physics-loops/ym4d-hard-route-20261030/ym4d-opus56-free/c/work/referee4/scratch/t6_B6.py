# Test 6: (W3) constant b=max(1,d*beta_M) of B.6 ; exchange symmetry of the "beta_T = infinity" model
import math, random
random.seed(2)
def qmul(a,b):
    a0,a1,a2,a3=a;b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0)
def inv(a): return (a[0],-a[1],-a[2],-a[3])
def rq():
    v=[random.gauss(0,1) for _ in range(4)]; n=math.sqrt(sum(x*x for x in v)); return tuple(x/n for x in v)
def ex(a): # exp(sum a_k J_k)
    r=math.sqrt(sum(x*x for x in a)); 
    if r<1e-14: return (1,a[0]/2,a[1]/2,a[2]/2)
    s=math.sin(r/2)/r; return (math.cos(r/2),s*a[0],s*a[1],s*a[2])
def ru():
    v=[random.gauss(0,1) for _ in range(3)]; n=math.sqrt(sum(x*x for x in v)); return tuple(x/n for x in v)
d=2
best=[0]*5
def L(A,Vs):  # beta_M=1
    e=ex(A); return sum(qmul(e,v)[0]-v[0] for v in Vs)
h={1:1e-4,2:1e-3,3:1e-2,4:2e-2}
for trial in range(4000):
    # adversarial: all V_l equal or random ; random base point A of size up to 4pi
    if trial%2: v=rq(); Vs=[v]*(2*d)
    else: Vs=[rq() for _ in range(2*d)]
    r=random.uniform(0,4*math.pi); u=ru(); A=tuple(r*x for x in u)
    B=ru()
    for k in (1,2,3,4):
        hh=h[k]
        co={1:[(-1,-.5),(1,.5)],2:[(-1,1),(0,-2),(1,1)],3:[(-2,-.5),(-1,1),(1,-1),(2,.5)],4:[(-2,1),(-1,-4),(0,6),(1,-4),(2,1)]}[k]
        val=sum(c*L(tuple(a+m*hh*b for a,b in zip(A,B)),Vs) for m,c in co)/hh**k
        best[k]=max(best[k],abs(val))
print("sup |D^k L|/beta_M sampled, k=1..4:",["%.3f"%x for x in best[1:]]," claimed bound d =",d)
# exchange symmetry
worst=0; raw=0
for _ in range(2000):
    a,b,c,dd=rq(),rq(),rq(),rq()   # phi(x+m,y), phi(x+m,y+i), phi(x,y+i), phi(x,y)
    W=lambda a,b,c,dd: qmul(qmul(a,inv(b)),qmul(c,inv(dd)))[0]
    t1=W(a,b,c,dd)
    t2=W(c,b,a,dd)                       # exchange planes, same phi
    t3=W(inv(c),inv(b),inv(a),inv(dd))   # exchange planes and phi -> phi^{-1}
    raw=max(raw,abs(t1-t2)); worst=max(worst,abs(t1-t3))
print("exchange of planes with phi fixed: max|diff| = %.3f ; with phi -> phi^-1: %.2e"%(raw,worst))
