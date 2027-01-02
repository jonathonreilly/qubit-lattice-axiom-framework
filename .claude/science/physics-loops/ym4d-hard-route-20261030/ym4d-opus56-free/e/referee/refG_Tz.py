import re
W={}
for line in open('refG_codes.out'):
    m=re.match(r'^(\d+) (\d+) (\d+) (\d+)$',line)
    if m: W[int(m.group(1))]=int(m.group(2))
def T(z): return sum(n*z**d for d,n in W.items())
print("sum",sum(W.values()),2**29)
for z,cl in ((0.415,1.188),(0.26,1.012),(0.388,None),(0.234,None)):
    print("T_%.3f(0) = %.6f  claimed < %s"%(z,T(z),cl))
print("excess at .415:",T(.415)-1,"  .188*(.26/.415)^6 =",.188*(.26/.415)**6,"; true T_.26-1 =",T(.26)-1)
print("e1 true",T(.234)-1," claimed bound",.188*(.234/.415)**6,"; e2 true",T(.388)-1," bound",.188*(.388/.415)**6)
