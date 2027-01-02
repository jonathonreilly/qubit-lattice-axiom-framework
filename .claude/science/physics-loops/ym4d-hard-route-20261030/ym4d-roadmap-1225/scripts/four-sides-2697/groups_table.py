# Theorem F, Step 6: 16 g = max(8 dim h, 24 rank h) against d/2 for all simple simply connected G != SU(n) and all twists of the three-torus
so=lambda n:(n*(n-1)//2, n//2)
def row(name,d,h): 
    g16=max(8*h[0],24*h[1]); return (name,d,h,g16,d/2,g16-d/2)
R=[]
for n in range(2,60): R.append(row('Sp(%d) m!=1'%n,n*(2*n+1),so(n)))
for n in range(7,120): R.append(row('Spin(%d) kernel twist'%n,so(n)[0],so(n-3)))
for j in range(4,60):
    R.append(row('Spin(%d) vector twist'%(2*j),so(2*j)[0],so(j) if j%2==0 else so(j-2)))
for k in range(2,30): R.append(row('Spin(%d) non-cyclic'%(4*k),so(4*k)[0],so(2*k-1)))
R.append(row('E6 m!=1',78,(14,2))); R.append(row('E7 m!=1',133,(52,4)))
for nm,d,r in (('G2',14,2),('F4',52,4),('E6',78,6),('E7',133,7),('E8',248,8)): R.append(row(nm+' m=1',d,(d,r)))
R.sort(key=lambda r:r[-1])
print('smallest coefficients c_G = 16 g - d/2 :')
for r in R[:8]: print(r)
# non-primitive twists of SU(n): commutant su(gcd)
print('SU(n), gcd=q>1:',[(n,q,max(8*(q*q-1),24*(q-1))-(n*n-1)/2) for n in range(4,13) for q in range(2,n) if n%q==0])
