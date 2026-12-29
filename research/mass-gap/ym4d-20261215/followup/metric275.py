"""CM275. Rational Gram checks and a finite testing family. Python 3."""
from fractions import Fraction as F
from math import log, exp

for k in (2,3,7,12):
    # Rational off-diagonal and rational beta here test the two algebraic
    # inputs independently. The linked choice is tested below.
    eps=F(1,k**4)
    beta=k**2
    r=(1-eps)/(1+(k-1)*eps)
    a=r**7
    f2=(1+(k-1)*a)/k
    gram=[[((i==j)*a+(1-a)/k)/f2 for j in range(k)] for i in range(k)]
    alpha=sum(map(sum,gram))/k**2
    assert alpha==1/(1+(k-1)*a)
    assert all(row[i]==1 and sum(row)==k*alpha for i,row in enumerate(gram))
    # Centered columns of the derivative on the full standard basis.
    cost=beta*sum(gram[i][i]-alpha for i in range(k))/(k**2*alpha)
    assert cost*k/(k+beta)==(k-1)*a*beta/(k+beta)
    assert cost*k/(k+beta) <= (1-alpha)/alpha
for k in (16,32,64):
    beta=k*k
    eps=exp(-beta)
    a=((1-eps)/(1+(k-1)*eps))**7
    energy=(k-1)*a*beta/(k+beta)
    loss=log(1+(k-1)*a)
    alpha=exp(-loss)
    theta=alpha*loss/(1-alpha)
    assert theta*energy<=loss<energy and alpha<theta<1
# Conditional tilts on two orthogonal posterior labels.
for p in (F(1,10), F(1,2), F(4,5)):
    alpha=p**2+(1-p)**2
    # Average chi-square plus one under the squared-mean law.
    assert (p**2/p+(1-p)**2/(1-p))/alpha==1/alpha
    if p!=F(1,2):
        assert p/p+(1-p)/(1-p)!=1/alpha  # replacing the opposite law fails
print("CM275 Gram derivative, entropy price and conditioning controls passed")
