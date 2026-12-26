# Claim E: o[k,k;k,k] <= q^(2^(2k-1)) = exp(-sigma_01 * 4^k n0 n1) for every k>=1 (d=4), from the stated bounds only.
# k odd >=3: k=2k0+1, start directly at the C.4 box [k0,k0;k,k]: X=log 0.01
# k even>=4: k=2k0+2, one transverse doubling: g<=9*2.2*0.01 Q+5.006*0.001 q_{2k0}, Q=q^(2^(2k0-1)), q_{2k0}=Q^2; o<=g/2
# k=1: o<=0.54 d_1[1,1;1,1]<=0.54*0.6*(q/50)^2 ; k=2: start [1,1;2,2]: o<=0.54*0.0041*q_1
# plane doublings: X -> 4X + (2*0.0041+0.0201) 4^(k-j-1) q_j
import math
bad=0;worst=-1e9;cnt=0
for q in [0.5,0.45,0.4,0.3,0.2,0.1,0.03,0.01,1e-3,1e-5]:
    lq=math.log(q)
    for k in range(1,61):
        if k==1: X=math.log(0.54*0.6/2500); js=[]
        elif k==2: X=math.log(0.54*0.0041); js=[1]
        elif k%2==1: k0=(k-1)//2; X=math.log(0.01); js=range(k0,k)
        else:
            k0=(k-2)//2; X=math.log(0.5*(9*2.2*0.01+0.005006*math.exp(max(-700,2.0**(2*k0-1)*lq)))); js=range(k0,k)
        for j in js: X=4*X+0.0283*math.exp(max(-700,(k-j-1)*math.log(4)+2.0**j*lq))
        cnt+=1; Y=X/4.0**k
        if X>0: bad+=1
        if Y>worst: worst=Y; w=(q,k)
print('checks',cnt,'violations of o[k,k;k,k]<=q^(2^(2k-1)):',bad,' closest: X/4^k=%.2e at'%worst,w)
