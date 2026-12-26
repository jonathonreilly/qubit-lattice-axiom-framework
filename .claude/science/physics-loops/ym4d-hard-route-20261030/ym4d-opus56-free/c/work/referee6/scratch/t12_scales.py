# Prop. B.3 (iv): sum_q a_q^2 (1+log j_q) / lambda for very large s. #squares of side j is 8s/j-48 (checked against t7: 16,80,208,464,...)
import math
def lam_q(j):
    suf=0.0; tail=[0.0]*(j+2)
    for r in range(j,0,-1): tail[r]=tail[r+1]+r**-3.0
    return j*sum(math.sin(2*math.pi*p/(16*j))*((2*p+1)*p**-3.0+2*tail[p+1]) for p in range(1,j+1))
L={}
for e in range(3,20): L[2**e]=lam_q(2**e)
print('lambda_q / log j:',['%.3f'%(L[j]/math.log(j)) for j in sorted(L)],' (claim: >= 1/2)')
for e in (6,7,8,9,10,12,14,16,18,20,22):
    s=2**e; lam=math.log(s); tot=0
    for j in L:
        if j<=s//8: tot+=(8*s/j-48)*(lam*j/(L[j]*s))**2*(1+math.log(j))
    print('s=2^%d  sum_q a_q^2(1+log j)/lambda = %.4f'%(e,tot/lam))
