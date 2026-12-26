P=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def sqn(v): return sum(x*x for x in v)
def refl(v): n=sqn(v); return [[(n if i==j else 0)-2*v[i]*v[j] for j in range(4)] for i in range(4)]
def w2(A): return [[A[p[0]][q[0]]*A[p[1]][q[1]]-A[p[0]][q[1]]*A[p[1]][q[0]] for q in P] for p in P]
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(6)) for j in range(6)] for i in range(6)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def cyc(p,q,r,s):
    M=mm(mm(mm(w2(refl(sub(p,q))),w2(refl(sub(q,r)))),w2(refl(sub(r,s)))),w2(refl(sub(s,p))))
    return sum(M[i][i] for i in range(6))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def qf(p,q,r,s):
    a,b,c,d=sub(p,q),sub(q,r),sub(r,s),sub(s,p); n=sqn(a)*sqn(b)*sqn(c)*sqn(d)
    u=dot(a,b)*dot(c,d)-dot(a,c)*dot(b,d)+dot(a,d)*dot(b,c); return 2*n*(4*u*u-n)
A,B,C,D=[1,1,1,0],[1,-1,-1,0],[-1,1,-1,0],[-1,-1,1,0]
print(cyc(A,B,C,D),cyc(A,B,D,C),cyc(A,C,B,D))
print(cyc([0,0,0,0],[1,0,0,0],[2,0,0,0],[4,0,0,0]), 6*64**2)
for t in [([0,0,0,0],[1,0,0,0],[0,2,0,0],[1,1,3,0]),([2,-1,0,0],[0,3,1,0],[-2,1,4,0],[1,1,-3,0]),([0,0,0,0],[3,0,1,0],[1,2,0,0],[2,2,2,0])]:
    print(cyc(*t), qf(*t))
