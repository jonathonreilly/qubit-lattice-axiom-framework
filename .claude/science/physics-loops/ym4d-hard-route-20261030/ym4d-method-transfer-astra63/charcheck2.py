from pathlib import Path
source=Path(__file__).with_name('charcheck.py').read_text().split('for t in (.008')[0]
exec(source)
def bessel(k,b=.8):
 q=1.
 for j in range(1,k+1):
  v=b/(2*(j+5))
  for i in range(j+3,j-1,-1):v=b/(2*(i+1)+b*v)
  q*=v
 return q*(k+1)
def ratio(t,k):
 v=J(k,lambda x:bessel(x))
 return (bessel(k)+v*t/3+(1/(1-55*t/9)/2)*t**2/9*J(k,lambda x:J(x,B)))/(1-t*bessel(2)/3)/B(k)
for k in range(1,5):
 print(k,bessel(k),B(k),*(ratio(t,k)for t in [1/100,1/80,1/64,.016,.017,.018]))
