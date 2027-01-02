# c_1 at the time distance N/2 off the time axis (formula (6.19') holds there too)
from fastc1 import Fast
from Tgen import Tgen
for N,L,tw,r in ((3,(2,2,2),'3',(0,0,0)),(3,(2,4,2),'1',(1,2,0)),(3,(6,6,6),'3',(3,1,1)),(3,(12,12,12),'3',(2,2,2)),(3,(12,12,12),'3',(5,0,0))):
    f=Fast(N,L,tw); print(N,L,'tw'+tw,'r =',r,'c_1 = %.8g'%f.c1(r),'(T on the axis %.6g)'%Tgen(N,L,tw)[0],flush=True)
