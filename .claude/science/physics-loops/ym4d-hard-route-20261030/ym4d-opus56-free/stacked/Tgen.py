# T(N/2) = V^2 beta^2(<E;E>+<B;B>) at tree level, continued to N/2, for a general twisted box; nu[a][i] = 0 or 1/2 = momentum offset of colour a in the space direction i
import numpy as np, itertools
def nus(tw):
    hol=(1,2,3) if tw=='3' else (1,2,0)
    return [[0. if (hol[i]==0 or hol[i]==a+1) else .5 for i in range(3)] for a in range(3)]
def Tgen(N,L,tw='3',t=None):
    tot=0.; t=N/2 if t is None else t; per=[]
    for a in range(3):
        ks=[2*np.pi/L[j]*(np.arange(L[j])+nus(tw)[a][j]) for j in range(3)]
        k=np.stack(np.meshgrid(*ks,indexing='ij'),-1).reshape(-1,3)
        kh=2*np.sin(k/2); k2=(kh**2).sum(1); w=2*np.arcsinh(np.sqrt(k2)/2)
        D=np.cosh(w*(N/2-t))/(2*np.sinh(w)*np.sinh(w*N/2)); s=0.
        for kind in (0,1):
            for i,j in itertools.product(range(3),repeat=2):
                st=(kh[:,i]*kh[:,j]-(k2 if i==j else 0)) if kind==0 else ((k2 if i==j else 0)-kh[:,i]*kh[:,j])
                s+=.5*((st*np.cos((k[:,i]-k[:,j])/2)*D).sum()/len(k))**2
        per.append(s); tot+=s
    return (N*L[0]*L[1]*L[2])**2*tot, per
if __name__=='__main__':
    import re
    from slope_c1 import T
    print('check',T(7,3),Tgen(7,(3,3,3))[0])
    tw='3'; rows=[]
    for fn in ('aniso.txt','scan_aniso.txt','tw2_scan.txt'):
        tw='3'
        for l in open(fn):
            if 'plane 12 only' in l: tw='1'
            if l.startswith('# D'): break
            m=re.match(r'(\d+)x(\d+)x(\d+)x(\d+)\s+t=([\d.]+):.*?c1 = ([+\-\d.e]+)',l)
            if m:
                N,a,b,c=map(int,m.groups()[:4])
                if N%2==1 and N>1 and abs(float(m[5])-N/2)<1e-9: rows.append((float(m[6])/Tgen(N,(a,b,c),tw)[0],N,a,b,c,tw))
    rows=sorted(set(rows)); print(len(rows),'boxes; smallest c1/T:')
    for r in rows[:25]: print('%.4f  %dx%dx%dx%d tw%s'%r)
    print('largest:'); 
    for r in rows[-8:]: print('%.4f  %dx%dx%dx%d tw%s'%r)
    print('long unequal boxes:')
    for r in sorted(rows,key=lambda z:(z[5],z[2:5],z[1])):
        if r[1]>=9 and not (r[2]==r[3]==r[4]): print('%.4f  %dx%dx%dx%d tw%s'%r)
