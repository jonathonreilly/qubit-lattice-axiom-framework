# Brute force check of "More twists" and of the lift h~ in Step 3 of Proposition 7.5, for all g=(a,b), k=0, all four vacua.
import itertools
def mul(p,q): 
    a,b,c,d=p;e,f,g,h=q
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
def inv(p): return (p[0],-p[1],-p[2],-p[3])
def sm(s,p): return tuple(s*x for x in p)
ONE,I,J,K=(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)
W={(0,0):ONE,(1,0):J,(0,1):I,(1,1):K}
def field(l,g,hs):
    a,b=g; w=W[g]
    def eps(x,y,j): return y[j]//l[j]-x[j]//l[j]
    def V(x,mu):   # value on the lifted link (x, x+mu) from the periodicity rules of the text
        x=list(x); s=1
        # bring x into the box with the rules U(e+l3 e3) = (-1)^{a eps1+b eps2+k eps4} U(e), U(e+l1 e1) = (-1)^{eps2} U(e), periods l2, l4
        y=list(x); y[mu]+=1
        e1,e2=eps(x,y,0),eps(x,y,1)
        q3=x[2]//l[2]; s*=(-1)**(q3*(a*e1+b*e2))
        q1=x[0]//l[0]; s*=(-1)**(q1*e2)
        z=[x[j]%l[j] for j in range(4)]
        if z[mu]==l[mu]-1: v=[I,J,sm(hs[0],w),sm(hs[1],ONE)][mu]
        else: v=ONE
        return sm(s,v)
    return V
bad=0;cnt=0
for l in ((2,2,2,2),(2,3,2,3),(3,2,3,2)):
  for g in itertools.product((0,1),repeat=2):
    for hs in itertools.product((1,-1),repeat=2):
        V=field(l,g,hs)
        rng=[range(-l[j],2*l[j]) for j in range(4)]
        # order in which the two rules are applied must not matter: compare the two orders
        for x in itertools.product(*rng):
            for mu in range(4):
                for nu in range(mu+1,4):
                    xm=list(x);xm[mu]+=1;xn=list(x);xn[nu]+=1
                    p=mul(mul(V(x,mu),V(tuple(xm),nu)),mul(inv(V(tuple(xn),mu)),inv(V(x,nu))))
                    cnt+=1; bad+=(p!=ONE)
        # h~ along coordinate paths from 0: V(e) = h(x) h(y)^{-1}  => h(y) = V(e)^{-1} h(x)
        def h(x):
            c=ONE;y=[0,0,0,0]
            for mu in range(4):
                st=1 if x[mu]>0 else -1
                while y[mu]!=x[mu]:
                    if st>0: c=mul(inv(V(tuple(y),mu)),c); y[mu]+=1
                    else: y[mu]-=1; c=mul(V(tuple(y),mu),c)
            return c
        for x in itertools.product(*[range(0,l[j]) for j in range(4)]):
            for mu in range(4):
                x2=list(x);x2[mu]+=2*l[mu];x4=list(x);x4[mu]+=4*l[mu]
                r=mul(inv(h(x)),h(tuple(x2)));bad+=(r not in (ONE,(-1,0,0,0)));bad+=(h(tuple(x4))!=h(x))
                y=list(x);y[mu]+=1;bad+=(mul(h(x),inv(h(tuple(y))))!=V(x,mu)); cnt+=3
print('plaquettes and period relations tested',cnt,'failures',bad)
