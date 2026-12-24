# (c) directly on the natural tori: o[k,m;m,m] <= q^(2^(k+m-1)).  Start: C.4 box [k,m0;m,m], m0=m-k-1>=max(1,k-1), then double direction 1 (k+1 times)
# with C.1(c) and C.3(c): d_1[k,j;m,m] <= c_j 4^(m-j-1) q_j, c_j=0.0041 (j>=k) or 0.0201 (j=k-1).  X = log(o/q^(2^(k+j-1))).
import math
bad=0;n=0;worst=-1e9
for q in (0.5,0.4,0.2,0.05,1e-3):
    lq=math.log(q)
    for k in range(1,12):
        for m in range(max(k+2,2*k),60):
            m0=m-k-1
            if m0<max(1,k-1): continue
            X=math.log(0.01)
            for j in range(m0,m):
                c=0.0041 if j>=k else 0.0201
                X=2*X+c*math.exp(max(-700,(m-j-1)*math.log(4)+2.0**j*lq))
            n+=1
            if X>0: bad+=1
            worst=max(worst,X)
print('checked',n,'boxes [k,m;m,m]; violations of o<=q^(2^(k+m-1)):',bad,' max X = %.2f'%worst)
