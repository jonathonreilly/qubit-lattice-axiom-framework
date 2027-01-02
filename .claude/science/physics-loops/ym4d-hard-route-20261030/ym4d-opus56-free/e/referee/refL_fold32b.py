# Referee L: route for 2 log Z(16;32^3) - log Z(32;32^3) <= 1/100 from S(2;3^3) <= 0.00813 (line 859), outward rounding, 60 digits
src=open('work/referee/refL_e3_check.py').read().split("def check")[0]
exec(src)
P=[(2,3),(2,4),(3,5),(4,6),(5,8),(6,10),(8,12),(10,16),(13,20),(16,25),(16,32)]
y=D('0.00813')
for k,(a,b) in enumerate(P):
    print('S(%d;%d^3) <= %.5e'%(a,b,y))
    if k+1==len(P): break
    a1,b1=P[k+1]; X=y
    if b1>b:
        for _ in range(3): X=step(a,b,b1,X)
    y=((D(a1)/D(a))*X.ln()+E).exp()
print('fold 2 log(1+S(16;32^3)) - log(1+S(32;32^3)) <= 2 log(1+S(16;32^3)) = %.6f'%(2*ln_up(1+y)))
