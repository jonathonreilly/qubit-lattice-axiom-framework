from parity_guide import *
def pred(hh,tail=4):
    D,p,r,pi,po=hh;V=sum(x>0 for x in D);k=sum(D)//2
    A=max(a[x] for x in D);j=max(d[x] for x in D)
    g=math.prod(f[i] for i in D);y=A*q
    tau=R*(27*y**3+81*y**4+324*y**5+1148*y**6+5508*y**7+26366*y**8+27*6*5**7*y**9/18/(1-5*y))
    t=V*8*5**(tail-2)*y**tail*A/(1-5*y)
    X=[A*y**i*pi[i] for i in range(tail)];O=[A*y**i*po[i] for i in range(tail)]
    G=exp(sum(X)+t+tau)*(exp(sum(O))-sum(O))
    g2=X[2]+(X[1]**2+O[1]**2)/2
    gt=27*R*y**3
    G4=G-1-X[1]-g2-gt-X[3]
    if k==4:
        print('k4tail',G4,.525*g*2**r*u**k*G4*81)
        return
    if k==6:
        G=G-1-X[1]-g2-gt+q**2*(pi[2]*j**3+(comb(pi[1],2)+comb(po[1],2))*j**4)+27*R*(q*j)**3
        highc=2*high(3,3) if r==2 else 0
        hh8=2*max(high(3,5),high(4,4))*pi[1]
    if k==8:
        G=G-1-X[1]+q*j**2*pi[1]
        highc=0;hh8=2*max(high(3,5),high(4,4)) if r==2 else 0
    if k==10:
        G-=2/2**r
        highc=hh8=0
    return g*2**r*u**k*G+u**6*highc+u**8*hh8
if __name__=='__main__':
    for tay in [4,5]:
        ct=0
        for k in [4,6,8,10]:
            with (root/f'guide_co{k}.pkl').open('rb') as file:S=pickle.load(file)
            tot=0
            for s,n in S:
                z=cn(s);F=pred(z,tay)
                if k==4:continue
                if k==6:print('k6',n,F,n*F,10.5*sqrt(n)*F)
                tot+=n*F**2
            ct+=tot
            if tot:print('l2',k,tot,10.5*sqrt(tot),10.5*sqrt(ct))
