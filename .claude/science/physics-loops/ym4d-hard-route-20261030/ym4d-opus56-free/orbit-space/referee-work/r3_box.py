import sys, math, random, time
sys.path.insert(0,'~/ym4d-runs/field-2652/referee-work')
from lat import *
random.seed(8)
G0=0.2527310098586630
print("Watson: 4G(0)-1/3 = %.7f ; 1/2+that = %.6f"%(4*G0-1/3,.5+4*G0-1/3))
def run(D,n,name,it=40):
    S,links=box(n,D)
    if name=="flat": U=[[1.0,0,0,0] for _ in links]
    elif name=="Haar": U=[rnd() for _ in links]
    elif name=="twist": U=[ex([2.0*(k==i) for k in range(3)]) for (_,_,i) in links]   # U_i=exp(2 T_i): transports have no common eigenvector
    elif name=="small": U=[ex([0.7*random.gauss(0,1) for _ in range(3)]) for _ in links]
    g=Geo(U,links,len(S)).finish(); t=power(g.Qop,g.PH,3*len(links),it)
    lo_=t+0.05-(power(lambda x:[(t+0.05)*b-a for a,b in zip(g.Qop(x),x)],g.PH,3*len(links),it))
    # max over links of |R_l N^-1 R_l^*| , bounded by trace-free estimate: use largest eigenvalue of the 3x3 block
    b=0
    for l,(v,w,i) in enumerate(links):
        R=g.R[l]; rows=[]
        for k in range(3):
            r=[0.0]*(3*len(S))
            if v>=0:
                for c in range(3): r[3*v+c]+=R[k][c]
            if w>=0: r[3*w+k]+=1
            rows.append(r)
        Nr=[[sum(a*b_ for a,b_ in zip(row,r)) for row in g.Ni] for r in rows]
        B=[[dot(rows[a],Nr[c]) for c in range(3)] for a in range(3)]; x=[1,.7,.4]
        for _ in range(60): y=[dot(r,x) for r in B]; z=math.sqrt(dot(y,y)); x=[t_/z for t_ in y]
        b=max(b,z)
    print("  D=%d box interior %d^%d %-6s  horizontal Q/|x|^2: min ~%.4f max %.4f ; max_l |R_l N^-1 R_l*| = %.4f"%(D,n,D,name,lo_,t,b),flush=True)
for name in ("flat","small","Haar","twist"): run(3,2,name)
for name in ("flat","Haar"): run(3,3,name,30)
print("D=2: growth with the box?")
for n in (3,5,7,9):
    for name in ("flat","Haar","twist"): run(2,n,name,30)
