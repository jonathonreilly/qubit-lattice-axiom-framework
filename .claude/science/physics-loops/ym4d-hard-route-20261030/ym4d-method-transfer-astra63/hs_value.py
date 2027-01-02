from rank9_guide import *
r=go(list(range(9)),[1,.294,.032],36)
print([(k,sum(v for (a,b,x),v in r.items() if x>=k)) for k in [0,3,7,8]])
print([sum(v for (a,b,x),v in r.items() if x>=7 and x%2==k) for k in [0,1]])
