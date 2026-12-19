from fractions import Fraction as Fr
import itertools, math
# Gauss-constraint mode: scalar lattice curl on 4D torus side 4, pi-flux signs irrelevant for lower-block curl
L=4; D=4
a=[1,-1,0,0]
sites=list(itertools.product(range(L),repeat=D))
def v(x,i): return (-1)**sum(x)*a[i]
def sh(x,i): y=list(x); y[i]=(y[i]+1)%L; return tuple(y)
num=0; den=0
for x in sites:
    for i in range(D): den+=v(x,i)**2
    for i in range(D):
        for j in range(i+1,D):
            c=v(x,i)+v(sh(x,i),j)-v(sh(x,j),i)-v(x,j); num+=c*c
print('curl^2/energy =',Fr(num,den))
# d^*d v = 16 v pointwise?
def dstar_d(x,i):
    s=0
    for j in range(D):
        if j==i: continue
        # plaquette (x;i,j) contains link (x,i) with sign +1 if i<j orientation; use F_ij=d_i v_j - d_j v_i
        def F(y,p,q): return v(y,p)+v(sh(y,p),q)-v(sh(y,q),p)-v(y,q)
        # link (x,i) appears in F(x,i,j) with +1 and in F(x-e_j,i,j) with -1
        y=list(x); y[j]=(y[j]-1)%L; y=tuple(y)
        s+=F(x,i,j)-F(y,i,j)
    return s
print('d*dv/v all 16:', all(dstar_d(x,i)==16*v(x,i) for x in sites for i in range(D)))
# pi-flux lower signs
z=lambda x,i: (-1)**sum(x[:i])
print('pi flux each plaquette -1:', all(z(x,i)*z(sh(x,i),j)*z(sh(x,j),i)*z(x,j)==-1 for x in sites for i in range(D) for j in range(i+1,D)))
# Lemma 6 numbers
eps=Fr(1,128); s=1024
for lam in (1,2):
    neg=(Fr(24,lam)-1)*(1+16*eps)-8*eps*(s-1)*Fr(3,4)
    pos=-1-Fr(24,lam)+eps*96
    print('L6 lam',lam,'neg',float(neg),'pos',float(pos))
# Lemma 8 numbers
eps8=Fr(1,2**22); s8=2**36
print('L8', 192*(200+1450)<2**19, eps8*2**19, eps8*(s8-4)>6144, float(-Fr(3,4)+Fr(1,8)))
# Lemma 7
print('6144 = (32 sqrt6)^2:', 32**2*6)
# Lemma 13 counts
print('L13 4+768<2^10', 4+768<2**10, '2*36+145*6', 2*36+145*6, (2*36+145*6)*2**10<2**20)
