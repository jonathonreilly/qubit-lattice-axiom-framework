"""Own remark: the accounting of (1411)-(1412) and (1427) done per carrier link instead of per cell."""
from fractions import Fraction as F
from math import log
gs=0.165461346  # g_* = 6Y+144 w_u+c (ccvi_num.py), <=0.17
# footprint |D|+16m <= 16 e^{|D|/16} + 16m, so the prefactor 4700 is unchanged and e^{|D|/16} is charged
sel=15/4+gs+1/16+800e-6; com=log(2)+gs+1/16
print('CCVI  exponent per selected carrier link %.5f, per complementary carrier link %.5f (<=4)'%(sel,com))
sel2=6*2*log(9/5)+6*(-log(1-6400e-6))+gs+1/16
print('CCVII exponent per selected carrier link %.5f, per complementary %.5f'%(sel2,com))
print('so sum tests with exp(4|D_X|) (CCVI) or exp(7.4|D_X|) (CCVII) in place of exp(10 n_X), exp(17 n_X) also close:',sel<=4,sel2<=7.4)
