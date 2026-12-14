from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pricetest as m
from pricetest import *
def modified(x,r):
 a,b,c,d,f,g,q=short(x,r)
 g=[4*min(ret(0,i),col(2,i))*x**(2*i) for i in range(4,24)]
 return a,b,c,d,f,g,q
m.short=functools.lru_cache(None)(modified)
if __name__=='__main__':
 for x in np.arange(2028,2040,1)/1e4:
  val=min((*(model(x,t/100,r,.824)),t,r)for t in range(73,81)for r in range(35,48,1))
  print(x,val)
 model(.2031,.77,41,.824,1)
