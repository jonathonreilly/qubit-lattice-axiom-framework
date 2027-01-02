import math,sys
src=open('closure.py').read().split("d=int(sys.argv[1])")[0]
exec(src)
d=int(sys.argv[1]);P=int(sys.argv[2]);q=float(sys.argv[3])
D,leps,lq,it,A=run(d,P,q,'recursive'); O=oddpart(D,d,P,A)
print('d',d,'q',q,' log2(o bound derived)/log2(claimed) and derived prefactor o/q^(2^(k+m-1))')
for k in range(1,P):
    r=[]
    for m in range(1,P-k):
        a=(k,m)+(k+m+1,)*(d-2)
        r.append('%.2e'%math.exp(O[a]-(2**(k+m-1))*lq))
    if r: print(k,r[:7])
