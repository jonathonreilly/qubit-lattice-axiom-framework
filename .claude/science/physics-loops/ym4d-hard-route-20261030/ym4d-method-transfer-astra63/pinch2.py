from pathlib import Path
exec(Path(__file__).with_name('starpinch.py').read_text().split('for beta in')[0])
def calc(r,m):
 a,b=test(r,m)
 def w(l):
  c=counts[l]
  return c[1]/(1+(l==3))+2*c[2]/3
 add=sum(w(l)*(l+3)*32/24*2*(r*m)**l* (r*m)**2/m for l in range(3,9))
 return a+add,b
for beta in (.69,.70,.71,.72,.73,.74,.75,.76,.8):
 r=beta/(4+beta**2/6)
 print(beta,r,min((max(calc(r,m*.001)),m*.001,calc(r,m*.001)) for m in range(793,1350)))
