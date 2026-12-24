# |<exp(i n.a)>_{J,theta}| <= <cos(n.a)>_{J,0}, and the right side is non-decreasing in every J_m; three angles, grid integration
import math, cmath, random
rng=random.Random(5); G=12; ang=[2*math.pi*k/G for k in range(G)]
pts=[(x,y,z) for x in range(G) for y in range(G) for z in range(G)]
# the grid sum is the same model with the group Z_12 in place of U(1); the inequality holds there too (12 even is not needed for charges up to 2 with these J)
def ev(ms,J,th,n):
    Z=0.0; S=0j
    for p in pts:
        e=sum(j*math.cos(2*math.pi*(m[0]*p[0]+m[1]*p[1]+m[2]*p[2])/G-t) for j,m,t in zip(J,ms,th))
        w=math.exp(e); Z+=w; S+=w*cmath.exp(2j*math.pi*(n[0]*p[0]+n[1]*p[1]+n[2]*p[2])/G)
    return S/Z
viol=mono=0; worst=0.0; signchange=0
for t in range(400):
    k=rng.randint(2,5); ms=[tuple(rng.randint(-1,1) for _ in range(3)) for _ in range(k)]
    J=[rng.uniform(0,2.0) for _ in range(k)]; th=[rng.choice([0,math.pi,rng.uniform(0,6.28)]) for _ in range(k)]
    n=tuple(rng.randint(-1,1) for _ in range(3))
    a=abs(ev(ms,J,th,n)); b=ev(ms,J,[0]*k,n).real
    if a>b+1e-9: viol+=1
    if b>1e-9: worst=max(worst,a/b)
    i=rng.randrange(k); J2=list(J); J2[i]+=0.5
    if ev(ms,J2,[0]*k,n).real<b-1e-9: mono+=1
print("systems 400, violations of the bound",viol,", of monotonicity",mono,", largest ratio %.6f"%worst)
# control: a negative J (theta = pi moved into J) is a case of the theorem; monotonicity must fail when the reference has a phase
bad=0
for t in range(100):
    k=3; ms=[(1,-1,0),(0,1,-1),(1,0,-1)]; J=[rng.uniform(0.5,2) for _ in range(3)]; th=[0,0,math.pi]; n=(1,-1,0)
    b=ev(ms,J,th,n).real; J2=list(J); J2[2]+=0.5
    if ev(ms,J2,th,n).real<b-1e-9: bad+=1
print("control with a frustrated reference: monotonicity fails in",bad,"of 100")
