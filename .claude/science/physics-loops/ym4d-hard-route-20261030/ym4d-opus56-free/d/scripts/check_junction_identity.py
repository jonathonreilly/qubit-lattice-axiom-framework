# Direct test of the identity behind Lemma B.10: S - sum H_i = sum over cuts of (1/2)[mix + mix + mix], for loops closed with a flip.
import random
random.seed(5)
worst=0.0
for trial in range(400):
    m=random.choice([2,3]); n=2*m; k=random.choice([2,3]); hh=random.choice([2,3])     # hh steps from a cut to a midpoint; arcs of 2hh steps
    sg=[(i+m)%n for i in range(n)]
    oc={};om={};mid={}
    def sym(tab,q,y,p):
        # value symmetric in (q,p) and invariant under the flip
        a=(q,y,p);b=(p,y,q);c=(sg[q],sg[y],sg[p]);d=(sg[p],sg[y],sg[q]); key=min(a,b,c,d)
        if key not in tab: tab[key]=random.uniform(-1,1)
        return tab[key]
    L=2*hh
    pos=[{} for _ in range(L)]                        # rule at the position j inside an arc; position j and L-j agree up to reversal
    def o(j,q,y,p):
        j%=L; r=min(j,L-j)
        if r==0 or r==hh: return sym(pos[r],q,y,p)
        # not symmetric in (q,p) by itself, but o at L-j is the reversed function
        a=(q,y,p) if j==r else (p,y,q); c=(sg[a[0]],sg[a[1]],sg[a[2]]); key=min(a,c)
        if key not in pos[r]: pos[r][key]=random.uniform(-1,1)
        return pos[r][key]
    st=[random.randrange(n) for _ in range(2*k)]; st.append(sg[st[0]])
    def arc(x,y): return [x]+[random.randrange(n) for _ in range(L-1)]+[y]
    A=[arc(st[i],st[i+1]) for i in range(2*k)]; B=[arc(st[i],st[i+1]) for i in range(2*k)]; C=[arc(st[i],st[i+1]) for i in range(2*k)]
    inn=lambda a: sum(o(j,a[j-1],a[j],a[j+1]) for j in range(1,L))
    J=lambda x,p,q: o(0,q,x,p)
    def S2(a,b):   # loop a then b reversed
        return inn(a)+inn(b)+J(a[0],a[1],b[1])+J(a[L],a[L-1],b[L-1])
    tot=0.0; path=[]
    for i in range(2*k): path+=A[i][:-1]
    ell=len(path)
    ext=lambda j: path[j] if 0<=j<ell else (sg[path[j-ell]] if j>=ell else sg[path[j+ell]])
    for j in range(ell): tot+=o(j,ext(j-1),ext(j),ext(j+1))
    H=sum(0.5*(S2(A[i],B[i])+S2(A[i],C[i])-S2(B[i],C[i])) for i in range(2*k))
    rhs=0.0
    for i in range(2*k):
        x=st[i]; f=(lambda z:z) if i>0 else (lambda z:sg[z])
        p,p1,p2=A[i][1],B[i][1],C[i][1]; q,q1,q2=[f(Y[i-1][L-1]) for Y in (A,B,C)]
        mix=lambda a,b,c,d: J(x,a,c)-J(x,a,d)-J(x,b,c)+J(x,b,d)
        rhs+=0.5*(mix(p,q2,q,p1)+mix(p,q1,q,p2)+mix(p1,q1,p2,q2))
    worst=max(worst,abs(tot-H-rhs))
print("largest error of the junction identity over 400 random loops: %.2e"%worst)
