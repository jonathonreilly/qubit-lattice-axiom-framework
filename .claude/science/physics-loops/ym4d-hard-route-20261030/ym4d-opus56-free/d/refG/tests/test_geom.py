# Referee test of Step 4: regions U_n = union of sup-norm balls of radius s_j^(n)=max(D_j/2, rho(n+1-j)) around the outer ends k_j.
# checks (6.5), (i) disjoint balls + supp f + gap between the open sets, (ii) size bounds, (iii) the boundary sum, uniform in n.
import random, math, sys
def sup(a,b): return max(abs(a[0]-b[0]),abs(a[1]-b[1]))
def run(rho,N0,K,mode,rng):
    ks=[(0,0)]; D=[16.0*N0]; Y=[16.0*N0]
    worst=dict(disj=9e9,gap=9e9,sizeY=-9e9,sizeU=-9e9,sumb=0.0,rmin=9e9,supp=9e9)
    for n in range(K):
        s=[max(D[j]/2.0,rho*(n+1-j)) for j in range(n+1)]
        # integer half-widths
        w=[math.floor(x) for x in s]
        def inU(p): 
            return any(abs(p[0]-ks[j][0])<=w[j] and abs(p[1]-ks[j][1])<=w[j] for j in range(n+1))
        # U_n contains supp f and both ends of earlier bonds
        assert all(inU((N0*a,N0*b)) for a in(-1,1) for b in(-1,1))
        for j in range(1,n+1):
            assert all(inU((ks[j][0]+a,ks[j][1]+b)) for a in(-1,0,1) for b in(-1,0,1))
        # outer boundary points: y not in U with a neighbour in U; bonds counted with multiplicity
        out={}
        for j in range(n+1):
            cx,cy=ks[j]; r=w[j]+1
            for t in range(-w[j],w[j]+1):
                for y in ((cx+t,cy+r),(cx+t,cy-r),(cx+r,cy+t),(cx-r,cy+t)):
                    if y not in out and not inU(y): out[y]=0
        for y in out:
            out[y]=sum(inU((y[0]+a,y[1]+b)) for a,b in((1,0),(-1,0),(0,1),(0,-1)))
        # size of U_n
        ext=max(max(abs(ks[j][0]),abs(ks[j][1]))+s[j] for j in range(n+1))
        worst['sizeU']=max(worst['sizeU'],ext-(16*N0+(2*rho+2)*(n+1)))
        # (iii): sum over the bonds of (D/8)^-4 compared with 32*8^4*2*rho^-2
        S=0.0; best=None; cand=list(out.items())
        for y,m in cand:
            d=min(sup(y,k) for k in ks); 
            for j in range(n+1): assert sup(y,ks[j])>s[j]          # (6.5)
            S+=m*(8.0/d)**4
            if mode=='closest': key=(-d,rng.random())
            elif mode=='far': key=(max(abs(y[0]),abs(y[1]))+d,rng.random())
            elif mode=='maxD': key=(d,rng.random())
            elif mode=='corner': key=(-sum(1.0/sup(y,k) for k in ks),rng.random()) if rng.random()<.5 else (sum(1.0/sup(y,k) for k in ks),rng.random())
            else: key=(rng.random(),)
            if best is None or key>best[0]: best=(key,y)
        worst['sumb']=max(worst['sumb'],S*rho**2/(32*8**4*2))
        k=best[1]; d=min(sup(k,q) for q in ks)
        ks.append(k); D.append(float(d)); Y.append(max(abs(k[0]),abs(k[1]))+d)
        worst['sizeY']=max(worst['sizeY'],Y[-1]-(16*N0+(2*rho+2)*(n+1)))
        worst['rmin']=min(worst['rmin'],d/8.0)
        worst['supp']=min(worst['supp'],max(abs(k[0]),abs(k[1]))-d/8.0-7*N0)
    for i in range(1,len(ks)):
        for j in range(i+1,len(ks)):
            dd=sup(ks[i],ks[j]); q=(D[i]+D[j])/8.0
            worst['disj']=min(worst['disj'],dd-q)
            # distance of the open sets |u-k|<r
            a=math.ceil(D[i]/8.0)-1; b=math.ceil(D[j]/8.0)-1
            worst['gap']=min(worst['gap'],dd-a-b)
            assert q<0.375*dd
    return worst,D
rng=random.Random(1)
for rho,N0,K in ((16,2,14),(16.5,2,12),(23.7,3,8),(16,1,12)):
    for mode in('random','closest','far','maxD','corner'):
        tot=None
        for rep in range(3 if mode in('random','corner') else 1):
            w,D=run(rho,N0,K,mode,rng)
            if tot is None: tot=w
            else:
                for k in w: tot[k]=(min if k in('disj','gap','rmin','supp') else max)(tot[k],w[k])
        print("rho=%5.1f N0=%d K=%2d %-8s min(|ki-kj|-ri-rj)=%6.2f  lattice distance of the open sets>=%3d  sizeY-bound=%7.1f  sizeU-bound=%7.1f  sum/(claimed)=%.4f  min r=%.2f  |k|-r-7N0>=%.1f"%(rho,N0,K,mode,tot['disj'],tot['gap'],tot['sizeY'],tot['sizeU'],tot['sumb'],tot['rmin'],tot['supp']))
        sys.stdout.flush()
