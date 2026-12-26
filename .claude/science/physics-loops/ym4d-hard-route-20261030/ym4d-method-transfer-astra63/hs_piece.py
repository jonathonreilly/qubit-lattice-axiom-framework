from hs_integer import *
for p in range(2):
    parity=[i for i in range(27) if sum(trit(i,k) for k in range(3))%2==p]
    a=sum(values[i] for i in parity)
    b=sum(P[27*u+v]*P[729+27*u+w]*P[1458+27*v+w] for u,v,w in product(parity,repeat=3))
    print('p',p,'list',parity,'same',a==b,'R total',sum(a//B**i%B for i in range(37))/D)
    print('tail', [sum(a//B**i%B for i in range(k,37,2))/D for k in [7,8]])
    print('low',[a//B**i%B/D for i in range(7)])
