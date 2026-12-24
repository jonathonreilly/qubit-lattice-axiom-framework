import re,math
P={}
def rd(f):
    for l in open(f):
        m=re.match(r'n=(\d+) beta=([\d.]+) P=([\d.]+) err64=([\d.]+) err16=([\d.]+)',l)
        if m: k=(tuple([int(m[1])]*4),float(m[2]))
        else:
            m=re.match(r'shape=(\d+)x(\d+)x(\d+)x(\d+) beta=([\d.]+) P=([\d.]+) err64=([\d.]+) err16=([\d.]+)',l)
            if not m: continue
            k=(tuple(int(m[i]) for i in range(1,5)),float(m[5])); m=[None,None,None,m[6],m[7],m[8]]
        p,e=float(m[3]),max(float(m[4]),float(m[5])); P.setdefault(k,[]).append((p,e))
for f in ('signmc-first.out','signmc2.out','signshape.out'): rd(f)
def avg(k):
    v=P[k]; w=sum(1/e**2 for p,e in v); return sum(p/e**2 for p,e in v)/w, 1/math.sqrt(w)
print("n  2n  beta   P_n-P_2n     err      sigma   slope 96 n^4 dP")
c=0
for n in (4,6,8):
    for b in sorted({k[1] for k in P if k[0]==(n,)*4}):
        if ((2*n,)*4,b) in P:
            a,ea=avg(((n,)*4,b)); d,ed=avg(((2*n,)*4,b)); e=math.hypot(ea,ed); c+=1
            print(f"{n:2d} {2*n:3d}  {b:.2f}  {a-d:+.6f}  {e:.6f}  {(a-d)/e:6.1f}   {96*n**4*(a-d):7.1f} +- {96*n**4*e:.1f}")
print("points:",c)
print("one direction at a time, 4^4 -> 8^4")
S=[(4,4,4,4),(4,4,4,8),(4,4,8,8),(4,8,8,8),(8,8,8,8)]
for b in (2.1,2.2,2.3,2.4,2.5):
    r=[]
    for x,y in zip(S,S[1:]):
        a,ea=avg((x,b)); d,ed=avg((y,b)); e=math.hypot(ea,ed); r.append(f"{a-d:+.5f}({e:.5f}) {(a-d)/e:5.1f}s")
    print(b,' | '.join(r))
