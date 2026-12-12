# Neon's two-colour selection (rows 2105/2116) as an omega cochain on Z^4, and
# a check of the two-sided condition; plus a wall search on (L,2,2,2)/(L,4,4,4).
import itertools, sys
sys.path.insert(0,'.')
J={0:0,1:2,2:3,3:1}
def colour(i,z):
    c=i
    for j in range(4):
        if z[j]%2: c^=J[i^j]
    return c
lam=lambda i: 1 if i in (1,2) else 0
def omega(i,z,pair=(0,1)):
    c=colour(i,z)
    if c not in pair: return 0
    upper = 1 if c==max(pair) else 0
    sigma = lam(i)^upper
    par = sum(z)%2              # parity of the lower endpoint z
    # X is the even endpoint if sigma==0, the odd endpoint otherwise
    Xlower = (par==0) if sigma==0 else (par==1)
    return 1 if Xlower else -1
def check(L, om):
    bad=0
    for z in itertools.product(*[range(l) for l in L]):
        for i in range(4):
            for j in range(i+1,4):
                zi=list(z); zi[i]=(zi[i]+1)%L[i]; zj=list(z); zj[j]=(zj[j]+1)%L[j]
                v=[om(i,z),om(j,tuple(zi)),-om(i,tuple(zj)),-om(j,z)]
                nz=[x for x in v if x]
                if not(len(nz)==2 and sum(nz)==0): bad+=1
    return bad
if __name__=='__main__':
    for pair in ((0,1),(2,3)):
        print('Neon pair',pair,'bad plaquettes on 2^4:',check((2,2,2,2),lambda i,z:omega(i,z,pair)),
              'on 6^4:',check((6,6,6,6),lambda i,z:omega(i,z,pair)))
