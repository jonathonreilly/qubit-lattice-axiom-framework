# (W3) for the gauge weight: L(A)=beta * sum_{2 d links} 1/2 tr((e^A-1)V_l), |J_k| = 1 <-> operator norm 1/2.
# numerically: sup |D^k L(A)[B..B]| for unit B (symmetric multilinear forms on a Hilbert space attain their norm on the diagonal, Banach) by finite differences along lines
import math, random
random.seed(1)
def qmul(a,b):
    a0,a1,a2,a3=a;b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0)
def qexp(a):
    n=math.sqrt(sum(t*t for t in a)); 
    if n<1e-14: return (1.0,a[0]/2,a[1]/2,a[2]/2)
    s=math.sin(n/2)/n; return (math.cos(n/2),a[0]*s,a[1]*s,a[2]*s)
def rq():
    v=[random.gauss(0,1) for _ in range(4)]; n=math.sqrt(sum(t*t for t in v)); return tuple(t/n for t in v)
def ru():
    v=[random.gauss(0,1) for _ in range(3)]; n=math.sqrt(sum(t*t for t in v)); return tuple(t/n for t in v)
for dd in (1,2):
    best=[0]*5
    for t in range(30000):
        if t%3==0: V=[rq()]*(2*dd)            # worst case: all links alike
        else: V=[rq() for _ in range(2*dd)]
        A=[random.uniform(-7,7) for _ in range(3)] if t%2 else [0,0,0]; B=ru(); h=.05
        g=lambda x: sum(qmul(qexp([a+x*b for a,b in zip(A,B)]),v)[0] for v in V)
        y=[g(j*h) for j in range(-3,4)]
        d1=(y[4]-y[2])/(2*h); d2=(y[4]-2*y[3]+y[2])/h**2; d3=(y[5]-2*y[4]+2*y[2]-y[1])/(2*h**3); d4=(y[5]-4*y[4]+6*y[3]-4*y[2]+y[1])/h**4
        for k,d in enumerate((d1,d2,d3,d4),1): best[k]=max(best[k],abs(d))
    print('d_perp=%d: sup |D^kL|/beta, k=1..4: %s ; bound 2 d 2^-k: %s ; claimed b/beta = %d'%(dd,['%.3f'%x for x in best[1:]],[2*dd*2.0**-k for k in range(1,5)],dd))
