# Pin(2): Gaussian vacuum energies E_c(M4) = sum_k omega(k) of the three classes; difference of the two lowest compared with omega_min
import math
def om(k1,k2,k4): return 2*math.asinh(math.sqrt(math.sin(k1/2)**2+math.sin(k2/2)**2+math.sin(k4/2)**2))
def E(n1,n2,M4,e1,e2):
    return sum(om(math.pi*(2*a+e1)/n1,math.pi*(2*b+e2)/n2,2*math.pi*c/M4) for a in range(n1) for b in range(n2) for c in range(M4))
for n1,n2 in ((1,2),(2,4),(4,8),(8,16),(16,32),(8,9),(16,17),(32,33)):
    row=[]
    for M4 in (1,2,4*n1):
        if n1*n2*M4>70000: continue
        v=sorted(E(n1,n2,M4,*e) for e in ((0,1),(1,0),(1,1)))
        row.append('M4=%d: gap between classes * n1 = %.4f'%(M4,(v[1]-v[0])*n1))
    print((n1,n2),'; '.join(row))
