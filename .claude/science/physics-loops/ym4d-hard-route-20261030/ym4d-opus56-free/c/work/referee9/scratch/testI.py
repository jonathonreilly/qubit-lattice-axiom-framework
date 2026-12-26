# Test I: random sets S on 4x4, 4x6, 2x6, 6x2 tori, orientation group Z_5, abstract corner functions u_k; exact integers.
# For non-winding S: terms with and without twist agree; for S winding only in direction 1: they agree when theta_1=0.
import random,itertools
random.seed(11)
def analyse(S,N0,N1):
    off={}; w=w0=False
    for k in S:
        if k in off: continue
        off[k]=(0,0); st=[k]
        while st:
            a=st.pop()
            for dx in (-1,0,1):
                for dy in (-1,0,1):
                    if dx==dy==0: continue
                    X,Y=a[0]+dx,a[1]+dy; b=(X%N0,Y%N1)
                    if b not in S: continue
                    o=(off[a][0]+X//N0,off[a][1]+Y//N1)
                    if b not in off: off[b]=o; st.append(b)
                    elif off[b]!=o:
                        w=True; w0|=off[b][0]!=o[0]
    return w,w0
def term(S,N0,N1,q,tab,t0,t1):
    # transfer over vertices: eliminate vertices one after the other (dictionary of partial sums) to allow many vertices
    cells=sorted(S); facs=[]
    for (i,j) in cells:
        c=[((i)%N0,j%N1,0,0),((i+1)%N0,j,(i+1)//N0,0),((i+1)%N0,(j+1)%N1,(i+1)//N0,(j+1)//N1),(i,(j+1)%N1,0,(j+1)//N1)]
        facs.append(([x[:2] for x in c],[x[2]*t0+x[3]*t1 for x in c],tab[(i,j)]))
    live={():1}; order=[]; done=set(); last={}
    for n,(v,_,_) in enumerate(facs):
        for x in v: last[x]=n
    for n,(v,sh,tb) in enumerate(facs):
        new=[x for x in dict.fromkeys(v) if x not in order]
        nl={}
        o2=order+new; pos=[o2.index(x) for x in v]; keep=[i for i,x in enumerate(o2) if last[x]>n]
        for key,val in live.items():
            for ext in itertools.product(range(q),repeat=len(new)):
                k=key+ext; a=[(k[p]+s)%q for p,s in zip(pos,sh)]
                f=tb[((a[1]-a[0])%q,(a[3]-a[0])%q,(a[2]-a[0])%q)]
                if f:
                    kk=tuple(k[i] for i in keep); nl[kk]=nl.get(kk,0)+val*f
        live=nl; order=[o2[i] for i in keep]
    return sum(live.values())
q=5
for N0,N1 in [(4,4),(4,6),(2,6),(6,2)]:
    tab={}
    for i in range(N0):
        for j in range(N1):
            t={d:random.randint(1,10**6) for d in itertools.product(range(q),repeat=3)}; m=min(t.values()); tab[(i,j)]={d:v-m for d,v in t.items()}
    cells=list(tab); st={'nonwinding':[0,0],'only dir 1, theta_1=0':[0,0],'winding':[0,0]}
    sets=[]
    if (N0,N1) in [(4,4),(4,6)]:
        sets+=[{(0,0),(1,1),(2,2)},{(0,1),(1,2),(2,1)},{(3,3),(0,0),(1,1)},{(3,0),(0,1),(1,0),(2,1)}-{(1,0)},{(3,3),(0,0),(1,3)},{(2,3),(3,0),(3,2),(0,3)}]
    while len(sets)<160:
        if random.random()<.5: S=set(random.sample(cells,random.randint(1,5)))
        else: # connected chains through corners
            k=random.choice(cells); S={k}
            for _ in range(random.randint(1,5)):
                k=((k[0]+random.choice((-1,1)))%N0,(k[1]+random.choice((-1,0,1,-1,1)))%N1); S.add(k)
        sets.append(S)
    for S in sets:
        w,w0=analyse(S,N0,N1); t0,t1=random.randint(1,q-1),random.randint(1,q-1)
        T0=term(S,N0,N1,q,tab,0,0); T=term(S,N0,N1,q,tab,t0,t1); key='winding' if w else 'nonwinding'
        st[key][0]+=1; st[key][1]+=(T!=T0)
        if w and not w0:
            T=term(S,N0,N1,q,tab,t0,0); st['only dir 1, theta_1=0'][0]+=1; st['only dir 1, theta_1=0'][1]+=(T!=T0)
    print((N0,N1),'[number of sets, number with a changed term]:',st)
