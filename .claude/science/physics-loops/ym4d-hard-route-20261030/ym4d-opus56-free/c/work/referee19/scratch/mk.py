import math
# lines 202, 1260: Migdal-Kadanoff drop per doubling, SU(2), d=4, b=2, order "move, then tile": w -> w^4, then c_j -> c_j^4
N=1200
th=[2*math.pi*(i+0.5)/N for i in range(N)]
mu=[math.sin(t/2)**2*2/N for t in th]
J=60
chi=[[math.sin((k+1)*t/2)/math.sin(t/2)/(k+1) for t in th] for k in range(J)]
def coeff(logw):
    m=max(logw); w=[math.exp(x-m)*u for x,u in zip(logw,mu)]
    s=sum(w); return [sum(a*b for a,b in zip(w,ch))/s for ch in chi]
def run(beta,steps):
    lw=[beta*math.cos(t/2) for t in th]; out=[]
    for _ in range(steps):
        c=coeff([4*x for x in lw]); c=[x**4 for x in c]
        f=[sum((k+1)**2*c[k]*chi[k][i] for k in range(J)) for i in range(N)]
        lw=[math.log(max(x,1e-300)) for x in f]
        out.append(1.5/(1-c[1]))
    return out
for beta in (12,16,20):
    o=run(beta,5); print(beta,["%.4f"%(a-b) for a,b in zip(o,o[1:])], "stiffness %.3f"%o[0])
