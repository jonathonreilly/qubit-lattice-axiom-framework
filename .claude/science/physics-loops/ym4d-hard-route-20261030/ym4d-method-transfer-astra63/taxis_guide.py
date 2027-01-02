from math import *
b=1.40747;h=1.09307
for Y in [1,1.5,2,2.5,3,3.5,4,4.5,5.2]:
    sums=[]
    for i in [1,2]:
        P=(b**i+1)/2/h**(2*i)
        a=(b**i-1)/(b**i+1)
        d=(Y**(i/27)-1)*((1+a)/2)**3
        z=((a**3+d)/(1+d))**(1/3)
        C=1.008**i*P**81*(1+d)**27
        M=C*(1+.188*(z/.415)**6)
        sums.extend([round(s,5) for s in (z,C**(1/i),M**(1/i))])
    print(Y,sums)
# Emax by slices
A=[0,0,1,3]
for m in range(2):
    n=len(A)
    A=[max(A[i]+A[j]+A[k]+j+2*k for i in range(n) for j in range(i+1) for k in range(j+1) if i+j+k==d) for d in range(3*n-2)]
print('Emax',A)
# det^-2
def series(t,m):
    from itertools import product
    a=[2,-1,-1];ev=[sum(y*(-1 if x<t else 1) for x,y in enumerate(row)) for row in product(a,repeat=3)]
    p=[2]*len(ev);v=ev[:];z=[1];L=[0]
    for i in range(1,m+1):
        L.append(2*(sum(v)+54*(1+(-1)**i)))
        p,v=v,[u*w-5*x for u,w,x in zip(ev,v,p)]
        z.append(sum(L[j]*z[i-j] for j in range(1,i+1))//i)
    return z
poly=[sum(comb(3,j)*u for j,u in enumerate(x))//8 for x in zip(*[series(t,50) for t in range(4)])]
print('closed',poly[:23])
def tail(k,v,details=False):
    # v #vertices of c, A max allowed
    y=(1.217 if v==k else 1.263 if v==k-1 else 1.307)*.04261
    r=y/.04261
    # P1 Emax(v)-k; P2 endpoint-degrees 4*4*v etc
    t=A[v]-k
    b=6*v-2*k
    # P2 sum via inner to endpoints v ≤4 and outer ≤6
    p2=(3*t+5*(b-2*t)/2)
    p3=(t*y+p2*y**2)+b*4/2*5*y**3/(1-5*y)
    # v factors
    prices=2*((27-v)*.00011+(2*v-k)*.0018+(k-v)*.007 if 2*v>=k else 0)
    prices=2*((27-v)*.00011+v*.0018+.008*(k-v))
    val=(4/3)**(k-v)*exp(2*(.023+p3*r)+prices)
    return val
u=.04261
sumv=0
for k in range(10,42,2):
    vals=[(tail(k,v),v) for v in range(min(28,k+1)) if A[v]>=k]
    p,v=max(vals)
    s=p*poly[k]*u**k;sumv+=s if k>10 else 0
    print(k,'poly size',round(sqrt(poly[k]*u**k)*10.5,8),'v',v,'pay',round(p,2),round(10.5*sqrt(s),8),round(10.5*sqrt(sumv),7))
