import sys, math, random
sys.path.insert(0,'~/ym4d-runs/field-2652/referee-work')
from lat import *
random.seed(2)
q=[ex([math.pi*(i==j) for j in range(3)]) for i in range(3)]
def GL(L,anti=(0,1,1)):
    c=[[2-2*math.cos(2*math.pi*(n+0.5*a)/L) for n in range(L)] for a in anti]
    return sum(1/(x+y+z) for x in c[0] for y in c[1] for z in c[2])/L**3
def S2(L):  # L^-2 sum over half-integer k,k' of 1/(2(1-cos k)+2(1-cos k'))
    c=[2-2*math.cos(2*math.pi*(n+0.5)/L) for n in range(L)]
    return sum(1/(x+y) for x in c for y in c)/L**2
print("plaquettes of T:",[round(qm(qm(q[i],q[j]),qm(qi(q[i]),qi(q[j])))[0],12) for i in range(3) for j in range(i+1,3)])
L=3; S,links,pl=torus(L,3); U=[q[i] for (_,_,i) in links]; g=Geo(U,links,len(S)).finish()
trNi=sum(g.Ni[i][i] for i in range(81)); print("L=3: tr N^-1 = %.6f , 3 L^3 G_L = %.6f"%(trNi,3*27*GL(3)))
# exact trace of Q over the horizontal space: tr(P_H Q P_H) = sum_i <P_H e_i, Q P_H e_i>
n=3*len(links); t=0; dimH=0; full=0
for l in range(3):              # by translation invariance the site 0 links suffice (all 3 directions, all colours)
    for a in range(3):
        e=[0.0]*n; e[3*l+a]=1; h=g.PH(e); t+=g.Q(h); dimH+=dot(h,h); full+=2*sum(dot(m,m) for m in (g.M(e,s) for s in g.r))
t*=27; dimH*=27; full*=27
print("dim horizontal = %.6f (6L^3=%d); tr_H Q_T = %.4f ; text bound (36G_L-3)L^3 = %.4f ; 2 tr over all x = %.4f"%(dimH,6*27,t,(36*GL(3)-3)*27,full))
print("average of 1/2+Q over horizontal directions at T: exact %.4f, text bound 6G_L = %.4f"%(.5+t/dimH,6*GL(3)))
print("G_L:",{L:round(GL(L),4) for L in (3,5,7,9,11,13,21,41,81)})
G0=0.2527310098586630
bad=[]
for L in range(3,402,2):
    if L<=101:
        lhs=GL(L); mid=G0+S2(L)/L
        if lhs>mid+1e-12: bad.append(("G_L<=G0+S2/L",L))
    s=S2(L); up=0.735+0.5*math.log((L+1)/2); mine=math.pi/8*(2*math.tanh(math.pi/2)+math.log((L+1)/2))
    if s>mine+1e-12: bad.append(("S2<=my bound",L))
    if mine>up: bad.append(("mine<=text",L))
print("violations of the chain G_L <= G(0)+S2/L, S2 <= (pi/8)(2 tanh(pi/2)+log((L+1)/2)) <= 0.735+1/2 log((L+1)/2):",bad)
print("bound 0.2528+(0.735+.5log((L+1)/2))/L at L=9,11,13:",[round(.2528+(.735+.5*math.log((L+1)/2))/L,4) for L in (9,11,13)])
print("6*0.41 = 2.46 ; 8/1.8^2 = %.4f ; threshold g0^2 from G_L<0.41: %.4f ; second bound at g0^2=1.8: 12/1.8-16/3.24 = %.3f"%(8/3.24,math.sqrt(8/2.46),12/1.8-16/3.24))
# where is the second bound better, and sign analysis
for g2 in (0.5,1.0,1.3333,1.5,1.8): print("  g0^2=%.3f  -8/g^4=%.3f   12/g^2-16/g^4=%.3f"%(g2,-8/g2**2,12/g2-16/g2**2))
# symmetry step (iii): conj by q_k and sign flip on directions != k
for k in range(3):
    R=rotm(q[k]); print("Ad(q_%d) = diag"%(k+1),[round(R[i][i],6) for i in range(3)]," fixes T:",all(max(abs(a-(1 if i==k else -1)*b) for a,b in zip(qm(qm(q[k],q[i]),qi(q[k])),q[i]))<1e-12 for i in range(3)))
# stabiliser dimension for even L (why odd is needed): smallest eigenvalue of N at T, L=2
S2_,l2,_=torus(2,3); g2=Geo([q[i] for (_,_,i) in l2],l2,len(S2_)); 
N=g2.N; n2=len(N); x=power(lambda v:[12.5*a-dot(r,v) for a,r in zip(v,N)],lambda v:v,n2,400); print("L=2: smallest eigenvalue of N at T = %.6f  (T is NOT a regular point for even L)"%(12.5-x))
g3=min(1/ (1/1) for _ in [0]); x=power(lambda v:[12.5*a-dot(r,v) for a,r in zip(v,g.N)],lambda v:v,81,400); print("L=3: smallest eigenvalue of N at T = %.6f , predicted 2*(2-2cos(pi/3)) = %.6f"%(12.5-x,2*(2-2*math.cos(math.pi/3))))
