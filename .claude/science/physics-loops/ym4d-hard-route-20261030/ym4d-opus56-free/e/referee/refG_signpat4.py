# explicit link signs eps with {p : eps^{dp}=+1} = the 51-face (11-face) pattern : solve the linear system over F_2
def load(f): return {(int(a),int(b)) for a,b in (l.split() for l in open(f) if l.strip())}
def nb(v,i,m=1):
    c=[v%3,v//3%3,v//9]; c[i]=(c[i]+m)%3; return c[0]+3*c[1]+9*c[2]
def bd(k,v):
    i,j=[t for t in range(3) if t!=k]
    return (3*v+i,3*nb(v,i)+j,3*nb(v,j)+i,3*v+j)
for f in ("refG_patB.txt","refG_patA.txt"):
    A=load(f); rows=[]
    for k in range(3):
        for v in range(27):
            m=0
            for l in bd(k,v): m^=1<<l
            rows.append([m,0 if (k,v) in A else 1])
    piv={}; ok=True
    for m,r in rows:
        while m:
            h=m.bit_length()-1
            if h in piv: m^=piv[h][0]; r^=piv[h][1]
            else: piv[h]=(m,r); break
        if m==0 and r==1: ok=False
    e=[0]*81
    for h in sorted(piv):
        m,r=piv[h]; s=r
        for l in range(h):
            if m>>l&1: s^=e[l]
        e[h]=s
    chk={(k,v) for k in range(3) for v in range(27) if sum(e[l] for l in bd(k,v))%2==0}
    print(f,"solvable:",ok," pattern reproduced:",chk==A," links with eps=-1 (3*site+direction):",[l for l in range(81) if e[l]])
