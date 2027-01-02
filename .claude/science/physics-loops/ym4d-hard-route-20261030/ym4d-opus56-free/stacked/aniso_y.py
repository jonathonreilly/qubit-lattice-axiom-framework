# y(N) = c_1(N/2) e^{N w}/V^2 for the long twisted boxes with unequal space sides (aniso.txt, scan_aniso.txt)
import re,math
def om(L,cols,tw):
    best=[]
    for c in range(3):
        ph=[]
        for i in range(3):
            if tw=='3': p=0 if i==c else 1
            else:
                h=[1,2,0][i]            # holonomy of direction i: sigma_1, sigma_2, 1
                p=0 if (h==0 or h==c+1) else 1
            ph.append(p)
        k=[min(math.pi*p/L[i],1e9) for i,p in enumerate(ph)]
        s=sum(4*math.sin(q/2)**2 for q in k)
        best.append((2*math.asinh(math.sqrt(s)/2),c+1))
    return sorted(best)
tw='3'; rows={}
for fn in ('aniso.txt','scan_aniso.txt'):
    for l in open(fn):
        if 'twist in the plane 12' in l: tw='1'
        if 'twist in three' in l: tw='3'
        m=re.match(r'(\d+)x(\d+)x(\d+)x(\d+).*c1 = ([+\-\d.e]+)',l)
        if m:
            N,a,b,c=map(int,m.groups()[:4]); rows.setdefault((tw,a,b,c),[]).append((N,float(m.group(5))))
    tw='3'
for (tw,a,b,c),v in rows.items():
    o=om((a,b,c),3,tw); w=o[0][0]
    print(tw,(a,b,c),'w=%.4f (colour %d), next %.4f'%(w,o[0][1],o[1][0]),'  '.join('N=%d y=%.5f'%(N,x*math.exp(N*w)/(N*a*b*c)**2) for N,x in v))
