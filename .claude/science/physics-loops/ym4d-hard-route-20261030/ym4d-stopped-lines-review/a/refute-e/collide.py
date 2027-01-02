import os
here=os.path.dirname(os.path.abspath(__file__))
v={0:{2:4,3:168,4:1428,5:29440,6:536620,7:10214792,8:201791412},1:{2:0,3:24,4:4,5:360,6:2808,7:22008,8:184724},2:{2:4,3:24,4:228,5:2000,6:24268,7:287784,8:3828212}}
f=lambda k,r:6*5**r+16*sum((r-j)*5**(r-j-1)*v[k][j] for j in range(2,r))
ok=True
for line in open(os.path.join(here,'collide.out')):
    r,*S=map(int,line.split())
    b=[f(k,r) for k in range(3)]
    print('r=%d exact (ordinary, mark, residue)='%r,S,' formula bound=',b,' ratio bound/exact= %.4f %.4f %.4f'%tuple(x/y for x,y in zip(b,S)))
    ok&=all(x>=y for x,y in zip(b,S))
print('collision formula is an upper bound in every tested case:',ok)
