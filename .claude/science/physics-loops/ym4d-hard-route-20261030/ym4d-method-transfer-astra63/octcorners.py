from octchoice import *
def signpick(x):
 i=next(i for i in (0,3)if c(x,i)<2)
 j=next(i for i in (1,2)if c(x,i)<2);return i,j
def col(t):return frozenset(p for x,i in t for p in (x,add(x,i)))
def digit(v):return sum(b<<i for i,b in enumerate(v))
def bs(F):
 return '['+','.join('%X'%x for x in sorted(map(digit,F)))+']'
if __name__=='__main__':
 cube=list(product(range(2),repeat=4))
 print('digit, r axes, blue axes, B antidote, B pivot')
 cross={}
 for p in cube:
  r=signpick(p); b=tuple(i^3 for i in r);other=tuple(t^int(i in b)for i,t in enumerate(p));cross[p]=other
  print(bs([p]), r,b,bs([other]),bs([tuple(t^int(i in r)for i,t in enumerate(p))]))
 print('path')
 for t,m in paths(root,6):
  if t[-1]!=root or t[1]==t[-2] or len(m)!=8 or classify(m)[0]!=(0,0,0,0):continue
  a=col(m);u=col(t[:4]);v=col(t[3:])
  print(word(t),bs(a),bs(u),bs(v),'cross',bs(cross[p] for p in a))
  for j in (t[:4],t[3:]):
   print('  counts',','.join('%X=%d'%(digit(cross[p]),sum(cross[p] in col([e])for e in j))for p in sorted(a,key=digit)))
