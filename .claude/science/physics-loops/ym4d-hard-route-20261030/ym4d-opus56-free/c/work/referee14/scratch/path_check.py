# literal check of the text's path in C.4 (Steps 1 and 2), hypotheses of C.3(c) at every doubling, q=1/2 (worst case) and small q
import math
E01=math.exp(0.1)
def c3c(other,j,p,lq):      # bound of C.3(c) for doubling a plane side with exponent j, other plane exponent 'other'
    assert other>=1 and j>=max(1,other-1) and p>=j+1, ("C3c hypothesis",other,j,p)
    c=0.0041 if j>=other else 0.0201
    return c*2.0**(2*(p-j-1)+lq*2.0**j) if 2*(p-j-1)+lq*2.0**j>-1000 else 0.0
def run(KM,q):
    lq=math.log2(q); nst=0; worst_d1=0; worst_d2=0; wc=0
    # Step 1 : constants c with o<=c q^(2^(k+m-1)) at p=k+m+1
    base=0.54*c3c(1,1,3,lq)/q**2; assert base<=0.01
    for k in range(1,KM+1):
        for m in range(k,KM+1):
            if k+m<3: continue
            mp=m-1; pp=k+mp+1
            assert mp>=max(1,k-1)
            d=c3c(k,mp,pp,lq); worst_d1=max(worst_d1,d); assert d<=0.1
            o=E01*1e-4; g=2.2*o; assert o<=1.2e-4 and 2.2*1.2e-4<=2.7e-4
            # y_{p'-1} : needs p'-1>=m
            assert pp-1>=m and pp-1==k+m-1
            final=9*2.7e-4+(3+2.006)*0.001; wc=max(wc,final); assert final<=0.01
    # Step 2
    for k in range(1,KM+1):
        for m in range(k,KM+1):
            for p in range(max(k,m),k+m+1):
                if p<=2: a=[1,1]
                elif p>=2*k: a=[k,p-1-k]; assert 1<=a[1]<m and a[1]>=k-1
                else: a=[(p-1)//2,p//2]; assert 1<=a[0]<=a[1]<=k-1
                assert (p<=2) or a[0]+a[1]+1==p
                assert p<=2 or p>=max(a)
                def dbl(i):
                    global_n=0
                    j=a[i]; oth=a[1-i]
                    assert oth<=j+1 and j+1<=max(k,m)<=p and p-1-j<=j+1
                    d=c3c(oth,j,p,lq); assert d<=0.0201*4+1e-12 and E01*1e-4<=0.01
                    a[i]+=1
                    return d
                while a[0]<k:
                    i=1 if a[1]<=a[0] else 0
                    worst_d2=max(worst_d2,dbl(i)); nst+=1
                    assert a[1]<=m
                while a[1]<m:
                    worst_d2=max(worst_d2,dbl(1)); nst+=1
                assert a==[k,m]
    return nst,worst_d1,worst_d2,wc,base
for q in (0.5,0.3,1e-3): print("q",q,"doublings checked %d, max d1(B') Step1 %.4f, max d Step2 %.4f, Step1 final const %.5f, base const %.5f"%run(70,q))
