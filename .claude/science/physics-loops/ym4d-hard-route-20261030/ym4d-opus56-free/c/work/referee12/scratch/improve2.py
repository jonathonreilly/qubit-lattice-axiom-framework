# closure with (i) the text's C.1(d): g(E^2 n)<=3g(En)+d(n)  or (ii) improved: g(E^2 n)<=2g(En)+0.6(d(n)+g(En))^2 [1.2(c) for T_i^tw]
import math,sys
exec(open('closure.py').read().split("d=int(sys.argv[1])")[0])
def odd2(D,d,P,A,improved):
    O={a:math.log(0.5) for a in A}; l01=math.log(0.1)+1e-12
    for a in A:
        for i in (0,1):
            if D[i][a]<=l01: O[a]=min(O[a],math.log(0.54)+D[i][a])
    ch=True
    while ch:
        ch=False
        for a in A:
            x=O[a]
            for i in (0,1):
                if a[i]<P and D[i][a]<700:
                    b=a[:i]+(a[i]+1,)+a[i+1:]; y=2*x+math.exp(D[i][a])
                    if y<O[b]-1e-13*abs(y): O[b]=y; ch=True
            for i in range(2,d):
                if 1<=a[i]<P:
                    lo=a[:i]+(a[i]-1,)+a[i+1:]
                    if D[i][lo]==INF: continue
                    gx=g_from_o(x); gg=lae(math.log(3)+gx,D[i][lo])
                    if improved:
                        s=lae(D[i][lo],gx)
                        if s<=l01: gg=min(gg,lae(math.log(2)+gx,math.log(0.6)+2*s))
                    b=a[:i]+(a[i]+1,)+a[i+1:]; y=o_from_g(gg)
                    if y<O[b]-1e-13*abs(y): O[b]=y; ch=True
    return O

for d,P in ((3,14),(4,13)):
    for e in (1e-2,1e-3,1e-5):
        D,leps,lq,it,A=run(d,P,50*e,'recursive')
        for imp in (0,1):
            O=odd2(D,d,P,A,imp); row=[]
            for k in range(1,7):
                f=lambda p: math.exp(O[(k,k)+(p,)*(d-2)]/2**(2*k-1))/e if p<=P else float('nan')
                row.append('k=%d: %.2f/%.2f/%.2f'%(k,f(k),f(2*k),f(2*k+1)))
            print('d=%d eps=%g %s c(p=k / 2k / 2k+1): '%(d,e,'improved' if imp else 'text rule'),' | '.join(row))
